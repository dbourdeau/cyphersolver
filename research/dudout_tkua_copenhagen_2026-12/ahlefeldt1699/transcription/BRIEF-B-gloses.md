# Brief B — transcription des GLOSES alignées (berlin-1699)
Réponds en français. Images PRIVÉES (archives danoises) : ne les copie nulle part, ne les publie pas ; pas de navigateur, pas de réseau.

Bandes recadrées : /Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/berlin-1699/crops/vNNNx_bK.jpg (NNN = vue sur 3 chiffres, x = g page gauche / d page droite, K = bande 1 à 4 de haut en bas ; chevauchement ~120 px : une ligne répétée au bord n'est transcrite qu'une fois). Pour vérifier une forme douteuse tu peux recadrer l'original /Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/balayage-visuel/tamis-tests/rigsdk-260783/vNNN.jpg (4761×3436, page gauche x≈250-2550, droite x≈2400-4700) avec `sips -c H W --cropOffset Y X src --out /Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/berlin-1699/crops/tmp_<nom>.jpg` (jamais ailleurs).

Rapports en allemand (1699) d'un envoyé danois à Berlin. Le chiffre : nombres de 1 à 3 chiffres séparés par des virgules ; une main d'époque a écrit au-dessus le clair (mots allemands ou français, noms propres). Un mot glosé couvre souvent PLUSIEURS nombres (syllabes) ; parfois un nombre = un mot. Certaines lignes de nombres n'ont pas de glose.

Tâche : pour chaque ligne de nombres, donner l'alignement mot de glose → nombres situés dessous, plus le texte en clair qui s'intercale sur la ligne.
Format du fichier de sortie (UTF-8) :
# vNNNx
L01: 873 338 => amitié | 493 12 => ∅ | C: damit wir | 598 => Project
- `nombres => mot` : le mot de glose (graphie exacte, abréviations telles quelles, « ? » pour une lettre illisible, mot douteux entre {accolades}) et les nombres qu'il recouvre ;
- `nombres => ∅` : nombres sans glose au-dessus ;
- `C: …` : texte en clair (non chiffré) écrit sur la ligne même des nombres (transcris-le aussi bien que possible ; « … » si illisible).
Une ligne de sortie par ligne manuscrite de nombres. Si l'alignement exact mot/nombres est incertain, mets les nombres probables et marque `~` devant le mot (ex. `540 316 => ~Interessenten`). Ne complète jamais une glose absente par déduction. Lis les nombres avec soin (1/7, 3/5, 4/9, 0/6). Fin du fichier : « # fin ».
Note aussi, par demi-page, en commentaire `## ` : début/fin de lettre, date, signature, lignes en clair notables (une phrase).

Rapport final (SubagentHandback) : chemin du fichier, nombre de lignes et de couples mot→nombres par demi-page, nombre de nombres sans glose, difficultés. Ne cite pas le contenu au-delà de 3 mots d'exemple.
