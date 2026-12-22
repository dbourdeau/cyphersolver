# Notes du lecteur A : K_34g (lecture aveugle des formes)

Image lue : `K_34g-34.jpg` (image privée, non copiée ici). Fichier de codes : `formes-sans-valeurs.tsv`. Je n'ai lu aucun autre fichier. Je n'ai tenté aucun déchiffrement.

## Méthode
- J'ai repéré les lignes de base par un profil de densité de l'image.
- J'ai découpé 5 fenêtres par ligne (420 × 185 px, recouvrement de 20 px), agrandies environ 3,3 fois. Chaque fenêtre contient environ 6 à 9 signes.
- J'ai fait des zooms ponctuels à 5–6 fois sur les cas difficiles. Ils sont dans le dossier de travail `lecteurA-K34g/`, hors du dossier du projet.
- Passe 1 et passe 2 ont été faites sur les mêmes fenêtres, au même grossissement, en relisant les 75 fenêtres.
- **Honnêteté : la passe 2 a été influencée par la passe 1.** Elles ont eu lieu dans la même séance, à la suite, et je me souvenais de la passe 1. La passe 2 est donc une relecture attentive plutôt qu'une lecture indépendante. Les accords entre les deux passes surestiment la fiabilité.

## Volumes
- 15 lignes et 447 signes. Par ligne : L1 33, L2 33, L3 32, L4 34, L5 29, L6 30, L7 33, L8 29, L9 28, L10 32, L11 33, L12 28, L13 10 (ligne courte, fin de paragraphe, suivie d'un point), L14 29, L15 34.
- 3 désaccords entre les passes : L6 n° 13 et 14, L14 n° 18. Tous sont du type `{DS|LN?}`.
- 13 signes douteux marqués `?`, hors désaccords.
- 1 `XX` : L11 n° 9, un **grand rond avec un point au centre** (cercle pointé), absent de la liste.
- Aucune virgule `|` n'est nettement distincte d'un signe. Les petits traits « / » sous la ligne sont transcrits BS.
- `=` en fin de L7 : signe « = » net. `=` en fin de L9 : tiret détaché. `=` en fin de L1 : trait de fin doublé d'un trait fin, **douteux**, à vérifier.

## Formes hors liste ou ambiguës (à arbitrer)
1. **Trois variantes de la famille « montée oblique puis chute verticale » :**
   - A : petit jambage vertical à gauche, puis montée « / », puis chute verticale haute. Codée **SB**. C'est la variante la plus fréquente.
   - B : jambage gauche haut, puis toit descendant « \ », puis courte chute. Codée **NB** (créneau à toit oblique).
   - A avec retour oblique « < » en bas de la chute (forme « ɛ ») : codée **GH?**, faute de mieux. Cas : L4, L9, L12, L14, L15. Cette forme est peut-être en réalité une variante de SB.
   - L1 n° 20 : SB avec un cran au milieu de la chute, codé SB?.
   - L14 n° 15 : forme « 4 », où la chute traverse la ligne et descend en dessous, codée SB?.
2. **Boucles inclinées remplies d'encre** (fuseau plein, penché « \ ») : codées **LN?** comme demandé. Cas : L15 n° 27 dès la passe 1, et L6 n° 13–14 et L14 n° 18 en passe 2, d'où les désaccords avec DS. D'autres traits « \ » épais (L1, L2, L4, L9, L12) restent en DS parce que leur épaisseur est régulière. **Le seuil entre DS épais et boucle remplie est subjectif.**
3. **DK, LH et DM** (paires de boucles) sont difficiles à séparer :
   - DK : sommets de même hauteur.
   - LH : la première boucle est nettement plus grande.
   - DM : petite boucle basse, puis grande boucle.
   - Cas limites : L2 n° 8 (DK?) et L8 n° 27, un DM? dont la petite boucle est remplie.
4. **RS** apparaît sous deux aspects : trait droit épais, ou boucle fine. Les deux sont codés RS. Les paires « RS droit + RS boucle » se suivent souvent (L3, L5, L12). Il s'agit peut-être de deux signes distincts.
5. **Traits sous la ligne** :
   - XB : « / » et « \ » qui se touchent ou se croisent au même point de la ligne.
   - BS BB ou BB BS : traits séparés, même de peu (≈ 10–15 px). Ce seuil est délicat, en particulier L7 n° 16–17.
   - Plusieurs BS prolongent en ligne droite un RS ou un DM. Je les ai comptés comme des signes séparés.
6. **Autres cas particuliers** :
   - L7 n° 26–27 : boucle UL dont la hampe descend sous la ligne, codée « UL TK? ».
   - L11 n° 23 : trait « \ » sous la ligne, très encré, avec une surcharge, codé BB?.
   - L1 n° 7 : très petit « \ » sous la ligne, codé BB?.
   - L12 n° 1 : grand DS courbe, avec un petit tiret parasite à l'intérieur.
   - L15 : éclaboussure d'encre sur le HU n° 20, sans effet sur la lecture.

## Éléments ignorés
- Transparences du verso, bord de page et marques de la marge droite ou d'un autre feuillet, au-delà de x ≈ 2040 px : boucles et crochets à hauteur de L4, L7, L11 et L14.
- Point final de L13, petits points isolés.
