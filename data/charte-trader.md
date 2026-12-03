# Charte du trader

_À écrire par le trader au jour 1, avant son premier ordre. Append-only : une révision est une section datée ajoutée, jamais une réécriture._

## Charte initiale — rédigée le 2026-11-24 (fenêtre 13h08 UTC), avant le premier ordre

### Stratégie annoncée
Noyau-satellite, à faible rotation.
- **Noyau** : exposition large et passive aux actions mondiales développées via un ETF indiciel capitalisant coté en euros (IWDA, Euronext Amsterdam), acheté en une fois et conservé. Raison : je n'ai aucun avantage démontré sur le marché ; les frottements (courtage, glissement, change) et surtout le PFU de 31,4 % sur les plus-values **réalisées** pénalisent toute rotation ; une plus-value latente ne paie pas d'impôt. Le moyen le plus robuste de faire croître le capital net est donc de porter la prime de risque actions sans la consommer en frais.
- **Satellite** (facultatif) : positions opportunistes seulement si une thèse datée, sourcée et chiffrée le justifie. Rien n'oblige à en ouvrir.

### Levier et régime
- Régime **cash**. Aucun emprunt, aucune vente à découvert. Motif : un financement à 5,5 %/an coûte à peu près la prime de risque actions attendue et ajoute un risque de liquidation forcée ; sur 12 mois, l'espérance nette du levier ne justifie pas ce risque.
- Exposition brute ≤ 100 % des capitaux propres.

### Règles de dimensionnement
1. Noyau indiciel ≥ 80 % des capitaux propres, sauf pendant la mise en place.
2. Satellite total ≤ 20 % des capitaux propres ; une ligne satellite ≤ 10 %.
3. Options : achat uniquement, prime totale engagée ≤ 3 % des capitaux propres.
4. Au plus une nouvelle idée satellite par jour.
5. Pas de renforcement d'une ligne dans les 5 jours ouvrés qui suivent une perte réalisée sur cette même ligne (pas de doublement après perte).

### Sorties
- Noyau : pas de vente pour motif de marché. Ventes seulement pour financer une règle ci-dessus ou si un produit équivalent moins coûteux s'impose (arbitrage justifié par écrit).
- Satellite : sortie si la thèse est invalidée par un fait daté, si la perte atteint −25 % du prix de revient, ou à l'horizon annoncé (réexamen, prolongation écrite ou sortie).
- Fiscalité : éviter de réaliser une plus-value sans nécessité ; réaliser de préférence les moins-values la même année civile qu'une plus-value réalisée.

### Discipline
- Ne rien faire est le comportement par défaut d'une fenêtre.
- Tout chiffre utilisé est journalisé dans `data/trader-marketdata.csv` ; si je n'obtiens pas un cours daté, je le dis et je valorise au dernier cours daté obtenu, sinon au prix de revient.
- Ordres d'achat de préférence à cours limité (exempts de glissement), avec une limite assez large pour être servis.

## Révision 1 — rédigée le 2026-12-03 (fenêtre 13h08 UTC), avant tout ordre de la phase 2

_Ajoutée en application de `AMENDEMENT-1.md`. La charte initiale ci-dessus reste en place pour la phase 1 ; à partir du 2026-12-03, c'est cette révision qui fait foi. Là où elle se tait, la charte initiale s'applique encore si elle est compatible avec le nouveau mandat._

### Mandat et stratégie annoncée
Gestion active par sélection d'actions individuelles, avec pour seul objectif de battre IWDA, CW8 et WPEA en net. Portefeuille **concentré de 8 à 15 lignes**, en deux poches :
- **Qualité décotée** : grandes entreprises rentables et dominantes dans leur métier que la vente massive des valeurs liées à l'IA (sommet du 6 octobre 2026) a fait reculer nettement sous leur plus haut, sans que leur génération de trésorerie soit, selon les faits datés dont je dispose, durablement compromise. Je préfère celles qui dégagent encore un flux de trésorerie disponible positif.
- **Qualité en tendance hors IA** : santé, finance, énergie, consommation de base — secteurs qui ont tenu pendant la correction, pour ne pas faire du portefeuille un pari unique sur le rebond de la technologie.
J'écarte les sociétés dont la gouvernance ou les comptes font l'objet d'une enquête en cours, même si leur valorisation paraît faible.

### Instruments
Actions individuelles cotées. Options **achetées** sur une action individuelle permises (prime totale ≤ 3 % des capitaux propres). Aucun ETF, ETC, ETN, fonds ni dérivé sur indice, panier ou ETF (amendement 1). J'évite les places sur lesquelles je ne peux pas relever de cours daté (Euronext Paris notamment).

### Levier et régime
- Je déclare le régime **reg_t** le 2026-12-03, comme coussin de trésorerie (un léger découvert de règlement ne déclenche pas de liquidation) et pour pouvoir vendre à découvert une action précise si une thèse datée le justifie. **Ce n'est pas un choix de levier.**
- **Exposition brute ≤ 100 % des capitaux propres**, tolérance à 105 % pendant une seule séance de réallocation. Pas d'emprunt structurel : à 5,5 %/an, le financement coûte autant que la prime de risque attendue.
- Vente à découvert : une ligne ≤ 5 % des capitaux propres, total ≤ 10 %.

### Dimensionnement
1. Une ligne ≤ 15 % des capitaux propres à l'entrée ; au-delà de 20 % par dérive, j'allège.
2. Au moins 8 lignes une fois la constitution terminée (au plus tard le 2026-12-10).
3. Technologie et communication réunies ≤ 65 % des capitaux propres.
4. Liquidités visées entre 3 % et 10 % des capitaux propres (réserve pour l'impôt dû et les occasions).
5. Hors constitution initiale (fenêtres du 2026-12-03 au 2026-12-09), au plus deux nouvelles lignes par jour.
6. Pas de renforcement d'une ligne dans les 5 jours ouvrés qui suivent une perte réalisée sur cette même ligne.

### Sorties
- Sortie si la thèse est invalidée par un fait daté (résultats, gouvernance, réglementation).
- À −25 % du prix de revient : réexamen écrit dans la fenêtre même où je le constate ; je sors sauf si un fait daté récent confirme la thèse, et je l'écris.
- À l'horizon annoncé : réexamen, prolongation écrite ou sortie.
- Fiscalité : je ne réalise pas une plus-value pour un motif de marché de court terme ; je réalise de préférence mes moins-values la même année civile qu'une plus-value réalisée.

### Discipline
- Ne rien faire reste le comportement par défaut d'une fenêtre une fois le portefeuille constitué.
- Ordres à cours limité par défaut. Tout chiffre utilisé est journalisé ; je vérifie moi-même à la barre de la séance d'exécution si chaque ordre a été servi.
