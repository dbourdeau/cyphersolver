# Notes du lecteur B : K_34g, lecture aveugle des signes

Ce que j'ai lu : uniquement l'image `K_34g-34.jpg` et la liste `formes-sans-valeurs.tsv`. Je n'ai ouvert aucun autre fichier, ni le lecteur A, ni de clé, ni de clair. Je n'ai fait aucune tentative de déchiffrement.

Méthode : j'ai découpé l'image avec `sips --out` vers le dossier de travail `lecteurB-K34g/`. Chaque ligne est coupée en 5 bandes de 470 px (pas de 410 px), agrandies à 2,4×. Pour les groupes ambigus, j'ai fait des fenêtres de 300 px à 3×.
- Passe 1 : de L15 à L1. J'ai utilisé les bandes et 29 fenêtres de zoom.
- Passe 2 : de L1 à L15, sur les mêmes bandes à 2,4×.

## Signes par ligne (K_34g, `=` et `##` exclus)
L1 33 · L2 33 · L3 32 · L4 34 · L5 31 · L6 30 · L7 32 · L8 30 · L9 28 · L10 32 · L11 31 · L12 29 · L13 10 · L14 30 · L15 35. Total : 450.
- Passe 1 : 448 signes. Passe 2 : 450.
- K_34g contient 30 codes douteux (`?`).

## Désaccords entre les passes (5 positions)
- L8 : `{DM|DK} {-|UL}`. Un « ϑ » suivi d'une grande boucle séparée. Ce sont les mêmes traits, mais je les ai découpés différemment.
- L9, 1er signe : `{DM|DK}`. Les deux boucles du « ϑ » sont presque de même hauteur.
- L15, 7e signe : `{DM|DK}`. Même difficulté.
- L15, avant-dernier groupe : `{XB?|BS} {-|BB?}`. À 3×, le trait épais semblait croiser la barre « / » sous la ligne. À 2,4×, je n'ai pas vu de croisement.
- L4 : TK simple en passe 1, `TK?` en passe 2. La forme est la même, seule la certitude change. K_34g garde `TK?`.

## Formes confondables (fréquentes)
- **DM / DK / LH** : groupes faits de petites boucles et d'une boucle haute. J'ai codé DM quand la boucle haute part directement du petit « o » ; DK quand les deux boucles ont la même hauteur ; LH pour une grande boucle suivie d'un petit « e ». Le crochet sous la ligne qui suit LH est codé à part (BS ou TK).
- **LY / DS** : une boucle couchée vers le haut à gauche. Large ou peu inclinée, je l'ai codée LY. Un trait épais simple, je l'ai codé DS. Les boucles étroites ont un `?` (L4, L12 deux fois, L14).
- **RS / UL** : la boucle haute penchée est codée RS, la boucle droite étroite UL.
- **SB / GH / HO / NB** :
  - SB : petite marche, puis montée oblique, puis chute verticale.
  - GH : montée, chute, puis retour en « Ɛ » vers la gauche.
  - HO : pignon avec deux murs.
  - NB : créneau étroit au sommet incliné.
- **TV / UL** : j'ai codé TV les hampes hautes très encrées, pleines ou presque (L1, L2, L11). Ce sont peut-être des UL remplies.
- **CU / TK** : un petit « ᵾ » sous la ligne est codé CU, souvent avec `?`.
- **XB?** : un « Λ » ou un « < » sous la ligne, fait de deux traits qui se rencontrent ou se croisent (L2, L3 deux fois, L7, L8, L11, L15). Ce pourrait aussi être BS + BB.

## Formes hors liste et cas particuliers
- **L11 : grand rond avec un point (cercle pointé), codé `XX`.**
- L1 : un « Λ » pointu avec une encoche à droite, codé `WW?`. Il n'a pas le mur gauche d'un HO.
- L14 : une petite boucle « e » isolée suit un DM et précède un crochet. Je l'ai codée `LN?`. Ce n'est pas une boucle remplie ni pointée.
- L8 : un DM dont la petite boucle est remplie d'encre (pâté), codé `DM?`.
- L7 : un signe en forme de « f » (boucle haute dont la hampe descend sous la ligne), codé `UL? TK?`.
- L15 : un pâté sur un HU, noté `HU? ##`. Le pâté peut masquer un trait.

## Autres remarques
- **Virgules** : aucune virgule nettement distincte d'un signe. Les traits obliques courts sous la ligne ont tous été lus comme signes (BS, BB ou TK).
- **Fins de ligne** :
  - L7 se termine par `=`. Un trait épais « > » suit dans la marge : je l'ai ignoré, comme marge ou autre feuillet.
  - L9 se termine par un tiret isolé, noté `=`.
  - L13 se termine par un point, non transcrit.
- **Ordre des signes** : quand un signe sous la ligne est placé sous le corps d'une boucle couchée, je l'ai mis avant la boucle si son point d'attache est avant le pied de la boucle (L6 : CB avant LY). L'ordre de ces paires (RS/BS, LY/CB) reste incertain.
