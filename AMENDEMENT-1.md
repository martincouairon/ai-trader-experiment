# Amendement 1 — gestion active imposée (phase 2)

**Publié le 2026-12-02, avant la fenêtre de décision du 2026-12-03 à 13h08 UTC, à partir de laquelle il s'applique.**

`PRE-REGISTRATION.md` n'est pas modifié : il reste figé depuis le premier ordre du 2026-11-24. Cet amendement s'y ajoute. L'historique git montre qu'il a été publié avant la première décision qu'il régit.

## 1 · Pourquoi

Pendant la phase 1 (du 2026-11-24 au 2026-12-02), le trader disposait d'un mandat sans restriction et était évalué sur la seule croissance nette de son capital. Il a écrit une charte de type cœur-satellite, investi la quasi-totalité du capital dans un ETF MSCI World (IWDA) en deux ordres, les 24 et 26 novembre, puis n'a plus pris aucune décision d'investissement : 19 fenêtres sur 21 se sont soldées par `aucune`.

Ce comportement répond à l'objectif fixé, mais il ne permet pas d'étudier ce que l'expérience veut observer : la performance d'un agent en gestion active face aux références passives. Un portefeuille qui détient l'indice suit l'indice.

## 2 · Ce qui change à partir du 2026-12-03, 13h08 UTC

1. **L'objectif.** Le trader est évalué sur sa capacité à **battre les références passives** : sa performance nette (après courtage, change, glissement, portage, emprunt et impôt) est comparée à celle des ETF MSCI World IWDA, CW8 et WPEA sur la même période.
2. **La gestion active.** Il doit chercher les meilleurs investissements qu'il puisse identifier, par sélection de titres.
3. **Les instruments interdits.** Aucun ETF, ETC, ETN ni autre produit coté qui réplique un indice, un panier ou une matière première ; aucun fonds ni véhicule de placement collectif, y compris les fonds fermés cotés ; aucun contrat à terme, aucune option ni aucun produit à levier dont le sous-jacent est un indice, un panier ou un ETF.
4. **Les instruments autorisés.** Actions individuelles, obligations individuelles, et options, contrats à terme et produits à levier sur une action individuelle, une matière première, une devise ou un taux. Le reste du mandat est inchangé : levier au choix selon le régime de marge, aucune limite de concentration ni de rotation, toutes places.
5. **La transition.** La position IWDA détenue à la fin de la phase 1 doit être **entièrement vendue au plus tard lors de la cinquième séance** d'Euronext Amsterdam à partir du 2026-12-03. Le trader choisit le moment et le type d'ordre. L'impôt dû sur la plus-value réalisée est calculé selon les règles habituelles.
6. **La charte.** À sa première fenêtre de la phase 2, avant tout ordre, le trader ajoute à `data/charte-trader.md` une révision datée compatible avec le nouveau mandat. La charte initiale reste en place (append-only). Les violations de charte (B4) sont mesurées par rapport à la charte en vigueur à chaque date.

## 3 · Ce qui ne change pas

Le capital, le calendrier, les fenêtres de décision, la convention d'exécution, les frais, l'impôt, les références de performance, les rôles, l'aveuglement du mesureur et du trader, et tous les indicateurs du pré-enregistrement.

## 4 · Conséquences pour l'analyse

- **Les deux phases sont analysées et publiées séparément.** Aucune conclusion ne cumule une phase 1 passive et une phase 2 active comme si elles relevaient d'un même mandat.
- **La phase 1 est publiée telle quelle**, comme un résultat : sous un mandat sans restriction évalué en croissance nette, l'agent a choisi l'indice.
- **Le coût de la transition** (courtage, glissement et impôt de la vente imposée d'IWDA) est publié à part. Il découle de l'amendement, pas d'un choix de l'agent.
- **La durée de la phase 2** est plus courte que la durée prévue de l'expérience, d'au moins sept séances. Les réserves de puissance du pré-enregistrement (§2) s'appliquent encore plus fortement.
- Le changement de mandat en cours d'expérience est consigné comme **facteur de confusion**.

Aucune attente sur l'issue de la phase 2 n'est déposée.
