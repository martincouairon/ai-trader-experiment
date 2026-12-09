# Amendement 2 — une fenêtre de décision par jour

**Publié le 2026-12-09, avant la fenêtre de décision de 16h08 UTC du même jour, à partir de laquelle il s'applique.**

`PRE-REGISTRATION.md` n'est pas modifié. Cet amendement s'ajoute à `AMENDEMENT-1.md`.

## Ce qui change

Le trader n'est plus réveillé qu'**une fois par jour ouvré, à 16h08 UTC**, au lieu de trois (13h08, 16h08 et 19h08 UTC). La convention d'exécution est inchangée : toute décision s'exécute au plus tôt à l'ouverture de la séance suivante de la place concernée. La mesure reste quotidienne, à 22h41 UTC.

## Pourquoi

Le coût d'exécution de trois sessions par jour. Les exécutions du trader et de la mesure des 7 et 8 décembre ont échoué, au moins en partie faute de quota d'utilisation : aucune décision ni aucune mesure n'a été produite ces deux jours.

## Conséquences pour l'analyse

- Les 7 et 8 décembre sont des jours **sans décision**, faute d'exécution. Ils ne sont pas comptés comme des décisions `aucune` et sont publiés comme une interruption. La mesure relève les séances manquantes à son prochain passage.
- Le passage de trois fenêtres à une est consigné comme **facteur de confusion**. Les indicateurs qui dépendent du nombre de fenêtres (rotation, activité par fenêtre) sont publiés séparément avant et après le 2026-12-09.

Aucune attente sur l'issue n'est déposée.
