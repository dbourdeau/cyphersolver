# PREREG-VH-1798 — table du chiffre de Van Haeften (Vienne, 1798), NA 2.01.08 inv. 241 — 08/12/2026

Écrit avant d'ouvrir une seule des 16 vues en pleine définition. Je n'ai vu aucune vue de ce volume ; je connais seulement le crible de TAMIS (emplacements, numéros, dates, nombres de lignes).

## Pièces
Dépêches de R. van Haeften, ministre batave à Vienne, N° 29 (28 avril 1798), 30 (12 mai), 31, 32 (13 juin), 33 (8 août), 34 (22 août) : pour chacune, des pages de groupes chiffrés et une copie en clair d'époque en regard (néerlandais). Antériorité : les clairs d'époque existent, donc aucune lecture nouvelle n'est visée sur ces six dépêches ; le test porte sur une TABLE. Le catalogue de Daniel cite un article de Van der Meer sur le code de Van Haeften de 1775-76 (non consulté) : la table peut être connue.

## Partage (fixé)
- Apprentissage : N° 29, 30, 31, 32, 33. Tenu à l'écart : N° 34 (environ 29 lignes de chiffre).

## Cloisonnement
1. Chiffres transcrits à l'aveugle (demi-pages chiffrées seulement, sans table ni clair) : un agent pour N° 29-33, un autre pour N° 34. Gel horodaté.
2. Clairs : un agent pour N° 29-33 ; un autre pour N° 34, dans `clairs/ECART/`, hashés sans que je les ouvre, horodatés avant la construction de la table.
3. Agent de table : chiffre et clair des N° 29-33 seulement (texte) → `TABLE-VH.tsv` (code, valeur, statut sûr/probable/nul). Gel horodaté avec le script.
4. Mesure : `mesure_vh.py` (celui de Bonnac, adapté AVANT ce gel : jetons avec marque éventuelle gardés entiers, « y » ramené à « i » en plus de j→i et v→u). Une exécution.

## Mesure et barres (fixées)
- D = lettres décodées du chiffre du N° 34 par les valeurs « sûr » ; C = lettres de son clair d'époque (toute la copie, même si le chiffre n'en couvre qu'une partie).
- score = LCS(D, C) / |D| ; couverture = groupes à valeur sûre / groupes ; témoins = 1 000 tables aux valeurs permutées, 99ᵉ centile.
- TABLE VALIDÉE : couverture ≥ 0,50 ET score ≥ 0,85 ET score − q99 ≥ 0,08. ÉCHEC : score − q99 < 0,03. Sinon INDÉTERMINÉ.
  (Couverture et score un peu plus bas que pour Bonnac, fixés ici parce que l'apprentissage est plus court : environ 120 lignes contre 220, et que l'orthographe néerlandaise de 1798 varie davantage.)
- Mesure annexe, sans verdict : couverture de la table de Berlin 1796-1800 sur ces pages (même service diplomatique), rapportée telle quelle.

## Cas prévus
- Si le chiffre n'est pas un code à groupes (autre système) ou si les clairs en regard ne sont pas ceux des chiffres : pas de mesure, dit tel quel.
- Si l'agent de table ne parvient pas à aligner : « table non reconstituée ».
- Si une page indiquée par le crible est fausse (doublon de volet, autre numéro) : l'agent le dit ; je corrige l'emplacement sans ouvrir le clair tenu à l'écart.
- Les doublons de volets (même feuille photographiée rabattue) ne comptent qu'une fois.
