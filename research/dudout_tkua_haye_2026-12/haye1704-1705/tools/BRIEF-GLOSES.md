# Transcription des GLOSES alignées (fil Déchiffrement, Rigsarkivet TKUA, La Haye 1704-1705, unités 262119 et 262118)

Images PRIVÉES (Rigsarkivet) : ne les copie nulle part hors du scratchpad indiqué, ne les publie jamais. Aucun réseau, aucun navigateur.

Lettres diplomatiques françaises (La Haye, 1705) dont des passages sont en chiffre numérique (nombres de 1 à 4 chiffres).
Une main d'époque a écrit le clair (glose) AU-DESSUS des nombres. Ta tâche : transcrire chaque glose et dire sous quels nombres
elle est écrite (alignement). C'est le matériau de construction de la clé : précision d'abord, ne devine pas.

Outil de recadrage (pleine résolution ; fractions 0-1 de l'image, double page) :
  python3 -I TOOLS/crop.py SRC OUT x0 y0 x1 y1 [largeur_max]
Écris tes recadrages dans OUTDIR/crops/. Zoome (bandes de 4-8 lignes, largeur ≤ 1600 px).

Formes : « 2 » ressemble à un z, « 4 » à un k barré ; « λ » (lambda) est un groupe, note-le « L ». Des groupes consécutifs
soulignés ensemble forment en général un seul mot (le code a des syllabes) : utilise le soulignement et la position de la glose.

Format, un fichier OUTDIR/vNNN.txt par vue :
- en-tête `# vNNN page g|d : date, signature, premiers mots du clair de la lettre`
- une ligne par ligne d'écriture chiffrée : `vNNNg.L03<TAB>segments` (L03 = 3ᵉ ligne contenant du chiffre sur cette page,
  en comptant depuis le haut), segments séparés par ` | ` :
  * `770=la` : un nombre sous une glose qui lui correspond seul ;
  * `1104 24 996=restitution` : plusieurs nombres sous un seul mot ou une seule expression de glose (ordre de l'écriture) ;
  * `14=?` : nombre sans glose visible (ou glose illisible) ; `973=Ser?` glose douteuse ;
  * `«de ce que»` : clair ordinaire écrit dans la ligne (pas au-dessus) ;
  * une glose qui continue sur la ligne suivante : le noter tel quel sur chaque ligne avec `…`.
- Recopie la glose exactement (orthographe d'époque, abréviations : « V. Ma.té » → `V.Mté`).
- en fin de fichier `# doutes :`.
Rends compte en ≤ 120 mots (lignes, segments, proportion de nombres glosés, doutes).

## Spécifique haye-1705
- Images : unité 262119 → /Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/balayage-visuel/tamis-tests/rigsdk-262119/vNNN.jpg,
  fichier vNNN.txt, identifiants vNNNg.L01 ; unité 262118 → …/rigsdk-262118/vNNN.jpg, fichier hNNN.txt, identifiants hNNNg.L01.
- g = page de gauche, d = page de droite. Recopie les nombres eux-mêmes tels que tu les lis (ils servent à l'alignement).
- Ne note PAS de valeur déduite d'une autre ligne : seulement ce qui est écrit au-dessus du nombre ; sans glose → `=?`.
- En-tête : date, lieu, signature si visibles (identification de l'envoyé).
