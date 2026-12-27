# Protocole : table E (servin1923) sur 27 pages DCXXI des boîtes 11 à 16
Écrit le 2026-12-25 20:20:51 CET, avant toute copie complète et toute application de la table par script.

## Déjà vu par l'agent principal
Images entières de 13.1302.2, 15.1450.1, 11.1071.2, 11.1097.1, 11.1109.2, 12.1208.1, 13.1237.1, 16.1561.1, et la table. Quelques groupes essayés de tête (15.1450.1 : 91-31-44, Barrios, 48 = rr). Le test mesure la table ; il n'est pas aveugle au sens strict.
Constat fait avant le protocole : 11.1071.2, 11.1097.1, 11.1109.2 et 12.1208.1, données « sans clair », ont une note d'époque en clair au pied de la page.

## Clé
key_frozen.tsv = targets/servin1923/key.tsv de origin/main (88df5c025b6), telle quelle. Aucune valeur ajoutée avant la fin des mesures. Compte secondaire annoncé : la même table avec 48 = rr, 52 = ñ, 72 = y, ajoutées par Daniel Bourdeau dans sa PR #3826 (ouverte).

## Copies
Deux copies des groupes (A, B) par des agents de modèles différents, sans la clé, sans le dépôt et sans nos notes. Deux copies des clairs d'époque (P, Q) par deux autres agents, sans la clé, qui ne copient pas les groupes. Les désaccords A/B sont revus sur l'image par un troisième agent sans clé ; un groupe resté douteux est noté avec ? et son mot est un trou.

## Étalonnage (11 lettres C)
11.1054.2 11.1068.2 11.1091.2 11.1110.1 12.1199.1 12.1200.1 12.1201.1 12.1214.2 13.1302.2 15.1450.1 16.1546.2
- Mesure : mots de 5 lettres ou plus du clair d'époque (copies P et Q d'accord ; sans accents ; mots douteux exclus ; mots déjà écrits en clair dans le corps de la même lettre exclus) qui se trouvent, lettre pour lettre, dans la suite décodée de la même lettre.
- Témoins : 200 tables aux valeurs mélangées (graine 2512), et 200 où seules des valeurs de même longueur sont échangées (graine 2513).
- Réussite : part globale >= 0,60 et >= meilleur des 400 témoins + 0,30. Une seule mesure. En cas d'échec, aucune lettre n'est dite lue.
- Même mesure, donnée à part et sans seuil, pour les lettres A et B qui ont une note d'époque.

## Lecture (lettres A puis B), seulement si l'étalonnage passe
- Témoin par lettre : score moyen de trigrammes espagnols de la suite décodée contre 200 tables mélangées à longueur égale (graine 2514) ; la lettre doit les battre toutes. Moins de 30 groupes : « non mesurable ».
- Compte en mots chiffrés : propre = le mot sort de la table gelée sans rien suppléer. Trou = groupe douteux, valeur absente, faute du scripteur qui empêche de lire le mot, ou lettre suppléée. Les taux sont tronqués, jamais arrondis vers le haut.
- « Lu » : 0,95 et plus, deux copies, témoin battu. Sinon « lu en partie ». Témoin manqué : « décodé, non lu ».
- Seule la page 1 de chaque cote a été vue. Une lettre qui continue est dite « page 1 seule ».
- Personnes réelles : rien au-delà du texte.
