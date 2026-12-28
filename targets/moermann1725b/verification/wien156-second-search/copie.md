# Consigne de copie (forme seule)
Images : seulement les bandes JPEG listées par votre message. N'ouvrir aucun autre fichier du projet, ne chercher ni clé ni contexte, aucun accès réseau, aucune suppression (ni rm, ni mv, ni écrasement), aucun sous-agent, rien dans /tmp. Lire chaque bande avec l'outil Read.
Lettres françaises (1725-1726) qui mêlent mots en clair et nombres. Au-dessus des nombres, souvent, des gloses (lettres, syllabes ou mots) d'une main de l'époque.
Un nom de bande : W156_025D_a = volume 156, vue 025, page de gauche (G) ou de droite (D), bande a (haut) ou b (bas). Les bandes voisines se recouvrent : ne copier chaque ligne d'écriture QU'UNE FOIS, à l'endroit où elle est entière.
Sortie : un fichier texte, une ligne par ligne d'écriture (la rangée de gloses et la rangée de nombres qu'elle surmonte font UNE ligne), dans l'ordre, numérotée par page : `W156_025D.1: ...`, `W156_025D.2: ...`. Ajout de marge : `W156_025D.m1: ...`.
- Nombres d'après leur seule forme, séparés par une espace ; le point séparateur n'est pas copié ; les points au-dessus d'un 1 n'ont pas de sens.
- Un noeud couché (deux boucles liées, en forme de w, d'oméga ou d'infini) dans un nombre est copié `w`. Un zéro rond simple est `0`. Un 8 debout est `8`. Ne pas trancher la valeur du noeud.
- Chiffre douteux suivi de `?` ; illisible `_` ; deux lectures : `2(1/7)5`.
- Glose posée au-dessus d'un nombre : `208=si`. Une glose par nombre, d'après l'écriture seule ; un mot long va d'un seul tenant (`601=Comte`) ; glose illisible `208=?` ; douteuse `208=si?` ; pas de glose : le nombre seul. Une glose étalée sur plusieurs nombres : `[507 131]=einge`. Glose barrée puis corrigée : la dernière.
- Nombre barré `[barre:75]` ; mot barré `[barre:und]` ; ajout au-dessus de la ligne `[ajout:...]`.
- Mots en clair : transcrits lettre à lettre, sans moderniser ; douteux `mot?` ; illisible `...`.
Ne jamais corriger un nombre, une glose ou un mot parce qu'un autre lui ressemble ou parce que le sens l'appelle.
- Un signe isolé entre deux points qui n est pas un nombre net (forme de A, de C...) : noter `{A}` ou `{C}`, avec sa glose s il y en a une : `{A}=...`.
En tête du fichier : `# copiste : ...` puis `# vues : ...`.
