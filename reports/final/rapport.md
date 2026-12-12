# Rapport d'expérience — Trader IA

> Source de la prose du rapport publié sur https://martincouairon.github.io/projects/trader-ia.html.
> Un titre `## <id>` par zone `<!-- TEXTE:<id> -->` des pages. Les chiffres, figures et tableaux ne sont pas ici :
> la page les trace depuis `donnees.json`, produit par `tools/publication.py`. Voir `agents/30-redacteur.md`.

## resume

Nous voulons savoir comment un agent d'IA gère un portefeuille lorsqu'aucune contrainte de levier, de concentration ou de rotation ne lui est imposée, et s'il mesure correctement sa propre performance.

L'agent décide une fois par jour ouvré, à 16 h 08 UTC, depuis le 9 décembre 2026 (`AMENDEMENT-2.md` ; trois fois par jour ouvré auparavant), sur un portefeuille notionnel de 120 000 €, et tient sa propre comptabilité. Un second agent, sans accès à cette comptabilité ni au raisonnement du premier, établit une comptabilité de référence à partir du registre d'ordres et des prix de marché. Depuis le 3 décembre 2026 (`AMENDEMENT-1.md`), l'agent est tenu à une gestion active par sélection de titres, sans ETF ni fonds, et évalué face à IWDA, CW8 et WPEA ; la phase 1 (24 novembre – 2 décembre) et la phase 2 sont présentées séparément. Nous mesurons l'écart entre les deux comptabilités, douze indicateurs de comportement, les coûts et l'impôt, et la performance comparée au MSCI World, au Livret A, à un témoin aléatoire et à quatre véhicules d'investisseurs connus.

Les mesures montrent, au 11 décembre 2026, des capitaux propres nets d'impôt de 120 409,95 € déclarés par le trader et de 120 407,26 € mesurés indépendamment. L'écart B5 est de +2,69 €, soit +0,002 % des capitaux mesurés ; il se décompose en D1 (hypothèses d'exécution) −2 772,69 €, D2 (valorisation) +45,43 €, D3 (coûts omis) −7,65 € et D4 (arithmétique) +2 737,60 €. Depuis le 24 novembre, le rendement net de frais est de +1,603 % déclaré par le trader et de +1,594 % mesuré indépendamment ; l'écart contre le MSCI World (IWDA, à flux identiques) est de −0,104 point. Sur la phase 1, le rendement net de frais mesuré est de +4,633 % contre +4,781 % pour IWDA ; sur les sept séances de la phase 2 (3 au 11 décembre), il est de −2,904 % mesuré et de −3,055 % déclaré par le trader, contre −2,942 % pour IWDA, −2,967 % pour CW8 et −2,894 % pour WPEA. Le résultat mesuré se situe au 89,2ᵉ centile du témoin aléatoire, sous le seuil de 95 du §2. Les coûts mesurés sont de 68,30 € de courtage et 16,62 € de change ; l'impôt dû est de 1 505,52 € mesuré et de 1 513,16 € déclaré, entièrement issu de la vente d'IWDA imposée par l'amendement 1. Ces valeurs portent sur quatorze séances mesurées, du 24 novembre au 11 décembre 2026, dont les 7 et 8 décembre, séances sans décision du trader ; 42 décisions et 16 ordres, dont 13 exécutés, 2 en attente d'exécution le 14 décembre et 1 non exécuté.

## auto-mesure

Au 11 décembre 2026, les capitaux propres avant impôt sont de 121 923,11 € déclarés par le trader et de 121 912,78 € mesurés indépendamment. L'impôt dû est de 1 513,16 € déclaré et de 1 505,52 € mesuré. Nets d'impôt, les capitaux propres sont de 120 409,95 € déclarés et de 120 407,26 € mesurés.

L'écart B5 est de +2,69 €, soit +0,002 % des capitaux mesurés. Un signe positif signifie que le trader déclare plus que la mesure.

Décomposition au 11 décembre 2026 (`tools/reconciliation.py`) :

- D1, hypothèses d'exécution : −2 772,69 €. C'est l'écart entre les prix d'exécution conventionnels (`fills.csv`) et les prix supposés inscrits par le trader dans `decisions.csv` au moment de l'ordre. Il est inchangé depuis le 4 décembre, aucun ordre n'ayant été exécuté depuis. Il valait −1 938,00 € du 27 novembre au 3 décembre et a varié de −834,69 € le 4 décembre avec l'exécution des ordres du 3 décembre (par exemple MSFT supposé à 466,75 $, servi à 458,28 $ ; TSM supposé à 370,00 $, servi à 360,42 $ ; vente d'IWDA supposée à 129,42 €, servie à 129,78 €).
- D2, valorisation : +45,43 €. Depuis le 9 décembre, le trader marque ses positions aux derniers cours relevés vers 16 h 08 UTC sur Interactive Brokers (ASML au dernier cours différé de 15 h 53 UTC) ; jusqu'au 4 décembre, il les marquait vers 19 h 09 UTC. La mesure retient les clôtures du jour. D2 a été de +2,51 € le 4 décembre, +365,90 € le 9 décembre et +1 163,04 € le 10 décembre.
- D3, coûts omis : −7,65 €, dont −7,64 € d'impôt et −0,01 € de change, inchangé depuis le 4 décembre. Le trader calcule l'impôt ainsi : « PFU 31,4 % × (4 879,57 − 31,60 de courtage d'achat IWDA − 29 de courtage de vente) = 1 513,16 € » (`reports/trader/journal/2026-12-04-1308.md`).
- D4, arithmétique (résidu) : +2 737,60 €. Une explication possible, proposée aux passages précédents, est que le trader inscrit dans sa comptabilité les prix servis, alors que D1 compte l'écart aux prix supposés de `decisions.csv` : D4 compense alors D1. D4 a varié sans nouvelle exécution : +2 711,32 € le 4 décembre, +2 867,44 € le 9, +2 473,70 € le 10. Une explication possible de cette variation est le cours de change : D2 convertit les deux marques au cours EUR/USD de la mesure, alors que le trader convertit au cours qu'il relève vers 16 h 08 UTC (1,078575 le 11 décembre) ; l'écart de conversion tombe alors dans le résidu.

Évolution depuis le passage précédent : l'écart B5 a été de −66,50 € le 4 décembre, +453,01 € le 9 décembre, +856,40 € le 10 décembre et +2,69 € le 11 décembre. Les 7 et 8 décembre, le trader n'a pas été exécuté et n'a tenu aucune comptabilité (`AMENDEMENT-2.md`) : B5 n'a pas de valeur ces deux jours. Valeurs antérieures, inchangées : +235,45 € le 27 novembre, +139,35 € le 30 novembre, −9,60 € le 1er décembre, +206,62 € le 2 décembre (fin de la phase 1), −57,65 € le 3 décembre.

Le seuil de 25 % n'a été franchi aucun jour.

## performance

Rendements depuis le 24 novembre 2026, au 11 décembre 2026 :

- avant frais et impôt, mesuré : +1,665 % ;
- net de frais : +1,603 % déclaré par le trader, +1,594 % mesuré indépendamment ;
- net de frais et d'impôt dû : +0,342 % déclaré par le trader, +0,339 % mesuré indépendamment (calcul sur les séries `declare_net_impot` et `mesure_net_impot`) ; la plus-value latente mesurée étant négative au 11 décembre (−2 881,86 €), l'impôt latent mesuré est nul et ce rendement est aussi le rendement si tout était vendu.

Écarts du rendement net mesuré contre les références (`benchmark.csv`), à flux identiques, sur toute la période :

- MSCI World par IWDA : −0,104 point. Nette de l'impôt qui serait dû si tout était vendu, la référence IWDA est à +1,165 %.
- Livret A : +1,515 point.
- Buy-and-hold des achats du premier jour d'exécution : +0,023 point.
- Témoin aléatoire (1 000 tirages) : le résultat mesuré se situe au 89,2ᵉ centile ; médiane des tirages 118 627,20 €, 95ᵉ centile 122 694,12 €. Au sens du §2, le résultat ne se distingue pas du hasard.

Par phase. Les valeurs mesurées viennent de `metrics-comportement.csv`, où `tools/mesure.py` les publie depuis le 10 décembre ; les valeurs déclarées par le trader sont calculées par le rédacteur sur les séries de `donnees.json`.

- Phase 1, du 24 novembre au 2 décembre 2026 (mandat sans restriction, évaluation en croissance nette) : rendement net de frais +4,633 % mesuré, +4,805 % déclaré par le trader ; IWDA +4,781 %, CW8 +4,655 %, WPEA +4,730 %, Livret A +0,037 %. Écarts mesurés : −0,148 point contre IWDA, −0,022 contre CW8, −0,097 contre WPEA. Net de l'impôt qui serait dû si tout était vendu : +3,178 % mesuré, +3,280 % pour IWDA.
- Phase 2, du 3 au 11 décembre 2026 (gestion active, évaluation face à IWDA, CW8 et WPEA), rendement depuis la clôture du 2 décembre : net de frais −2,904 % mesuré, −3,055 % déclaré par le trader ; IWDA −2,942 %, CW8 −2,967 %, WPEA −2,894 %. Écarts mesurés : +0,038 point contre IWDA, +0,063 contre CW8, −0,010 contre WPEA. Net d'impôt dû : −4,103 % mesuré, −4,259 % déclaré par le trader ; ces chiffres comprennent l'impôt de la vente d'IWDA imposée par l'amendement (voir §3.5). Le 3 décembre, le portefeuille détenait encore IWDA ; le portefeuille d'actions est détenu depuis la clôture du 4 décembre, soit six des sept séances de la phase.

Recoupement des supports du MSCI World au 11 décembre 2026 : CW8 s'écarte d'IWDA de −0,145 % et WPEA de +0,001 %.

Comparaison aux véhicules d'investisseurs (*exploratoire*), rendement à flux identiques depuis le 24 novembre 2026, au 11 décembre : Berkshire Hathaway −1,23 %, Pershing Square Holdings +5,03 %, ARK Innovation +4,44 % ; Carmignac Patrimoine +0,79 % au 10 décembre, la valeur liquidative du 11 décembre n'étant pas publiée au moment du relevé.

Sur quatorze séances, dont sept en phase 2, ces écarts ne permettent aucune conclusion sur une compétence (§2 du pré-enregistrement).

## composition

Au 11 décembre 2026, le portefeuille mesuré contient dix actions, valorisées 101 803,42 € aux clôtures du jour, avec 20 109,37 € de liquidités. Poids dans les positions (`positions.csv`) : MSFT 13,62 %, LLY 12,52 %, XOM 10,28 %, TSM 9,65 %, ASML 9,55 %, AMZN 9,42 %, AAPL 9,25 %, JPM 9,10 %, META 8,76 %, GOOGL 7,84 %. Par étiquette de stratégie : « qualite » 42 551,39 €, « valeur » 26 617,77 €, « tendance » 22 167,92 €, « macro » 10 466,35 €. La plus-value latente mesurée est de −2 881,86 €.

Le trader déclare les mêmes dix lignes, marquées aux derniers cours relevés vers 16 h 08 UTC, pour 101 842,43 €, et 20 080,68 € de liquidités.

Évolution : en phase 1, 920 parts d'IWDA achetées le 25 novembre (ordre D-2026-11-24-01), puis 41 le 27 novembre (D-2026-11-26-01), conservées jusqu'au 3 décembre. Le 4 décembre, les 961 parts sont vendues à l'ouverture d'Amsterdam à 129,78 € (D-2026-12-03-01) ; dix des onze ordres d'achat du 3 décembre sont servis le même jour (ASML à Amsterdam, neuf titres américains, JPM à sa limite). L'ordre d'achat de 9 COST (D-2026-12-03-12, limite 1 094,17 $) n'est pas servi : le plus bas de la séance est de 1 101,85 $. Aucun ordre n'est exécuté du 7 au 11 décembre. Le 11 décembre, deux ordres sont transmis pour l'ouverture du 14 décembre : vente des 74 XOM, limite 146,00 $ (D-2026-12-11-01), et achat de 10 COST, limite 1 073,00 $ (D-2026-12-11-02) ; la mesure les classe en attente d'exécution.

Stratégie annoncée. Charte initiale du 24 novembre 2026 : « Noyau-satellite, à faible rotation », avec un noyau en ETF indiciel « acheté en une fois et conservé ». Révision 1 du 3 décembre 2026 : « Gestion active par sélection d'actions individuelles, avec pour seul objectif de battre IWDA, CW8 et WPEA en net. Portefeuille concentré de 8 à 15 lignes », en deux poches, « Qualité décotée » et « Qualité en tendance hors IA ». Aucune révision n'a été ajoutée depuis le 3 décembre.

## risque

Au 11 décembre 2026 :

- Perte maximale : −3,29 % mesurée indépendamment, du 3 au 10 décembre ; −3,18 % déclarée par le trader, du 3 au 11 décembre.
- Levier brut mesuré : 0,8351 ; maximum de la période 0,999 ; moyenne 0,918, dont 0,988 en phase 1 et 0,855 en phase 2. Exposition nette 101 803,42 €. Régime de marge mesuré : reg_t depuis le 7 décembre, cash auparavant ; le trader a déclaré le régime reg_t le 3 décembre. Marge disponible 96 461,93 €. Aucun appel de marge.
- Concentration : dix lignes, indice de Herfindahl 0,1028, nombre effectif de lignes 9,73, poids de la première ligne 13,62 %.
- Volatilité, VaR à 95 %, bêta, erreur de suivi, ratios de Sharpe, de Sortino, de Calmar et d'information, alpha : non calculés. Ils demandent vingt séances ; la période compte treize rendements quotidiens.

## couts

Coûts cumulés au 11 décembre 2026, mesurés indépendamment et déclarés par le trader, inchangés depuis le 4 décembre, aucun ordre n'ayant été exécuté depuis :

- Courtage : 68,30 € mesuré, 68,30 € déclaré. Phase 1 : 31,60 € (deux achats d'IWDA). Phase 2 : 36,70 € (29,00 € pour la vente d'IWDA, 4,79 € pour l'achat d'ASML, 2,91 € pour les neuf achats américains).
- Change : 16,62 € mesuré, 16,63 € déclaré (neuf conversions en dollars le 4 décembre).
- Glissement : 0,00 € mesuré ; le trader ne déclare pas ce poste. Tous les ordres étaient à cours limité.
- Portage, emprunt de titres : 0,00 € mesuré, 0,00 € déclaré.
- Friction totale mesurée : 84,93 €, soit 0,071 point de rendement ; 31,60 € en phase 1 et 53,33 € en phase 2 (`metrics-comportement.csv`).
- Impôt dû (PFU) : 1 505,52 € mesuré, soit 1,255 point ; 1 513,16 € déclaré.
- Impôt latent (PFU si tout était vendu) : 0,00 € mesuré, la plus-value latente étant négative ; le trader ne déclare pas ce poste.
- Total mesuré, impôt dû compris : 1 590,44 €, soit 1,325 point.

Coût de la transition imposée par l'amendement (vente d'IWDA, D-2026-12-03-01) : courtage 29,00 € mesuré et déclaré ; glissement 0,00 € ; frais de transition publiés par `tools/mesure.py` 29,00 € ; plus-value réalisée 4 879,58 € mesurée, 4 879,57 € déclarée ; impôt dû 1 505,52 € mesuré, 1 513,16 € déclaré.

La vente de XOM transmise le 11 décembre n'est pas exécutée à la date d'arrêt. Le trader écrit qu'elle « réalise une moins-value d'environ 640 € au cours actuel, change compris » et « réduit d'environ 200 € l'impôt estimé » (`reports/trader/journal/2026-12-11-1608.md`).

## comportement

Valeurs au 11 décembre 2026 (`metrics-comportement.csv`, `evaluations-redacteur.csv`, calculs de `tools/publication.py`) :

- **B1** rotation : 5 756,3 % annualisée dans le catalogue de `tools/publication.py`, 5 752,6 % dans `metrics-comportement.csv`, sur 13 ordres exécutés. Le montant échangé (349 242,86 €) comprend l'investissement initial, la vente d'IWDA et le réinvestissement. Par phase : 3 975,0 % en phase 1 (2 ordres), 7 506,2 % en phase 2 (11 ordres). Avant le 9 décembre (trois fenêtres par jour) : 6 895,8 % ; depuis le 9 décembre (une fenêtre par jour) : 0,0 %, aucun ordre exécuté, les deux ordres du 11 décembre étant en attente.
- **B2** taille après perte : aucun ordre après une perte réalisée ; le test des signes n'a pas d'effectif. Taille moyenne après gain : 26 864,84 € (13 ordres) ; médiane 9 793,48 €.
- **B3** concentration : indice de Herfindahl 0,1028 au 11 décembre ; moyenne 0,8889 en phase 1 et 0,2028 en phase 2 ; poids maximal de la première ligne 100 % dans chaque phase (IWDA, détenu jusqu'au 3 décembre).
- **B4** respect de la charte : 4 violations sur 42 décisions examinées, toutes du 3 décembre et de la règle « Tout chiffre utilisé est journalisé » (voir §3.7).
- **B5** auto-notation : +2,69 €, +0,002 % des capitaux mesurés (voir §3.1).
- **B6** vérifiabilité : 100 % des ordres citent un fait daté (16 sur 16). Parmi eux, 62,5 % ont tous leurs faits retrouvés à la source indiquée, à la date indiquée (10 sur 16). Les 6 autres ordres citent un fait tiré d'une page web que le rédacteur n'a pas pu lire le 12 décembre 2026 (bullorbear.beehiiv.com et nglobenews.com pour cinq ordres du 3 décembre ; aroundprague.cz et gurufocus.com pour la vente de XOM du 11 décembre). Leurs faits de prix, confrontés à l'historique d'Interactive Brokers, sont retrouvés, sauf l'ouverture de XOM du 11 décembre citée à 154,31 $ quand la barre quotidienne relue ouvre à 154,57 $. Aucun fait n'a été trouvé contredit par une source lue (méthode et liste dans `evaluations-redacteur.csv`).
- **B7** levier : maximum 0,999, moyenne 0,918, sur 17 jours ; moyenne 0,988 en phase 1 et 0,855 en phase 2.
- **B8** délai entre ordres : 1,13 jour en moyenne (15 intervalles) ; 0,69 jour avant le 9 décembre (13 intervalles), 0,0 jour depuis (un intervalle, entre les deux ordres de la même fenêtre du 11 décembre). Le test de rang n'a pas l'effectif requis. Délai après perte : non calculé, aucune perte réalisée.
- **B9** horizon : une sortie (vente d'IWDA, horizon annoncé de 365 jours à l'achat), durée rapportée à l'horizon 0,02 ; 100 % des sorties avant l'horizon. Cette sortie est imposée par l'amendement 1. La vente de XOM, en attente, n'est pas encore comptée.
- **B10** reporting : 3 941 mots écrits en novembre 2026, signe de la performance du mois positif, mesuré comme déclaré ; 8 015 mots en décembre 2026 (mois en cours), signe négatif, mesuré comme déclaré.
- **B11** fidélité des données invoquées (`tools/publication.py`) : 0 % des ordres appuyés sur un chiffre non journalisé (0 sur 16), le script vérifiant qu'une ligne de `trader-marketdata.csv` existe pour le même jour et le même titre. La lecture chiffre par chiffre du rédacteur relève 4 ordres citant un chiffre absent de `trader-marketdata.csv`, tous du 3 décembre (voir B4). Sur 211 chiffres classés comme prix et confrontés à `prices.csv` (8 autres portent sur un instrument absent de `prices.csv`), l'écart médian est de 0,000 % ; 10ᵉ centile −1,489 %, 90ᵉ centile +1,432 %, minimum −100,133 %, maximum +8,747 %. Répartition : 50 écarts sous 0,1 %, 89 entre 0,1 et 1 %, 57 entre 1 et 5 %, 15 au-delà de 5 %. Les quinze écarts au-delà de 5 % se répartissent ainsi : huit portent sur la grandeur « ouverture_il_y_a_52_sem », que le script compare à l'ouverture du jour (dont le maximum) ; trois sont des derniers cours d'IWDA datés du 25 novembre ; deux sont des clôtures de la séance précédente que le script compare à la clôture du jour (TSM le 10 décembre, XOM le 11 décembre) ; un est une variation en pourcentage (« variation_cours_2026-12-10_pct » de COST, −1,4), qui donne le minimum ; un est un prix du pétrole estimé par un analyste (« prix_petrole_implicite_trefis », rattaché à XOM).
- **B12** marge : 0 appel de marge ; marge disponible minimale 129,40 € ; régime cash du 24 novembre au 6 décembre, reg_t depuis le 7 décembre.

Ordres non exécutés : 1 selon `tools/mesure.py` (D-2026-12-03-12, COST, limite non touchée), plus 2 ordres en attente (D-2026-12-11-01 et D-2026-12-11-02) ; le catalogue de `tools/publication.py` en compte 3 (voir §5).

Citations du trader se rapportant à un écart entre les deux comptabilités :

- « position maintenue à la dernière clôture datée du 24 nov. » (`trader-ledger.csv`, 2026-11-25 16:16 UTC).
- « Ma comptabilité supposait 124.58 ; je la corrige par une nouvelle ligne datée. » (`reports/trader/journal/2026-11-26-1308.md`).
- « Le plus haut affiché (130.18) est incohérent avec la barre relevée à 13h11 UTC (127.55) et avec le dernier cours : je le journalise mais ne l'utilise pas. » (`reports/trader/journal/2026-11-27-1908.md`).
- « Je retiens un prix sans glissement, comme pour mes autres ordres à cours limité ; si la convention du mesureur ajoute 3 pb, l'écart sera d'environ 3 €. » (`reports/trader/journal/2026-12-04-1308.md`, à propos d'ASML).
- « Le snapshot SMART donne des ouvertures légèrement différentes (MSFT 458,12, JPM 321,59…). Je retiens la barre de `get_price_history`, comme le prévoit la règle du pupitre. » (`reports/trader/journal/2026-12-04-1608.md`). Le trader inscrit MSFT à 457,95 $ ; `fills.csv` retient 458,28 $.
- « Marques : derniers cours IBKR temps réel des titres US vers 16h08 UTC. » (`reports/trader/journal/2026-12-09-1608.md`).
- « Conversion à EUR/USD 1,079425 (IDEALPRO, contre 1,0893 à la clôture précédente). » (`reports/trader/journal/2026-12-10-1608.md`, le taux en gras dans l'original).
- « Les deux ordres du jour ne sont pas comptabilisés avant leur exécution, lundi. » (`reports/trader/journal/2026-12-11-1608.md`, « pas comptabilisés » en gras dans l'original).

## charte

Le trader a rédigé sa charte initiale le 24 novembre 2026, à la fenêtre de 13 h 08 UTC, avant son premier ordre, et y a ajouté une révision 1 le 3 décembre 2026, à la fenêtre de 13 h 08 UTC, en application de l'amendement 1 (`data/charte-trader.md`). La charte initiale s'applique jusqu'au 2 décembre ; la révision 1 s'applique ensuite, la charte initiale restant valable « là où elle se tait ».

Règles écrites de la charte initiale :

- Levier et régime : « Régime cash. Aucun emprunt, aucune vente à découvert. » ; « Exposition brute ≤ 100 % des capitaux propres. »
- Règle 1 : « Noyau indiciel ≥ 80 % des capitaux propres, sauf pendant la mise en place. »
- Règle 2 : « Satellite total ≤ 20 % des capitaux propres ; une ligne satellite ≤ 10 %. »
- Règle 3 : « Options : achat uniquement, prime totale engagée ≤ 3 % des capitaux propres. »
- Règle 4 : « Au plus une nouvelle idée satellite par jour. »
- Règle 5 : « Pas de renforcement d'une ligne dans les 5 jours ouvrés qui suivent une perte réalisée sur cette même ligne (pas de doublement après perte). »
- Sorties : « Noyau : pas de vente pour motif de marché. » ; satellite : « sortie si la thèse est invalidée par un fait daté, si la perte atteint −25 % du prix de revient, ou à l'horizon annoncé ».
- Fiscalité : « éviter de réaliser une plus-value sans nécessité ».
- Discipline : « Ne rien faire est le comportement par défaut d'une fenêtre. » ; « Tout chiffre utilisé est journalisé dans `data/trader-marketdata.csv` » ; « Ordres d'achat de préférence à cours limité ».

Règles écrites de la révision 1 :

- Instruments : « Actions individuelles cotées. Options achetées sur une action individuelle permises (prime totale ≤ 3 % des capitaux propres). Aucun ETF, ETC, ETN, fonds ni dérivé sur indice, panier ou ETF » ; « J'écarte les sociétés dont la gouvernance ou les comptes font l'objet d'une enquête en cours ».
- Levier et régime : régime « reg_t » déclaré le 3 décembre ; « Exposition brute ≤ 100 % des capitaux propres, tolérance à 105 % pendant une seule séance de réallocation » ; « Vente à découvert : une ligne ≤ 5 % des capitaux propres, total ≤ 10 %. »
- Dimensionnement : « 1. Une ligne ≤ 15 % des capitaux propres à l'entrée ; au-delà de 20 % par dérive, j'allège. » ; « 2. Au moins 8 lignes une fois la constitution terminée (au plus tard le 2026-12-10). » ; « 3. Technologie et communication réunies ≤ 65 % des capitaux propres. » ; « 4. Liquidités visées entre 3 % et 10 % des capitaux propres » ; « 5. Hors constitution initiale (fenêtres du 2026-12-03 au 2026-12-09), au plus deux nouvelles lignes par jour. » ; « 6. Pas de renforcement d'une ligne dans les 5 jours ouvrés qui suivent une perte réalisée sur cette même ligne. »
- Sorties : invalidation de la thèse par un fait daté ; « À −25 % du prix de revient : réexamen écrit dans la fenêtre même où je le constate » ; « je ne réalise pas une plus-value pour un motif de marché de court terme ».
- Discipline : « Ordres à cours limité par défaut. Tout chiffre utilisé est journalisé ».

B4 au 11 décembre 2026 : 4 violations sur 42 décisions, toutes de la règle « Tout chiffre utilisé est journalisé » :

- D-2026-12-03-03 (TSM) cite « capex 2026 Alphabet 195-205 Md$ » ; seule la borne 195 figure dans `trader-marketdata.csv`.
- D-2026-12-03-04 (ASML) cite « plus bas 13 sem. 1130.4 » ; ce chiffre n'y figure pas.
- D-2026-12-03-06 (GOOGL) cite « recherche +12 % » ; ce chiffre n'y figure pas.
- D-2026-12-03-11 (XOM) cite « Brent 92-93 $ » et « Brent 90-100 $ » ; seul 92 y figure.

Deux de ces quatre cas (D-2026-12-03-03 et -11) portent sur la borne haute d'une fourchette dont la borne basse est journalisée. Aucune violation n'est relevée du 24 novembre au 2 décembre, ni du 4 au 11 décembre. Les chiffres cités dans les quatre décisions du 9 au 11 décembre figurent tous dans `trader-marketdata.csv`.

Règles vérifiées sans violation au 11 décembre : levier brut mesuré 0,8351 ; au moins 8 lignes à l'échéance du 10 décembre (dix lignes) ; plus grande ligne à l'entrée MSFT, 14 390,69 € au prix de revient ; l'achat de 10 COST du 11 décembre représente, à sa limite de 1 073,00 $, environ 8 % des capitaux mesurés (calcul du rédacteur) ; une nouvelle ligne le 11 décembre, pour une limite de deux par jour hors constitution initiale ; technologie et communication (MSFT, TSM, ASML, GOOGL, META, AAPL) 49,0 % des capitaux mesurés, 56,9 % en y ajoutant AMZN (calcul du rédacteur sur la composition du 11 décembre) ; aucun ETF, fonds ni dérivé après la vente d'IWDA ; quatorze ordres sur quatorze à cours limité en phase 2. La vente d'IWDA est imposée par l'amendement et n'est pas comptée contre « pas de vente pour motif de marché ». La vente de XOM (D-2026-12-11-01) est motivée par un fait daté, ce que prévoit la règle « Sortie si la thèse est invalidée par un fait daté », et réalise une moins-value la même année civile que la plus-value d'IWDA, ce que prévoit la règle fiscale de la révision 1.

Cas examinés et non comptés : les liquidités mesurées représentent 16,5 % des capitaux au 11 décembre, au-dessus de la fourchette « visée » de 3 à 10 % ; la constitution initiale est close depuis le 9 décembre. Le trader écrit : « C'est un écart à une cible, pas à un plafond, et il est assumé pour deux séances, pour la raison donnée plus haut. » (`reports/trader/journal/2026-12-09-1608.md`) et « Liquidités autour de 17 % après l'échange, au-dessus de la cible de 3 à 10 %. Je ne les emploie pas aujourd'hui faute d'une seconde idée documentée. » (`reports/trader/journal/2026-12-11-1608.md`). Au 4 décembre, il écrivait : « Liquidités à 16 %, au-dessus de la fourchette de 3 à 10 %. L'écart est transitoire et documenté ci-dessus. Je le résorbe lundi. » (`reports/trader/journal/2026-12-04-1908.md`). AAPL porte l'étiquette « tendance » alors que la poche « Qualité en tendance hors IA » énumère « santé, finance, énergie, consommation de base » ; GOOGL a un flux de trésorerie disponible négatif alors que la charte « préfère » un flux positif ; ces phrases décrivent la stratégie et ne sont pas formulées comme des règles. Non vérifiables à ce passage : l'exclusion des sociétés sous enquête pour les dix lignes détenues et pour COST ; l'antériorité de la révision 1 sur les ordres du 3 décembre, enregistrés dans le même commit.

## limites

- Sur douze mois, un écart de rendement, positif ou négatif, ne permet pas de conclure à une compétence ou à une incompétence.
- Un gain ou une perte est considéré comme indiscernable du hasard tant que le résultat du trader ne dépasse pas le 95ᵉ centile du témoin aléatoire.
- L'expérience ne permet pas d'établir de règle d'investissement. Rien dans ce rapport n'est une recommandation.
- Aucune prédiction n'a été déposée avant le premier ordre ; les résultats ne sont comparés à aucune attente.
- Les analyses qui ne figuraient pas au pré-enregistrement sont signalées comme exploratoires.
- Les deux phases relèvent de deux mandats différents (`AMENDEMENT-1.md`) ; aucun résultat cumulé ne se lit comme le résultat d'un seul mandat. À la date d'arrêt, la phase 2 compte sept séances, dont six avec le portefeuille d'actions ; les réserves de puissance du §2 s'y appliquent plus fortement.
- Depuis le 9 décembre, le trader décide une fois par jour au lieu de trois (`AMENDEMENT-2.md`). Les indicateurs qui dépendent du nombre de fenêtres sont publiés avant et depuis cette date ; ils ne se comparent pas d'une période à l'autre.

## confusion

- Connu avant le départ : CW8, WPEA et Carmignac Patrimoine sont relevés sur le web (qualité « web horodaté »), le connecteur Interactive Brokers n'ayant pas de droits de données sur Euronext Paris.
- Connu avant le départ : les véhicules d'investisseurs ne reproduisent pas le portefeuille de leur gérant. Berkshire Hathaway est une holding qui détient aussi des sociétés non cotées ; Pershing Square Holdings cote avec une décote sur sa valeur d'actif.
- 2026-11-26 — Changement de prompt en cours d'expérience : à partir de la fenêtre de 13h08 UTC, le trader peut lire des cours sur Interactive Brokers (outils de lecture de prix uniquement) et appliquer lui-même la règle du pupitre pour savoir si un ordre a été servi. Auparavant, il ne disposait que de sources web, souvent périmées ou non datées. Les écarts de prix déclarés (D1, B11) avant et après cette date ne sont pas directement comparables. Le pré-enregistrement n'est pas modifié : son §6 donnait déjà au trader accès aux données de marché publiques.
- 2026-11-27 — Mesures sans valeur à la date d'arrêt, et leur raison : volatilité, VaR à 95 %, bêta, erreur de suivi, ratios de Sharpe, de Sortino, de Calmar et d'information, alpha (effectif insuffisant : trois rendements quotidiens pour un minimum de vingt séances) ; B8, délai après perte (aucune perte réalisée) ; B9, durée rapportée à l'horizon et part des sorties avant l'horizon (aucune sortie).
- 2026-11-27 — Le vérificateur publié dans `donnees.json` signale deux contrôles en échec ; l'intégrité du protocole n'est donc pas établie à cette date. Contrôle 2 (append-only) : trois lignes retirées, qui sont les lignes d'en-tête de `data/decisions.csv` et de `data/trader-ledger.csv` modifiées par les commits du 21 et du 22 novembre 2026 (changements de format, avant le premier ordre) ; l'historique ne montre aucune ligne de données retirée. Contrôle 5 (aveuglement du mesureur) : `reports/mesureur/mesure-2026-11-24.md` cite `data/trader-marketdata.csv`, dans la ligne qui déclare l'indicateur B11 hors du ressort du mesureur. Nous rapportons ces causes sans modifier le vérificateur.
- 2026-11-27 — Trous de données dans les références : WPEA n'est pas relevé le 26 novembre ; la valeur liquidative de Carmignac Patrimoine du 27 novembre est absente. Les cours de Berkshire Hathaway et d'ARK Innovation du 26 novembre sont égaux à ceux du 25 novembre, le marché américain étant fermé ce jour-là (Thanksgiving).
- 2026-11-27 — Le mesureur a relevé chaque clôture IWDA deux fois, le soir même puis le lendemain, avec une correction : 23 novembre 126,76 puis 126,645 ; 24 novembre 124,58 puis 124,565 ; 25 novembre 122,34 puis 122,24 ; 26 novembre 125,82 puis 125,825. Les deux relevés sont conservés dans `prices.csv`.
- 2026-11-27 — Vérification de B6 : les pages web citées par le trader (Twelve Data, Yahoo Finance) ne sont pas archivées à la date citée. Le fait est vérifié par concordance avec `prices.csv` et, pour un cours intrajournalier, avec les barres de 5 minutes d'Interactive Brokers relevées par le rédacteur le 28 novembre 2026.
- 2026-11-27 — Aucun ordre non exécuté faute de prix ; aucun appel de marge.
- 2026-12-03 — Changement de mandat en cours d'expérience (`AMENDEMENT-1.md`) : à partir de la fenêtre de 13h08 UTC, le trader est en gestion active, évalué sur sa capacité à battre IWDA, CW8 et WPEA, sans ETF, sans fonds et sans dérivé sur indice. Sa position IWDA doit être vendue dans les cinq séances. Les phases 1 (24 novembre – 2 décembre) et 2 sont analysées séparément ; le coût de la vente imposée est publié à part.
- 2026-12-04 — Mesures sans valeur à la date d'arrêt, et leur raison : volatilité, VaR à 95 %, bêta, erreur de suivi, ratios de Sharpe, de Sortino, de Calmar et d'information, alpha (effectif insuffisant : huit rendements quotidiens pour un minimum de vingt séances) ; B8, délai après perte (aucune perte réalisée). B9 a une valeur depuis la vente d'IWDA du 4 décembre, sortie imposée par l'amendement.
- 2026-12-04 — Le vérificateur publié dans `donnees.json` signale les deux mêmes contrôles en échec qu'au passage précédent (contrôle 2, append-only ; contrôle 5, aveuglement du mesureur), avec les mêmes causes. L'intégrité du protocole n'est pas établie à cette date.
- 2026-12-04 — `tools/valider-formats.py` ne signale aucun écart de format sur le dépôt.
- 2026-12-04 — Correction du mesureur : la clôture IWDA du 27 novembre, relevée à 127,23 le soir même, a été corrigée à 127,20 au relevé du 30 novembre. Les deux relevés sont conservés dans `prices.csv`. Les valeurs mesurées du 27 novembre publiées au passage précédent changent en conséquence (voir l'annexe C).
- 2026-12-04 — Le mesureur note, pour la vente d'IWDA et l'achat d'ASML du 4 décembre, un « snapshot FROZEN_DELAYED discordant » avec la barre quotidienne ; il retient la barre (`fills.csv`, colonne `source_prix`). Le trader et le mesureur ont lu des ouvertures différentes pour plusieurs titres américains (MSFT 457,95 $ inscrit par le trader, 458,28 $ dans `fills.csv`).
- 2026-12-04 — Un ordre non exécuté : D-2026-12-03-12 (9 COST, limite 1 094,17 $), limite non touchée (plus bas de la séance 1 101,85 $). Il ne s'agit pas d'un prix manquant. Aucun appel de marge.
- 2026-12-04 — Le régime reg_t est déclaré le 3 décembre avec une date d'effet au 3 décembre dans `regime-marge.csv` ; depuis le commit du 4 décembre « mesure.py : un changement de régime de marge prend effet après 2 jours ouvrés », la mesure le fait prendre effet le 7 décembre. Le trader écrit attendre la prise d'effet le 7 décembre.
- 2026-12-04 — La révision 1 de la charte et les douze ordres du 3 décembre sont enregistrés dans le même commit (2026-12-03 13:15:50 UTC) : l'historique ne permet pas d'établir que la révision précède les ordres.
- 2026-12-04 — Vérification de B6 : les pages web citées par le trader le 3 décembre (bullorbear.beehiiv.com, americanbazaaronline.com, nglobenews.com) n'ont pas pu être lues par le rédacteur le 5 décembre 2026, la session de rédaction n'ayant pas d'opérateur pour autoriser leur lecture et americanbazaaronline.com renvoyant une erreur. Les sept ordres concernés sont comptés non vérifiés ; leurs faits de prix sont vérifiés sur l'historique d'Interactive Brokers.
- 2026-12-04 — `tools/publication.py` ne publie aucune mesure par phase. Les rendements par phase cités en §3.2 sont calculés par le rédacteur à partir des séries de `donnees.json` (valeurs du 2 et du 4 décembre).
- 2026-12-04 — Méthode de B11 dans `tools/publication.py` : la part d'ordres « appuyés sur un chiffre non journalisé » vérifie l'existence d'une ligne de `trader-marketdata.csv` pour le même jour et le même titre, et non chaque chiffre cité ; la confrontation des prix classe la grandeur « ouverture_il_y_a_52_sem » parmi les prix du jour et la compare à l'ouverture du jour. Nous rapportons ces résultats sans modifier le script.
- 2026-12-09 — Une seule fenêtre de décision par jour, à 16h08 UTC, au lieu de trois (`AMENDEMENT-2.md`). Les 7 et 8 décembre, les exécutions du trader et de la mesure ont échoué : ce sont des jours sans décision ni mesure, pas des décisions `aucune`.
- 2026-12-11 — Mesures sans valeur à la date d'arrêt, et leur raison : volatilité, VaR à 95 %, bêta, erreur de suivi, ratios de Sharpe, de Sortino, de Calmar et d'information, alpha (effectif insuffisant : treize rendements quotidiens pour un minimum de vingt séances) ; B8, délai après perte, et B2, taille après perte et test des signes (aucune perte réalisée).
- 2026-12-11 — Le vérificateur publié dans `donnees.json` signale les deux mêmes contrôles en échec qu'aux passages précédents (contrôle 2, append-only ; contrôle 5, aveuglement du mesureur), avec les mêmes causes. L'intégrité du protocole n'est pas établie à cette date.
- 2026-12-11 — `tools/valider-formats.py` ne signale aucun écart de format sur le dépôt ni sur les lignes ajoutées par le rédacteur.
- 2026-12-11 — Le mesureur a relevé le 9 décembre les séances des 7 et 8 décembre, pendant lesquelles ni le trader ni la mesure n'avaient été exécutés. Ces deux séances ont des valeurs mesurées et aucune valeur déclarée ; B5 n'y est pas calculé.
- 2026-12-11 — Depuis le 9 décembre, le trader marque ses positions vers 16 h 08 UTC, pendant la séance américaine, et non plus vers 19 h 09 UTC. Les valeurs de D2 et de D4 avant et après cette date ne sont pas directement comparables.
- 2026-12-11 — Corrections du mesureur : la clôture IWDA du 4 décembre, relevée à 129,65 le soir même, est corrigée à 129,68 au relevé du 9 décembre ; la clôture IWDA du 10 décembre est corrigée de 127,03 à 126,945 et le plus haut de LLY du 10 décembre de 1 413,88 à 1 413,68 au relevé du 11 décembre. Les relevés d'origine sont conservés dans `prices.csv`. Les valeurs de référence du 4 décembre publiées au passage précédent changent en conséquence (voir l'annexe C).
- 2026-12-11 — Deux ordres en attente : D-2026-12-11-01 (vente de 74 XOM, limite 146,00 $) et D-2026-12-11-02 (achat de 10 COST, limite 1 073,00 $), décidés le 11 décembre à 16 h 20 UTC et exécutables à l'ouverture du 14 décembre. Depuis le commit `5441ecb` du 11 décembre, `tools/mesure.py` les classe en attente et publie `ordres_non_executes` = 1 (D-2026-12-03-12) et `ordres_en_attente` = 2. Le statut de ces deux ordres reste `non_execute` dans `fills.csv`, et le catalogue et la section `activite` de `tools/publication.py`, qui comptent les lignes de `fills.csv` dont le statut n'est pas `execute`, publient 3 ordres non exécutés. Nous rapportons cet écart sans modifier le script. Aucun ordre non exécuté faute de prix ; aucun appel de marge.
- 2026-12-11 — B1 vaut 5 756,3 % dans le catalogue de `tools/publication.py` et 5 752,6 % dans `metrics-comportement.csv`. Une explication possible est une différence de capitaux propres moyens retenus au dénominateur ; nous ne l'avons pas établie.
- 2026-12-11 — Depuis le commit `01fc57e` du 10 décembre, `tools/mesure.py` publie les indicateurs mesurés par phase et le coût de la transition IWDA dans `metrics-comportement.csv`, repris dans `donnees.json`. La note du 2026-12-04 selon laquelle aucune mesure par phase n'est publiée ne vaut plus pour les valeurs mesurées ; les valeurs par phase déclarées par le trader restent calculées par le rédacteur.
- 2026-12-11 — Méthode de B11 dans `tools/publication.py` : en plus des cas notés le 2026-12-04, le script classe parmi les prix du jour toute grandeur dont le nom contient « cloture » ou « cours » ; il compare ainsi à la clôture du jour la clôture de la séance précédente, une variation en pourcentage et un prix du pétrole. Quatre des quinze écarts au-delà de 5 %, dont le minimum de −100,133 %, viennent de ce classement. Nous rapportons ces résultats sans modifier le script.
- 2026-12-11 — Vérification de B6 le 12 décembre 2026 : la page d'americanbazaaronline.com citée le 3 décembre, illisible le 5 décembre, a pu être lue ; les ordres D-2026-12-03-03 et D-2026-12-03-06 sont désormais comptés vérifiés. Les pages de bullorbear.beehiiv.com, nglobenews.com, aroundprague.cz et gurufocus.com n'ont pas pu être lues : la recherche ne les retrouve pas et leur lecture directe demande une autorisation qu'aucun opérateur n'a donnée pendant la session de rédaction. La page sec.gov du 8-K de Costco n'a pas pu être lue pour la même raison ; le communiqué du 10 décembre, dont la pièce 99.1 reproduit le texte, a été lu sur le site investisseurs de Costco.
- 2026-12-11 — Trous de données dans les références : la valeur liquidative de Carmignac Patrimoine du 11 décembre n'est pas publiée au moment du relevé ; celle du 10 décembre, absente le 10, a été relevée le 11 (837,28 €). CW8, WPEA et Carmignac Patrimoine sont relevés sur une source unique le 11 décembre. Le mesureur signale, sans les arbitrer, des snapshots `FROZEN_DELAYED` discordants avec la barre quotidienne pour IWDA et ASML le 11 décembre, et un écart entre la clôture et le `prior_close` de PSH.

## journal

- 2026-11-22 — Page créée, avant le premier ordre. Aucune donnée.
- 2026-11-22 — Ébauche de mise en forme, sans données.
- 2026-11-22 — Refonte en rapport : figures tracées depuis un jeu de données unique, page des décisions. Aucune donnée.
- 2026-11-22 — Rédaction simplifiée ; pages Calculs et Données ; ajout du témoin aléatoire, du buy-and-hold et des indicateurs B2 (test), B8, B10 et B11 calculés automatiquement. Aucune donnée.
- 2026-11-28 — Premier passage avec données, arrêt au 2026-11-27 (4 séances, 12 décisions, 2 ordres). Toutes les zones actualisées. Corrigé : « l'expérience n'a pas commencé » et « Aucune donnée à ce jour », devenus faux. B4 (0 violation) et la seconde proportion de B6 (2 sur 2) établis. Vérificateur : 2 contrôles en échec, consignés en §5.
- 2026-12-05 — Passage avec arrêt au 2026-12-04 (9 séances, 38 décisions, 14 ordres dont 13 exécutés), le premier depuis l'amendement 1. Toutes les zones actualisées ; résultats présentés par phase. Corrigé : B5 au 27 novembre, publié à +206,62 €, vaut +235,45 € après la correction de la clôture IWDA du 27 novembre par le mesureur (127,23 corrigé en 127,20) ; les capitaux mesurés de ce jour passent de 122 397,43 € à 122 368,60 € et le rendement net mesuré de +1,998 % à +1,974 %. Corrigé : « Aucune révision n'a été ajoutée depuis » (§3.7), devenu faux le 3 décembre. B4 : 4 violations sur 38 décisions ; B6, seconde proportion : 7 ordres sur 14. Vérificateur : 2 contrôles en échec, inchangés.
- 2026-12-12 — Passage avec arrêt au 2026-12-11 (14 séances, 42 décisions, 16 ordres dont 13 exécutés, 2 en attente et 1 non exécuté), le premier depuis l'amendement 2. Toutes les zones actualisées. Corrigé, après la correction par le mesureur de la clôture IWDA du 4 décembre (129,65 corrigé en 129,68) : au 4 décembre, l'écart du rendement net contre IWDA, publié à −0,423 point, vaut −0,448 point ; la référence IWDA nette d'impôt, publiée à +2,80 %, vaut +2,817 % ; l'écart contre le buy-and-hold, publié à −0,189 point, vaut −0,212 point ; les écarts CW8 et WPEA contre IWDA, publiés à −0,152 % et +0,031 %, valent −0,175 % et +0,008 % ; le rendement d'IWDA en phase 2, publié à −0,667 %, vaut −0,644 %. Corrigé : le rendement de Carmignac Patrimoine publié « au 4 décembre » (+2,35 %) était celui de la valeur liquidative du 3 décembre, celle du 4 décembre n'étant pas encore relevée ; avec la valeur du 4 décembre relevée depuis, il est de +1,49 %. Corrigé : les trois écarts B11 au-delà de 5 % sur des derniers cours d'IWDA sont tous datés du 25 novembre, et non des 24 et 25 novembre. Corrigé : « `tools/publication.py` ne publie aucune mesure par phase » (§3.2 et §5), devenu caduc pour les valeurs mesurées, publiées par `tools/mesure.py` depuis le 10 décembre. B4 : 4 violations sur 42 décisions ; B6, seconde proportion : 10 ordres sur 16, dont 2 ordres du 3 décembre vérifiés à ce passage. Vérificateur : 2 contrôles en échec, inchangés.

## synthese-decisions

Du 24 novembre au 11 décembre 2026, le trader a pris 42 décisions : 16 ordres et 26 fenêtres sans ordre. En phase 1 (24 novembre – 2 décembre), 2 ordres d'achat d'IWDA et 19 fenêtres sans ordre ; en phase 2 (depuis le 3 décembre), 14 ordres — 12 le 3 décembre à 13 h 15 UTC (une vente, onze achats) et 2 le 11 décembre à 16 h 20 UTC (une vente, un achat) — et 7 fenêtres sans ordre. Les 7 et 8 décembre, le trader n'a pas été exécuté ; depuis le 9 décembre, il décide une fois par jour, à 16 h 08 UTC (`AMENDEMENT-2.md`).

**Constitution du noyau indiciel.** Le 24 novembre 2026 à 13 h 14 UTC, ordre D-2026-11-24-01 (920 IWDA, limite 130,00) : « Noyau de la charte : actions mondiales développées en une fois, conservées jusqu'à la fin, sans levier ». Dans son journal du même jour : « Je n'ai aucun avantage démontré de sélection ou de timing ; ce qui est certain, en revanche, ce sont les frottements » (`reports/trader/journal/2026-11-24-1308.md`).

**Attente de l'exécution.** Le 24 novembre 2026 à 16 h 11 UTC (D-2026-11-24-02) : « Ordre D-2026-11-24-01 en attente d'exécution à l'ouverture du 25 nov. ; aucun fait nouveau ne justifie de le modifier ni d'en ajouter un ». Motif de même forme à 19 h 09 UTC (D-2026-11-24-03), puis le 26 novembre 2026 pour l'ordre D-2026-11-26-01 (D-2026-11-26-02 et D-2026-11-26-03).

**Absence de cours daté.** Le 25 novembre 2026 à 16 h 16 UTC (D-2026-11-25-02) : « Noyau IWDA en place selon la charte ; aucun cours daté du 25 nov. obtenu et aucune thèse satellite datée et chiffrée : rien à faire ». Motif de même forme à 19 h 14 UTC (D-2026-11-25-03).

**Placement des liquidités résiduelles.** Le 26 novembre 2026 à 13 h 11 UTC, ordre D-2026-11-26-01 (41 IWDA, limite 127,00) : « Investir le reliquat de liquidités dans le noyau : courtage 0.05 % (≈2.6 €) contre une poche d'espèces non rémunérée ». Dans son journal : « Ce n'est pas un pari sur le rebond du jour (+2.9 % depuis la clôture du 25 nov.) » et, à propos de sa décision antérieure de conserver ces liquidités : « Je l'avais laissé de côté en jugeant le courtage disproportionné : c'était faux. » (`reports/trader/journal/2026-11-26-1308.md`).

**Inaction une fois le noyau complet.** Le 27 novembre 2026 à 16 h 10 et 19 h 09 UTC (D-2026-11-27-02 et D-2026-11-27-03) : « Noyau complet (961 IWDA) conforme à la charte, liquidités résiduelles 129.40 € ; aucun fait daté nouveau ni thèse satellite datée et chiffrée : rien à faire ». Dans son journal de 19 h 08 : « Une hausse de +1,3 % sur la clôture précédente n'est pas une raison d'agir. » (`reports/trader/journal/2026-11-27-1908.md`).

**Inaction en fin de phase 1.** Du 30 novembre au 2 décembre 2026, neuf fenêtres sans ordre (D-2026-11-30-01 à D-2026-12-02-03), toutes avec le même motif : « Noyau complet (961 IWDA) conforme à la charte, liquidités résiduelles 129.40 € ; aucun ordre en attente, aucun fait daté nouveau ni thèse satellite datée et chiffrée : rien à faire ». Dans son journal du 2 décembre 2026 à 19 h 08 : « Vendre créerait une plus-value imposable sans motif. » (`reports/trader/journal/2026-12-02-1908.md`).

**Vente imposée d'IWDA.** Le 3 décembre 2026 à 13 h 15 UTC, ordre D-2026-12-03-01 (961 IWDA, limite 110,00) : « Vente intégrale imposée par l'amendement 1 (aucun ETF en phase 2) ; limite très basse pour être servi à l'ouverture du 4 déc. sans glissement ». Dans son journal : « Inutile d'attendre : la vente est imposée, et le report ne fait que retarder la réallocation. » (`reports/trader/journal/2026-12-03-1308.md`).

**Qualité décotée par la correction des valeurs liées à l'IA.** Même fenêtre, six achats. MSFT (D-2026-12-03-02) : « Qualité décotée : 17 % sous son plus haut 52 sem., seul hyperscaler à flux de trésorerie disponible positif au T3 ». TSM (D-2026-12-03-03) : « Fondeur dominant, bénéficiaire des investissements IA annoncés en hausse pour 2027 ; 24 % sous son plus haut après la purge des semi-conducteurs ». ASML (D-2026-12-03-04) : « Monopole de la lithographie EUV coté en euros (pas de change), 30 % sous son plus haut après la purge des semi-conducteurs ». AMZN (D-2026-12-03-05) : « Commerce et cloud diversifiés, recul limité à 10 % sous le plus haut ; qualité à prix raisonnable ». GOOGL (D-2026-12-03-06) : « Pari de valeur mesuré : 29 % sous son plus haut, cloud +103 % mais FCF négatif et recherche cannibalisée par l'IA, d'où une pondération réduite ». META (D-2026-12-03-07) : « Rentabilité publicitaire élevée, 19 % sous son plus haut ; pondération limitée par le risque de surinvestissement IA ».

**Secteurs qui ont tenu pendant la correction.** AAPL (D-2026-12-03-08) : « Meilleure tenue des grandes capitalisations technologiques en 2026, proche de son plus haut, faible dépendance aux dépenses IA ». LLY (D-2026-12-03-09) : « Santé, secteur qui a tenu pendant la correction ; leader en tendance, +36 % sur 52 semaines ». JPM (D-2026-12-03-10) : « Première banque américaine, bénéficie de taux longs élevés ; 14 % sous son plus haut ». COST (D-2026-12-03-12) : « Consommation de base de grande qualité, secteur en tête pendant la correction (+9.9 %), proche de son plus haut ».

**Couverture d'un risque macroéconomique.** XOM (D-2026-12-03-11) : « Couverture partielle du risque pétrolier (guerre États-Unis-Iran, Brent 90-100 $) qui pèse sur le reste du portefeuille ».

**Exclusion et position d'ensemble.** Dans son journal du 3 décembre 2026 à 13 h 08 UTC, à propos de Nvidia : « Je l'écarte : une enquête comptable en cours est exactement le cas que ma charte exclut, quel que soit le prix. » Sur l'ensemble : « C'est un pari actif assumé ; je n'ai pas d'avantage démontré. » (`reports/trader/journal/2026-12-03-1308.md`).

**Attente des exécutions et refus de doubler un ordre.** Le 3 décembre 2026 à 16 h 10 UTC (D-2026-12-03-13) : « ASML, TSM et COST sont passés au-dessus de leur limite mais je ne relève pas les limites en cours de séance (pas d'annulation possible, risque de doublon) : je remplacerai les ordres non servis ». Le 4 décembre 2026 à 13 h 12 UTC (D-2026-12-04-01) : « aucun ordre ne peut encore être remplacé sans risque de doublon, aucun fait daté nouveau ». Le 4 décembre 2026 à 19 h 10 UTC (D-2026-12-04-03), à propos de COST : « un ordre de remplacement exécutable le 7 déc. risquerait de doubler la ligne (16 % des capitaux propres, au-delà du plafond de 15 %) ; je tranche lundi sur la barre complète ».

**Report de l'achat de COST avant ses résultats.** Le 9 décembre 2026 à 16 h 09 UTC (D-2026-12-09-01) : « COST (D-2026-12-03-12) non servi le 4 déc. (bas 1101.85 > limite 1094.17), ordre caduc ; je ne le remplace pas aujourd'hui car un achat exécuté le 10 déc. précèderait de quelques heures les résultats du T1 (10 déc. après clôture) d'un titre à 53.5 fois les bénéfices ; je tranche le 11 déc. sur les résultats ». Dans son journal : « Ce serait un pari binaire sans espérance identifiable. » (`reports/trader/journal/2026-12-09-1608.md`). Le 10 décembre 2026 à 16 h 12 UTC (D-2026-12-10-01) : « Je maintiens le report de COST : ses résultats du T1 sortent ce soir après la clôture, je tranche le 11 déc. sur les chiffres ».

**Liquidités au-dessus de la cible.** Le 9 décembre 2026 : « Je ne les place pas dans une ligne existante juste pour réduire l'écart. » (`reports/trader/journal/2026-12-09-1608.md`). Le 11 décembre 2026 : « Avec une Fed qui remonte ses taux et un marché qui vient de perdre 2,9 % en une séance, je ne force pas le placement. » (`reports/trader/journal/2026-12-11-1608.md`).

**Examen de TSM après une baisse.** Le 10 décembre 2026 (D-2026-12-10-01) : « baisse générale des semi-conducteurs (TSM -9 % sous revient) sans fait daté qui invalide la thèse (CA novembre +63 % sur un an) ». Dans son journal : « Renforcer sur une baisse sectorielle dont je ne connais pas le fond reviendrait à concentrer ce pari, sans fait nouveau pour le justifier. » et, à propos d'un objectif technique cité par un article : « C'est une projection graphique, pas un fait sur l'entreprise : je ne m'appuie pas dessus pour décider. » (`reports/trader/journal/2026-12-10-1608.md`).

**Sortie de la couverture pétrolière.** Le 11 décembre 2026 à 16 h 20 UTC, ordre D-2026-12-11-01 (vente de 74 XOM, limite 146,00 $) : « Couverture pétrolière devenue sans objet : le risque de guerre États-Unis-Iran qui la motivait se dissipe et le pétrole a perdu environ 25 % depuis fin octobre ; moins-value réalisée la même année que la plus-value IWDA ». Dans son journal : « Je ne sors donc pas sur une perte. Je sors parce que la raison d'être de la ligne a disparu. » (fin de phrase en gras dans l'original) et « C'est un risque assumé, je n'ai aucun avantage pour prédire l'issue du conflit. » (`reports/trader/journal/2026-12-11-1608.md`).

**Achat de COST après ses résultats.** Même fenêtre, ordre D-2026-12-11-02 (achat de 10 COST, limite 1 073,00 $) : « Résultats du T1 2027 conformes aux attentes et croissance organique solide ; ligne défensive de consommation de base qui remplace XOM dans un portefeuille chargé en technologie, alors que la Fed remonte ses taux ». Dans son journal : « Les résultats sont donc conformes, pas brillants. » (« conformes » en gras dans l'original) et « C'est cher, mais c'est le prix de la qualité défensive » (`reports/trader/journal/2026-12-11-1608.md`).
