Tâche : transcrire des paires « jeton chiffré ↔ valeur d'époque » pour reconstruire une clé de 1598. Réponds en français.

Documents : Nationaal Archief 3.01.14 inv. 2016, lettres de François d'Aerssen (Paris, 1598) à Oldenbarnevelt.
Images privées (ne rien publier ni envoyer) : <local path removed>
🔴 INTERDIT d'ouvrir les vues 0012 à 0020 (réservées à une mesure), le dossier thumbs/, thumbs2/, crops/, et tout fichier sous <local path removed> cyber/. Pas de réseau, pas de navigateur.
Recadrages en pleine résolution : `sips -c <h> <w> --cropOffset <y> <x> <src> --out <dst>` dans ton dossier de travail du scratchpad (indiqué plus bas).

Chiffre : nombres 1-109 séparés par des points, avec barres, croix et tics, et des signes en forme de lettres latines ou grecques, insérés dans du français en clair. Le déchiffrement d'époque est écrit au-dessus des passages : en glose groupée (mots au-dessus d'un passage), syllabe par syllabe, ou dans une liste séparée (lettre-repère suivie de la phrase en clair).

Notation des jetons (ASCII) : nombre tel qu'écrit `28` ; barre au-dessus `28^` ; barre dessous ou à travers la hampe `28_` ; croix au-dessus `21+` ; tic/accent au-dessus `107'`. Lettres latines telles quelles (`d p x y z e f g h k q b c T K`…), avec `^` si barrées. Signes : `eps` (ε), `eps^`, `eta`, `eta^`, `pi`, `psi`, `alpha`, `alpha^`, `beta`, `theta`, `lambda`, `inf` (∞), `lscript` (ℓ), `lscript^` (ℓ barré en forme de £), `delta` (∂ isolé non numérique). Dans cette main le chiffre 8 ressemble à ∂ (écris `8` dans un nombre), 60 a parfois un 0 fermé comme un 8 (écris ce que tu vois et note le doute). Incertain : suffixe `?`.

Pour chaque passage chiffré, une ligne dans PASSAGES.tsv :
`date<TAB>vue<TAB>repère (ou -)<TAB>jetons (séparés par des espaces)<TAB>déchiffrement d'époque complet, orthographe de la page<TAB>segmentation<TAB>notes`
- Segmentation : découpe le déchiffrement en morceaux consécutifs, un par jeton, sous la forme `jeton=morceau|jeton=morceau|…` (ex. `28^=de|6=l|67=entreprise`), en t'aidant de la position des mots au-dessus des nombres et de la régularité (une même forme donne en général une même syllabe). Si un morceau ne peut pas être attribué, mets `jeton=?`. Si le déchiffrement couvre aussi du clair hors des jetons, ne l'attribue pas.
- Ne corrige pas le déchiffrement d'époque. Si tu penses qu'il se trompe, dis-le en note.
Sortie : PASSAGES.tsv (avec une ligne d'en-tête commençant par #) dans ton dossier de travail, puis rapport court via SubagentHandback (passages, jetons, jetons segmentés, doutes).


(Note for the public copy: local file paths removed; sha256 of the original brief: 258371d6f059e10acf23a7f7dcd03f8a080eee20d0b4bca6d4d76420e90eadb2)
