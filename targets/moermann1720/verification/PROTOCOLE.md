# Protocole : passages chiffrés de BayHStA, Gesandtschaft Wien 137 (Vienne et Munich, décembre 1719 - août 1720), clé publiée de la PR #3366
Écrit le 25/12/2026, avant toute ouverture des deux copies par le coordinateur et avant tout décodage par programme.

## Ce qui est déjà connu
- Le coordinateur a vu les images, la clé publiée et le travail du même jour sur Gesandtschaft Wien 145 (PR #3779) avant d'écrire ce texte. En regardant les pages il a reconnu quelques groupes (1121 = von, 468 = der). Les deux copistes n'ont vu ni la clé, ni ce texte, ni l'autre copie.
- Images de 900 pixels (double page) seulement. Aucune image plus grande n'est demandée ici.
- Aucun clair posé sur les nombres : la mesure demande si la clé donne plus d'allemand que la même clé aux valeurs mélangées.

## Le noeud couché vaut 8 (décidé avant la mesure)
Dans les minutes, un signe fait de deux boucles liées et couchées apparaît dans les nombres (consigne : `w`). Pour Wien 145 il avait été compté 0 ou 00. Ici, deux lettres de Munich reprennent des nombres des minutes, d'une autre main qui écrit des 8 debout : la vue 042 reprend la vue 046 (46w devient 468, 5w7 devient 587), la vue 034 reprend la vue 032. Donc w = 8, partout, sans choix par groupe. Appui de forme, sans la clé ; mais le coordinateur avait aussi remarqué que w = 8 rend 166 27 1w 22 15 51 110 70 lisible (vue 023), il le dit. L'ancienne lecture (w = 0 ou 00) est calculée aussi, sans critère.

## Données
- Copies copies/c1.txt et copies/c2.txt (consigne consignes/copie.md), non corrigées pour la mesure. Empreintes dans GEL.txt.
- Sélection des lignes : le coordinateur ouvre les copies après le hachage et écrit selection.tsv (ligne de la copie 1, ligne de la copie 2, passage), d'après l'image et la forme seule, chaque ligne d'écriture une fois. Toutes les lignes portant des nombres y sont, sauf les vues 034 et 042 (reprises des minutes 032 et 046 : elles compteraient deux fois) et la note rayée d'une croix de la vue 025. selection.tsv est hachée avant la mesure.
- Lecture d'une ligne : nombres hors `[barre:...]` ; `[ajout:...]` compté à sa place ; `?` enlevé ; `(a/b)` donne les deux lectures ; `_` = illisible ; `w` = 8. `{...}` coupe la suite.
- Les deux copies d'une ligne sont alignées. Groupe retenu : au moins une lecture commune. Si plusieurs, celle qui est dans la liste des nombres de la clé (la liste, pas les valeurs : la même pour les témoins), sinon la plus courte. Un groupe non retenu coupe la suite.

## Mesure (une seule fois, clé publiée non modifiée : targets/mirandola1723/key.tsv, valeurs A, B et C ; aucun complément de Wien 145)
- Programme outils/mesure137.py : celui de Wien 145, où seule la valeur du noeud change.
- Jonctions : couples de groupes retenus qui se suivent, tous deux dans la clé. Score : moyenne du logarithme de la probabilité des lettres qui passent d'un groupe à l'autre (modèle à trois lettres appris sur Simplicissimus, Project Gutenberg 55171).
- Témoins : 5 graines de 1 000 clés aux valeurs redistribuées au hasard ; 5 x 1 000 clés aux valeurs échangées entre valeurs de même longueur.
- Réussite si toutes les conditions sont remplies : au moins 40 jonctions ; score au-dessus du meilleur des 5 000 premiers témoins ; score au-dessus d'au moins 99 % des seconds témoins, pour chaque graine.
- Dits sans critère : part des nombres retenus qui sont dans la clé, chaque copie seule, ancienne lecture du noeud, accord des vues 034 et 042 avec 032 et 046.
- Moins de 40 jonctions ou score insuffisant : échec, dit en tête. Pas de seconde mesure.

## Ensuite
Un groupe sur lequel les copies diffèrent est tranché sur l'image et marqué. Toute valeur ajoutée (contexte, ordre alphabétique) va dans un fichier à part, grade D, sans score. Les compléments repris de Wien 145 sont marqués comme tels.

## Limites connues d'avance
Copistes : agents Claude, sur les mêmes petites images ; deux copies d'accord peuvent être fausses ensemble. Empreintes locales seulement. Aucune personne n'a vérifié les copies.
