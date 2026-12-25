# Consigne de copie (forme seule)
Tu copies les lignes portant des nombres d'une feuille francaise du XVIIIe siecle, a partir des decoupes indiquees. Ouvre chaque image avec Read au moment de la copier ; n'ouvre aucun autre fichier et ne liste aucun dossier. Les decoupes se recouvrent : ne copie une ligne qu'une fois, la ou elle est entiere.
Une ligne de sortie par ligne de la feuille : `page.numero: contenu` (page = L ou R).
Copie toute ligne portant au moins un nombre, et la ligne en clair juste avant et juste apres. Pour les autres lignes en clair : `page.numero: (clair)`.
- Texte courant tel quel, orthographe et ponctuation de la feuille.
- Nombres tels quels, avec leur separateur : point "." ou tiret "-" ; une lettre attachee a un nombre est gardee (12-s, A45, D. 45).
- Petit mot ecrit au-dessus d'un nombre : {mot} juste apres le ou les nombres qu'il couvre, ex. 12-34{mot}.
- Chiffre ou mot illisible ou douteux : "?" a sa place. Ne devine rien ; n'explique pas le sens des nombres, ne cherche pas a les dechiffrer.
- En fin de ligne apres "#" : chiffre repasse, souligne ou barre.
- S'il n'y a aucun nombre sur une page, dis-le.
Ecris seulement ton fichier de sortie ; ne supprime rien, aucune requete reseau, aucun sous-agent. Rends en une ou deux phrases les endroits douteux, sans interpretation.
