# Transcription AVEUGLE des nombres (fil Déchiffrement, Rigsarkivet TKUA, La Haye 1704-1705, unités 262119 et 262118)

Images PRIVÉES (Rigsarkivet) : ne les copie nulle part hors du scratchpad indiqué, ne les publie jamais. Aucun réseau, aucun navigateur.

Tu transcris UNIQUEMENT les groupes chiffrés (nombres) de lettres diplomatiques françaises. Entre les lignes, une autre main a
écrit le clair (gloses) : **ne le lis pas, ne le transcris pas, ne l'utilise pas** pour deviner un chiffre. Lis chaque nombre pour
sa forme seule. Tu ne dois faire aucune hypothèse de déchiffrement.

Outil de recadrage (pleine résolution ; fractions 0-1 de l'image, qui est une double page) :
  python3 -I TOOLS/crop.py SRC OUT x0 y0 x1 y1 [largeur_max]
Écris tes recadrages dans OUTDIR/crops/. Zoome assez (bandes de 6-10 lignes, largeur ≤ 1600 px).

Formes des chiffres de cette main : « 2 » ressemble à un z, « 4 » à un k barré, « 1 » souvent long ; un signe « λ » (lambda)
apparaît comme groupe : note-le « L ». Les groupes sont séparés par des virgules ou des points (ne les note pas). Certains groupes
sont soulignés ensemble : note un souligné continu en entourant les groupes de [ ] (ex. [1104 24 996]).

Format de sortie, un fichier OUTDIR/vNNN.txt par vue :
- une ligne d'en-tête « # vNNN page g|d : <début et fin du clair de la page si tu le vois, date, signature> » (le CLAIR
  ordinaire de la lettre, pas les gloses, peut servir à repérer les lignes) ;
- puis une ligne par ligne d'écriture contenant au moins un groupe chiffré : `vNNNg.L03<TAB>tokens`
  où L03 = numéro de la ligne chiffrée sur cette page (1 = la plus haute ligne contenant un chiffre), tokens séparés par
  des espaces ; un mot de clair ordinaire écrit DANS la ligne (pas au-dessus) est noté `#` (un seul # par suite de mots) ;
  chiffre illisible : `?` (ex. 1?3) ; lecture douteuse : suffixe `~` (ex. 973~) ; groupe barré : `x:973`.
- en fin de fichier : `# doutes :` une ligne par doute.
Ne saute aucune ligne. Rends compte en ≤ 120 mots (nombre de lignes et de groupes par vue, doutes principaux).

## Spécifique haye-1705
- Images : unité 262119 → /Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/balayage-visuel/tamis-tests/rigsdk-262119/vNNN.jpg,
  fichier de sortie vNNN.txt, identifiants vNNNg.L01 ; unité 262118 → …/rigsdk-262118/vNNN.jpg, fichier hNNN.txt, identifiants hNNNg.L01.
- g = page de gauche de la double page, d = page de droite. Cette main : virgules entre groupes ; « λ » noté L ; « 7 » barré possible.
- Dans l'en-tête, note si tu vois une date, un lieu ou une SIGNATURE dans le clair ordinaire (utile pour identifier l'envoyé).
- Tu travailles en lecture seule sur les images ; aucune copie hors de OUTDIR/crops (scratchpad).
