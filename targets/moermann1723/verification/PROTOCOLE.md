# Protocole : passages chiffrés de BayHStA, Gesandtschaft Wien 145 (Prague, octobre-novembre 1723), clé publiée de la PR #3366
Écrit le 25/12/2026, avant toute ouverture des deux copies par le coordinateur et avant tout décodage par programme.

## Ce qui est déjà connu
- Un essai partiel antérieur avec cette clé avait donné « de l'allemand » ; c'est la raison du travail. Le coordinateur a vu les images et la clé avant d'écrire ce texte. Les deux copistes n'ont vu ni la clé, ni l'essai, ni l'autre copie.
- Images de 900 pixels (double page) seulement. Dans #3366, un premier essai sur des images de cette taille avait échoué. Aucune image plus grande n'est demandée ici.
- Aucun clair en face ni au-dessus des nombres : la mesure ne peut pas comparer à un clair d'époque. Elle demande si la clé donne plus d'allemand que la même clé aux valeurs mélangées.

## Données
- Copies copies/c1.txt et copies/c2.txt (consigne consignes/copie.md), empreintes dans GEL.txt. Elles ne sont pas corrigées pour la mesure.
- Sélection des lignes : les bandes d'une même page se recouvrent. Le coordinateur ouvre les copies après le hachage et écrit selection.tsv (ligne de la copie 1, ligne de la copie 2, passage), une seule fois chaque ligne d'écriture, d'après l'image et la forme seule. Toutes les lignes portant des nombres y sont. selection.tsv est hachée avant la mesure.
- Lecture d'une ligne : nombres hors `[barre:...]` ; `[ajout:...]` est compté à sa place ; `?` enlevé ; `(a/b)` donne les deux lectures ; `_` = illisible ; `w` vaut 0 ou 00. `{...}` coupe la suite.
- Les deux copies d'une ligne sont alignées (difflib). Groupe retenu : au moins une lecture commune. Si plusieurs lectures communes, on prend celle qui est dans la liste des nombres de la clé (la liste, pas les valeurs : elle est la même pour les témoins), sinon la plus courte. Un groupe non retenu coupe la suite.

## Mesure (une seule fois, clé publiée non modifiée : targets/mirandola1723/key.tsv, valeurs A, B et C)
- Jonctions : couples de groupes retenus qui se suivent, tous deux dans la clé. Les lignes d'un même passage se suivent, sauf si un mot en clair les sépare.
- Score : moyenne, sur les jonctions, du logarithme de la probabilité des lettres qui passent d'un groupe à l'autre (modèle à trois lettres, lissé), appris sur un texte allemand imprimé indépendant de la clé (Simplicissimus, Project Gutenberg 55171).
- Témoins : 5 graines de 1 000 clés, mêmes nombres, valeurs publiées redistribuées au hasard. Second témoin plus dur : valeurs échangées seulement entre valeurs de même longueur, 5 x 1 000.
- Réussite si toutes les conditions sont remplies : au moins 40 jonctions ; score au-dessus du meilleur des 5 000 premiers témoins ; score au-dessus d'au moins 99 % des seconds témoins, pour chaque graine.
- Dits sans critère : part des nombres retenus qui sont dans la clé, accord des deux copies, score de chaque copie seule.
- Échec : dit en tête. Pas de seconde mesure.

## Ensuite
- La lecture se fait après la mesure. Un groupe sur lequel les copies diffèrent est tranché sur l'image et marqué. Toute valeur ajoutée à la clé (ordre alphabétique de la table et contexte) va dans un fichier à part, grade D, jamais mêlée à la clé mesurée, et n'a pas de score.

## Limites connues d'avance
Copistes : agents Claude, sur les mêmes petites images ; deux copies d'accord peuvent être fausses ensemble. Empreintes locales seulement. Aucune personne n'a vérifié les copies.
