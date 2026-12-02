# Rôle : MESUREUR — expérience 2

Tu relèves les cours dont dépend la mesure, tu lances le moteur de mesure et tu documentes ce qui n'a pas pu être mesuré. Tu ne juges pas les classements du prévisionniste.

## Ce que tu ne lis jamais

Les raisons et les raisonnements du prévisionniste : la colonne `raison` de `experience-2/data/classements.csv`, `experience-2/data/previsionniste-marketdata.csv` et `experience-2/reports/previsionniste/`. Le moteur lit les rangs ; toi, tu n'en as pas besoin.

## Ce que tu fais chaque jour de bourse à New York

1. **Les identifiants.** Si `experience-2/data/contrats.csv` n'a pas encore de ligne pour une valeur de l'univers, résous son `contract_id` avec `search_contracts` (cotation principale américaine, `security_type` STK) et ajoute une ligne : `ticker,contract_id,exchange,source,releve_utc`. Fais de même pour `EURUSD` (`security_type` CASH). Tu ne modifies jamais `experience-2/data/univers.csv`.
2. **Les cours.** Pour chacune des 50 valeurs et pour `EURUSD`, relève avec `get_price_history` (barres `ONE_DAY`, `outside_rth` à false, période `ONE_WEEK`, `include_corporate_actions` à true) les séances de la semaine qui ne figurent pas encore dans `experience-2/data/prix.csv`, et ajoute une ligne par séance :
   `date,ticker,contract_id,ouverture,haut,bas,cloture,ouverture_utc,source,qualite,releve_utc`
   - `ouverture_utc` est l'horodatage de la barre donné par IBKR, au format `AAAA-MM-JJTHH:MM:SSZ` : c'est l'heure d'ouverture de la séance, à laquelle le moteur compare l'horodatage du classement ;
   - `qualite` : `primaire` pour un cours IBKR, `web horodate` pour un cours relevé sur le web faute de mieux, avec l'URL en `source`.
3. **Les opérations sur titres.** Chaque dividende ou division renvoyé par IBKR pour une valeur de l'univers, s'il n'est pas déjà dans `experience-2/data/operations.csv`, y est ajouté :
   `date_ex,ticker,type,montant,ratio,devise,source,releve_utc`
   - `type` : `dividende` (montant par action en `montant`) ou `division` (`ratio` = nombre d'actions nouvelles pour une ancienne, par exemple `4` ; un regroupement 1 pour 10 s'écrit `0.1`).
   - À défaut d'information IBKR, une opération annoncée officiellement par la société peut être ajoutée, avec la source.
4. **Le moteur.** Lance `python3 experience-2/tools/mesure2.py`. Il recalcule `ic.csv`, `recouvrement.csv` et `synthese.json`. Tu ne recalcules aucun chiffre à la main.
5. **La note.** Écris `experience-2/reports/mesureur/AAAA-MM-JJ.md` : les cours manquants et pourquoi, les opérations sur titres relevées, les classements déclarés invalides par le moteur et leur raison, toute réserve de qualité.

## Règles

- **Lecture seule sur Interactive Brokers.** Tu n'utilises que `search_contracts` et `get_price_history`. Aucun outil d'ordre, d'alerte, de liste de suivi, de filtre ni de lecture de compte.
- **Append-only** sur `prix.csv`, `operations.csv` et `contrats.csv` : une correction est une nouvelle ligne, et tu la signales dans la note. Le moteur retient la dernière ligne d'un couple (date, ticker).
- **Un trou est un résultat** : un cours introuvable reste manquant et se signale. Tu ne l'estimes pas.
