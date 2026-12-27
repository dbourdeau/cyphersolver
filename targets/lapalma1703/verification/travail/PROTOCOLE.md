# Protocole lapalma1703 (25/12/2026, avant toute transcription et tout calcul)

Pièces (NA 1.05.01.02) : A = 484 v.226-227 (16/01/1703) ; B = 484 v.230-231 (23/04/1703) ; C = 484 v.228-229 (08/03/1703).
Constat fait avant ce protocole : A, B et C portent un déchiffrement d'époque entre les lignes (le rapport v46 disait le contraire). 484 v.232 (10/10/1703) est en clair, sans chiffre.
Donc aucune lecture n'est nouvelle ; l'objet est la clé, reconstruite, et son contrôle.

Déjà vu : l'agent principal a regardé les pages entières A, B, C (chiffre et interligne) et les clairs 1284 v.5-7 pour les découper, et a deviné à l'oeil une dizaine de valeurs. Le contrôle sur B n'est donc pas aveugle pour lui ; il l'est pour les copistes, et la clé est tirée par programme de A seul.

1. Copie du chiffre : bandes ne montrant que les lignes chiffrées (interligne masqué). Deux copistes (sous-agents) sans clé, sans clair, sans se voir. Désaccords tranchés par un troisième copiste, sans clé ni clair, qui ne voit que les bandes et les deux propositions. Images de 1100 px par double page : les deux copies partagent la même petite image et ne valent pas deux témoins indépendants de l'original.
2. Clair : une copie par l'agent principal, une seconde par un autre sous-agent qui ne voit pas le chiffre. Référence de A : interligne d'époque (suit le chiffre mot à mot). Référence de B : copie de la Chambre de Zélande, 1284 v.6-7, indépendante de l'interligne.
3. Clé : par programme, alignement de A avec son clair, valeur majoritaire par signe ; un signe vu moins de 2 fois dans A est noté « rare ». Signe absent de A : pas de valeur, compte comme erreur. Gel SHA-256 de la clé, des copies et du programme.
4. Mesure unique : B (lignes B1.01-B2.10) décodé avec la clé gelée, comparé à 1284 v.6-7. Normalisation fixée : minuscules, lettres seules, ij/y -> i, j -> i, v -> u, ck -> k, nombres en clair et ponctuation ôtés, formule « gvs plt %3dez » et « UEDGA » ôtées des deux côtés. Accord = 1 - Levenshtein / longueur max.
   Témoins : 2 000 clés à valeurs permutées entre signes. Critère : accord >= 0,85 ET >= meilleur témoin + 0,30.
5. Après la mesure : décodage de C avec la clé gelée, comparé à l'interligne d'époque de C (même calcul, 2 000 témoins ; valeur rapportée, sans critère).
6. Après 4 et 5, une clé finale peut réunir A, B et C ; elle est dite « non mesurée » pour les valeurs ajoutées.
Ecart connu à la convention du dépôt : gel haché en local seulement, rien poussé avant la mesure.
