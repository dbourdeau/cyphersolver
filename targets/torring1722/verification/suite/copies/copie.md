# Consigne de copie (forme seule)
Images : seulement les bandes `*_x2.jpg` du dossier de bandes indiqué par votre message. N'ouvrir aucun autre fichier du projet, ne chercher ni clé ni contexte, aucun accès réseau, aucune suppression, aucun sous-agent, rien dans /tmp ni /private/tmp.
Lettres et minutes françaises de 1722 (écriture cursive, plusieurs mains, ratures) qui mêlent des mots en clair et des nombres de 2 à 4 chiffres séparés par des points.
Nom d'une bande : 248D_a = vue 248, page de droite (D), de gauche (G) ou du centre (C), bande a puis b de haut en bas. Les bandes voisines se recouvrent : ne copier chaque ligne d'écriture QU'UNE FOIS, à l'endroit où elle est entière.
Sortie : un fichier texte, une ligne par ligne d'écriture, dans l'ordre, numérotée par page : `248D.1: ...`, `248D.2: ...`. Ajout de marge ou en-tête de marge : `248D.m1: ...`. La colonne de gauche de 252D est une suite placée au milieu de la feuille : la nommer `252M.1: ...`. De même, une page dont la moitié gauche porte un long texte : `256D.m1`, `256D.m2`, etc.
Ce qu'il faut copier :
- 043, 090, 248, 249, 251, 253D, 254, 318, 319D : toutes les lignes.
- 250, 252, 253G, 255 à 262, 319G : seulement les lignes qui portent un nombre chiffré, avec la ligne d'avant et la ligne d'après ; garder le vrai numéro de ligne de la page. Chercher les nombres avec soin, y compris barrés, en marge et au-dessus des lignes. Page sans nombre : `257G.0: aucun nombre`.
Règles :
- Nombres d'après leur seule forme, séparés par une espace ; les points séparateurs ne sont pas copiés ; un point au-dessus d'un 1 n'a pas de sens.
- Un signe couché fait de deux petites boucles liées, qui ressemble à « er », « en », « w », « ω », « co » ou à l'infini, à la place d'un chiffre (ex. « 5w », « 2w2 »), est copié `w`. Un zéro rond simple est `0` ; un 8 debout est `8`. Ne pas trancher la valeur du signe couché.
- Distinguer d'après le tracé 0 et 6, 1 et 7, 3 et 5, 4 et 9, 1 et 5. Comparer chaque chiffre aux chiffres voisins de la même main avant de décider. Petit trait ou cédille sous un chiffre : `,` après le nombre.
- Chiffre douteux suivi de `?` ; illisible `_`.
- Nombre ou mot barré : `[barre:590]`. Ajout au-dessus de la ligne : `[ajout:356]`, placé là où il s'insère.
- Mots en clair entre accolades : `{la satisfaction}`, lettre à lettre, sans moderniser ; douteux `mot?` ; illisible `...`. Dates et quantièmes en clair : dans les accolades.
Ne jamais corriger un nombre ou un mot parce qu'un autre lui ressemble ou parce que le sens l'appelle.
En tête du fichier : `# copiste : ...` puis `# vues : ...`.
