# PREREG 2 — second lecteur, clairs permutés, ordre du code (22/12/2026, écrit AVANT tout calcul de A, B, C)
Déjà vu : tout le dossier précédent (table, clairs, résultats v404 14/16). Donc rien ici n'est « à l'aveugle » pour moi ; seul le second lecteur l'est.
## A. Second lecteur des chiffres
- Sous-agent neuf (modèle opus), 12 planches de bandes redressées (P01-P12), clair masqué ou hors cadre ; ni table, ni clairs, ni première transcription, ni cote. Limites : quelques bas de lettres peuvent dépasser au bord des bandes ; P02 et P03 montrent un trou blanc à la place des mots clairs.
- Sa transcription est gelée (SHA-256) avant toute comparaison.
- Comparaison : alignement (difflib) groupe à groupe par pièce ; accord = groupes identiques / groupes de la transcription 1. Chaque écart est regardé sur l'image ; il est tranché ou laissé ouvert. transcriptions.json et table.json gelées ne changent pas ; une correction éventuelle va dans un fichier à part.
- v404 : le score est redit avec les chiffres du lecteur 2 et la même table.
## B. Clairs permutés sur v404
- Statistique : place()/couverts de mesure.py, inchangée. Observé connu : 14/16.
- B1 (principal) : l'ordre des MOTS du clair est permuté, 5000 tirages, graine 40401 ; table et chiffres fixes. p = (1 + nb >= observé)/(5001).
- B2 : valeurs de la table permutées entre groupes, 5000 tirages, graine 40402.
- Seuil indicatif 0,01. L'effectif est de 16 groupes couverts sur 37 : donné tel quel, jamais transformé en taux de lecture. Ce contrôle ne remplace pas une mesure à gel distant.
## C. Ordre du code (148 entrées gelées)
- T1 : tau de Kendall numéro / ordre alphabétique des valeurs (normalisées a-z).
- T2 : part des voisins numériques ayant la même initiale.
- T3 : concordance alphabétique des paires dans une même centaine.
- T4 : part des paires d'une même centaine ayant la même initiale.
- T5 : |tau| maximal entre (numéro mod m) et ordre alphabétique, m = 10, 20, 25, 40, 50, 100.
- 5000 permutations des valeurs, graine 40403 ; bilatéral pour T1 et T3 ; seuil 0,01 (0,05/5).
- Témoin positif : valeurs rangées par ordre alphabétique dans des blocs de 50 numéros, blocs mélangés (graine 40404) ; le jeu de tests doit le détecter, sinon « non concluant ».
- v172 : seulement le compte et la liste des groupes couverts, aucun sens proposé.
