# Consigne de copie (forme seule)
Images : seulement les bandes PNG listées par votre message. N'ouvrir aucun autre fichier du projet, ne chercher ni clé ni contexte, aucun accès réseau, aucune suppression, aucun sous-agent, rien dans /tmp.
Minutes et lettres allemandes et françaises des années 1720 (écriture cursive) qui mêlent mots en clair et nombres. Certaines portent, au-dessus des nombres, des gloses fines (syllabes ou mots) d'une main de l'époque.
Un nom de bande : W158_019G_a = volume 158, vue 019, page de gauche (G) ou de droite (D), bande a, b ou c de haut en bas. Les bandes voisines se recouvrent : ne copier chaque ligne d'écriture QU'UNE FOIS, à l'endroit où elle est entière.
Sortie : un fichier texte, une ligne par ligne d'écriture, dans l'ordre, numérotée par page : `W158_019G.1: ...`, `W158_019G.2: ...`. Ajout de marge : `W158_019G.m1: ...` avec, dans la ligne où il s'insère, `[marge]` si l'appel se voit.
- Nombres d'après leur seule forme, séparés par une espace ; le point séparateur n'est pas copié ; les petits points au-dessus d'un 1 n'ont pas de sens.
- Un noeud couché (deux boucles liées, en forme de w, d'oméga ou d'infini) dans un nombre est copié `w`. Un zéro rond simple est `0`. Un 8 debout est `8`. Ne pas trancher la valeur du noeud.
- Chiffre douteux suivi de `?` ; illisible `_` ; deux lectures : `2(1/7)5`.
- Glose posée au-dessus d'un nombre : `208=si`. Une glose par nombre, d'après l'écriture seule ; glose illisible `208=?` ; douteuse `208=si?` ; pas de glose : le nombre seul. Une glose étalée sur plusieurs nombres : `[507 131]=einge`.
- Nombre barré `[barre:75]` ; mot barré `[barre:und]` ; ajout au-dessus de la ligne `[ajout:...]`.
- Mots en clair : transcrits lettre à lettre, sans moderniser ; douteux `mot?` ; illisible `...`. Abréviations laissées telles quelles.
Ne jamais corriger un nombre, une glose ou un mot parce qu'un autre lui ressemble ou parce que le sens l'appelle.
En tête du fichier : `# copiste : ...` puis `# vues : ...`.
