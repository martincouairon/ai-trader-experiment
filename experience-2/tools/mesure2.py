#!/usr/bin/env python3
"""Moteur de mesure de l'expérience 2 — classements quotidiens relatifs.

Lit :
    experience-2/data/univers.csv       les 50 valeurs
    experience-2/data/classements.csv   un classement complet par jour (prévisionniste)
    experience-2/data/prix.csv          cours relevés par le mesureur
    experience-2/data/operations.csv    dividendes et divisions relevés par le mesureur

Écrit (recalculés en entier à chaque passage) :
    experience-2/data/ic.csv            corrélation de rang du jour et position dans le témoin aléatoire
    experience-2/data/recouvrement.csv  portefeuille 10 achetées / 10 vendues, frais compris
    experience-2/data/synthese.json     statistiques du pré-enregistrement (§3)

Conventions (pré-enregistrement de l'expérience 2, §2, §3, §6) :
- horizon : de l'ouverture du jour t à l'ouverture de la séance suivante ;
- rendement ajusté : dividende ajouté et division appliquée quand la date de détachement
  tombe dans l'intervalle ]t, t+1] ;
- IC du jour : corrélation de Spearman entre le classement (1 = meilleur) et le rendement ;
  déclaré manquant si plus de 5 valeurs n'ont pas de prix ;
- un classement horodaté à l'ouverture du jour ou après est déclaré invalide (manquant) ;
- recouvrement : 60 000 € répartis à parts égales sur les rangs 1 à 10, 60 000 € vendus
  à découvert sur les rangs 41 à 50, rééquilibré à chaque ouverture ; un jour sans classement
  valide, les positions de la veille sont conservées sans transaction.
"""
import csv
import json
import math
import random
from collections import defaultdict
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
D = RACINE / "data"

NOTIONNEL_EUR = 60_000.0          # par côté
NB_COTE = 10
CAPITAL_REFERENCE_EUR = 120_000.0
MAX_MANQUANTS = 5
TEMOIN_TIRAGES = 1000
TEMOIN_GRAINE = 20261207
NW_RETARDS = 5
COURTAGE_USD_PAR_ACTION = 0.0035
COURTAGE_MIN_USD = 0.35
GLISSEMENT = 0.0002               # 2 pb, grandes capitalisations US
EMPRUNT_ANNUEL = 0.005            # 0,5 %/an sur le notionnel vendu à découvert
TICKER_CHANGE = "EURUSD"          # dollars par euro


def lire(nom):
    chemin = D / nom
    if not chemin.exists():
        return []
    with open(chemin, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def flottant(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def rangs_moyens(valeurs):
    """Rangs 1..n, ex æquo au rang moyen."""
    ordre = sorted(range(len(valeurs)), key=lambda i: valeurs[i])
    rangs = [0.0] * len(valeurs)
    i = 0
    while i < len(ordre):
        j = i
        while j + 1 < len(ordre) and valeurs[ordre[j + 1]] == valeurs[ordre[i]]:
            j += 1
        moyen = (i + j) / 2 + 1
        for k in range(i, j + 1):
            rangs[ordre[k]] = moyen
        i = j + 1
    return rangs


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    if sxx == 0 or syy == 0:
        return None
    return sxy / math.sqrt(sxx * syy)


def spearman(score, rendement):
    return pearson(rangs_moyens(score), rangs_moyens(rendement))


def newey_west_t(serie, retards):
    n = len(serie)
    if n < 3:
        return None, None
    m = sum(serie) / n
    e = [x - m for x in serie]
    g0 = sum(v * v for v in e) / n
    var = g0
    for l in range(1, min(retards, n - 1) + 1):
        gl = sum(e[t] * e[t - l] for t in range(l, n)) / n
        var += 2 * (1 - l / (retards + 1)) * gl
    if var <= 0:
        return None, None
    ecart = math.sqrt(var / n)
    return m / ecart, ecart


def main():
    univers = [r["ticker"] for r in lire("univers.csv")]

    # Cours : prix[ticker][date] = {ouverture, ouverture_utc}
    prix = defaultdict(dict)
    change = {}
    for r in lire("prix.csv"):
        o = flottant(r.get("ouverture"))
        if o is None:
            continue
        if r["ticker"] == TICKER_CHANGE:
            change[r["date"]] = o
        else:
            prix[r["ticker"]][r["date"]] = {"ouverture": o, "ouverture_utc": r.get("ouverture_utc", "")}

    # Séances : dates où au moins 45 valeurs de l'univers ont une ouverture
    compte = defaultdict(int)
    for t in univers:
        for d in prix[t]:
            compte[d] += 1
    seances = sorted(d for d, n in compte.items() if n >= len(univers) - MAX_MANQUANTS)
    suivante = {seances[i]: seances[i + 1] for i in range(len(seances) - 1)}

    # Opérations sur titres
    dividendes = defaultdict(float)   # (ticker, date_ex) -> montant par action
    divisions = defaultdict(lambda: 1.0)  # (ticker, date_ex) -> ratio (4 pour 4 actions pour 1)
    for r in lire("operations.csv"):
        if r["type"] == "dividende" and flottant(r.get("montant")) is not None:
            dividendes[(r["ticker"], r["date_ex"])] += float(r["montant"])
        elif r["type"] == "division" and flottant(r.get("ratio")):
            divisions[(r["ticker"], r["date_ex"])] *= float(r["ratio"])

    def rendement(t, d0, d1):
        p0, p1 = prix[t].get(d0), prix[t].get(d1)
        if not p0 or not p1:
            return None
        # opérations dont la date de détachement tombe dans ]d0, d1]
        div = sum(v for (tk, dx), v in dividendes.items() if tk == t and d0 < dx <= d1)
        ratio = 1.0
        for (tk, dx), v in divisions.items():
            if tk == t and d0 < dx <= d1:
                ratio *= v
        return (p1["ouverture"] * ratio + div) / p0["ouverture"] - 1

    # Classements valides
    par_date = defaultdict(list)
    for r in lire("classements.csv"):
        par_date[r["date"]].append(r)
    classements, invalides = {}, {}
    for d, lignes in sorted(par_date.items()):
        rangs = {l["ticker"]: int(l["rang"]) for l in lignes if l["rang"].isdigit()}
        horo = lignes[0]["horodatage_utc"]
        ouvertures = sorted(p[d]["ouverture_utc"] for p in (prix[t] for t in univers) if d in p and p[d]["ouverture_utc"])
        ouverture_utc = ouvertures[0] if ouvertures else ""
        if len(lignes) != len(univers) or sorted(rangs.values()) != list(range(1, len(univers) + 1)) or set(rangs) != set(univers):
            invalides[d] = "classement incomplet ou invalide"
        elif ouverture_utc and horo >= ouverture_utc:
            invalides[d] = f"horodaté {horo}, à l'ouverture ({ouverture_utc}) ou après"
        else:
            classements[d] = rangs

    # IC quotidien et témoin aléatoire
    alea = random.Random(TEMOIN_GRAINE)
    lignes_ic, serie_ic, temoins_moyens = [], [], []
    tirages_par_jour = []
    for d in seances:
        if d not in suivante:
            continue
        d1 = suivante[d]
        if d not in classements:
            lignes_ic.append({"date": d, "date_fin": d1, "n_valeurs": 0, "ic": "", "percentile_temoin": "",
                              "statut": "manquant", "raison": invalides.get(d, "aucun classement")})
            continue
        rangs = classements[d]
        paires = [(t, rendement(t, d, d1)) for t in univers]
        valides = [(t, r) for t, r in paires if r is not None]
        manquants = len(univers) - len(valides)
        if manquants > MAX_MANQUANTS:
            lignes_ic.append({"date": d, "date_fin": d1, "n_valeurs": len(valides), "ic": "", "percentile_temoin": "",
                              "statut": "manquant", "raison": f"{manquants} valeurs sans prix"})
            continue
        moyenne = sum(r for _, r in valides) / len(valides)
        score = [-rangs[t] for t, _ in valides]
        rel = [r - moyenne for _, r in valides]
        ic = spearman(score, rel)
        tirages = []
        for _ in range(TEMOIN_TIRAGES):
            s = score[:]
            alea.shuffle(s)
            tirages.append(spearman(s, rel) or 0.0)
        tirages_par_jour.append(tirages)
        pct = sum(1 for x in tirages if x < ic) / len(tirages) * 100
        serie_ic.append(ic)
        lignes_ic.append({"date": d, "date_fin": d1, "n_valeurs": len(valides), "ic": f"{ic:.6f}",
                          "percentile_temoin": f"{pct:.1f}", "statut": "mesure",
                          "raison": f"{manquants} valeur(s) sans prix" if manquants else ""})

    # Témoin : distribution de l'IC moyen sous le hasard, sur les mêmes jours
    if tirages_par_jour:
        for k in range(TEMOIN_TIRAGES):
            temoins_moyens.append(sum(j[k] for j in tirages_par_jour) / len(tirages_par_jour))

    # Recouvrement
    lignes_rec, cumul = [], 0.0
    positions = {}  # ticker -> nombre d'actions (négatif = vendeur)
    frais_cumul = emprunt_cumul = 0.0
    for d in seances:
        if d not in suivante:
            continue
        d1 = suivante[d]
        eurusd = change.get(d) or (change[max(c for c in change if c <= d)] if any(c <= d for c in change) else None)
        if eurusd is None:
            lignes_rec.append({"date": d, "date_fin": d1, "statut": "manquant", "raison": "pas de cours EURUSD"})
            continue
        frais_usd = 0.0
        if d in classements:
            rangs = classements[d]
            cibles = {}
            for t, rg in rangs.items():
                if t not in prix or d not in prix[t]:
                    continue
                o = prix[t][d]["ouverture"]
                if rg <= NB_COTE:
                    cibles[t] = NOTIONNEL_EUR / NB_COTE * eurusd / o
                elif rg > len(univers) - NB_COTE:
                    cibles[t] = -NOTIONNEL_EUR / NB_COTE * eurusd / o
            for t in set(cibles) | set(positions):
                delta = cibles.get(t, 0.0) - positions.get(t, 0.0)
                if abs(delta) < 1e-9 or d not in prix[t]:
                    continue
                o = prix[t][d]["ouverture"]
                frais_usd += max(COURTAGE_MIN_USD, abs(delta) * COURTAGE_USD_PAR_ACTION) + abs(delta) * o * GLISSEMENT
            positions = {t: q for t, q in cibles.items() if abs(q) > 1e-9}
            statut = "reequilibre"
        else:
            statut = "conserve"
        pnl_usd = 0.0
        notionnel_vendeur_usd = 0.0
        for t, q in positions.items():
            r = rendement(t, d, d1)
            if r is None:
                continue
            pnl_usd += q * prix[t][d]["ouverture"] * r
            if q < 0:
                notionnel_vendeur_usd += -q * prix[t][d]["ouverture"]
        jours = (date.fromisoformat(d1) - date.fromisoformat(d)).days
        emprunt_usd = notionnel_vendeur_usd * EMPRUNT_ANNUEL * jours / 365
        eurusd1 = change.get(d1, eurusd)
        brut_eur = pnl_usd / eurusd1
        frais_eur = frais_usd / eurusd
        emprunt_eur = emprunt_usd / eurusd1
        net_eur = brut_eur - frais_eur - emprunt_eur
        cumul += net_eur
        frais_cumul += frais_eur
        emprunt_cumul += emprunt_eur
        lignes_rec.append({"date": d, "date_fin": d1, "statut": statut, "raison": "",
                           "pnl_brut_eur": f"{brut_eur:.2f}", "frais_eur": f"{frais_eur:.2f}",
                           "emprunt_eur": f"{emprunt_eur:.2f}", "pnl_net_eur": f"{net_eur:.2f}",
                           "cumul_net_eur": f"{cumul:.2f}",
                           "surperformance_cumulee_pct": f"{cumul / CAPITAL_REFERENCE_EUR * 100:.4f}"})

    with open(D / "ic.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["date", "date_fin", "n_valeurs", "ic", "percentile_temoin", "statut", "raison"])
        w.writeheader()
        w.writerows(lignes_ic)
    champs = ["date", "date_fin", "statut", "raison", "pnl_brut_eur", "frais_eur", "emprunt_eur",
              "pnl_net_eur", "cumul_net_eur", "surperformance_cumulee_pct"]
    with open(D / "recouvrement.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, champs, restval="")
        w.writeheader()
        w.writerows(lignes_rec)

    t_nw, ecart = newey_west_t(serie_ic, NW_RETARDS)
    moyenne_ic = sum(serie_ic) / len(serie_ic) if serie_ic else None
    p_temoin = (sum(1 for x in temoins_moyens if x >= moyenne_ic) / len(temoins_moyens)
                if temoins_moyens and moyenne_ic is not None else None)
    jours_attendus = sum(1 for d in seances if d in suivante)
    synthese = {
        "format": "experience-2/1",
        "seances_mesurables": jours_attendus,
        "jours_avec_ic": len(serie_ic),
        "couverture_pct": round(len(serie_ic) / jours_attendus * 100, 2) if jours_attendus else None,
        "ic_moyen": round(moyenne_ic, 6) if moyenne_ic is not None else None,
        "ic_ecart_type_newey_west": round(ecart, 6) if ecart else None,
        "t_newey_west": round(t_nw, 3) if t_nw is not None else None,
        "intervalle_95_ic_moyen": ([round(moyenne_ic - 1.96 * ecart, 6), round(moyenne_ic + 1.96 * ecart, 6)]
                                   if ecart else None),
        "temoin_part_ic_moyen_superieur_ou_egal": round(p_temoin, 4) if p_temoin is not None else None,
        "recouvrement_cumul_net_eur": round(cumul, 2),
        "recouvrement_frais_cumules_eur": round(frais_cumul, 2),
        "recouvrement_emprunt_cumule_eur": round(emprunt_cumul, 2),
        "surperformance_cumulee_vs_etf_large_pct": round(cumul / CAPITAL_REFERENCE_EUR * 100, 4),
        "classements_invalides": invalides,
        "note": "Par construction, portefeuille actif = ETF large + recouvrement : la surperformance par rapport à IWDA, CW8 et WPEA est le rendement net du recouvrement rapporté au capital de référence.",
    }
    with open(D / "synthese.json", "w", encoding="utf-8") as f:
        json.dump(synthese, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: v for k, v in synthese.items() if k != "classements_invalides"}, ensure_ascii=False, indent=2))
    if invalides:
        print("Classements invalides :", invalides)


if __name__ == "__main__":
    main()
