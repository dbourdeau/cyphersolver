# PREREG-313b — le chiffre de Buys (Stockholm 1800, NA 2.01.08 inv. 313) est-il la table de Van Haeften (Vienne 1798, inv. 241) ? — 08/12/2026

Écrit avant d'ouvrir une seule des 12 vues en pleine définition (`na-20108-313-hd/`). Ce que je sais : le rapport du test PREREG-313 (autre code que Berlin ; marques anneau, trait vertical, barre lues à 1000 px, 21 % de groupes douteux) et la table Van Haeften v1 (cinq tables distinguées par la marque : rien, barre `-`, deux traits `"`, anneau `°`, croix `+`).

## Unités
- A : la dépêche dont le chiffre est sur v0029 gauche (suite éventuelle sur v0028), avec sa copie en clair d'époque en regard.
- B : la dépêche chiffrée des vues v0476-v0478, avec sa copie en clair (emplacement à constater par les agents).
- C (sans mesure) : v0186, v0221, v0450 — simple description (fragment de clé ou non).

## Cloisonnement
- Agent du chiffre : demi-pages chiffrées seulement ; ne voit ni table ni clair ; reçoit la description des quatre marques de Van Haeften et note toute marque qui n'y entre pas par un signe à lui, déclaré.
- Agent du clair : copies en clair seulement.
- Gel horodaté des deux avant la mesure. Je n'ouvre pas les clairs avant la mesure.

## Mesure (une exécution par unité)
`validation/mesure_vh.py` (copie inchangée de celui de l'inv. 241, sha gelé ci-dessous) avec `validation/TABLE-VH-v1.tsv` (copie inchangée de la table v1 gelée à 11:34:17 GMT, 367 valeurs « sûr »). Score = LCS(lettres décodées, clair)/|D| ; témoins = 1 000 tables permutées, q99 ; couverture = groupes à valeur sûre / groupes.

## Barres (fixées)
- MÊME TABLE : sur les deux unités, couverture ≥ 0,15 ET score ≥ 0,85 ET score − q99 ≥ 0,08.
- AUTRE TABLE : sur les deux unités, couverture < 0,05, OU (couverture ≥ 0,15 et score − q99 < 0,03).
- Sinon INDÉTERMINÉ (y compris unités en désaccord, ou une seule unité mesurable).
Repères : sur le N° 34 de Van Haeften, hors échantillon, la v1 donnait couverture 0,358, score 0,948, q99 0,626. Un code différent à nombres de 1 à 999 avec marques donnerait par hasard une couverture non nulle (les jetons existent) mais un score au niveau des témoins : c'est donc le score, non la couverture, qui tranche.

## Ce qui ne sera pas fait
Pas de reconstitution de table ici ; pas de seconde mesure ; pas de correction des transcriptions après coup ; aucune lecture nouvelle visée (les unités ont leur clair d'époque).
