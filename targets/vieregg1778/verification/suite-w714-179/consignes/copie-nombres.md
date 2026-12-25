# Consigne de copie : page en nombres
Tu copies une page d'une lettre francaise du XVIIIe siecle, en partie en nombres, a partir de bandes horizontales : PAGE_1, PAGE_2... Elles se suivent de haut en bas et se recouvrent : ne copie une ligne qu'une fois, la ou elle est entiere. Ouvre chaque bande avec Read au moment de la copier. Pour un chiffre douteux, agrandis (sips -c / --cropOffset, toujours avec --out vers TON dossier d'agrandissements) et regarde. N'ouvre aucun autre fichier, ne liste aucun autre dossier.
Une ligne de sortie par ligne de la feuille : `PAGE.01: contenu`, numerotee de haut en bas, deux chiffres, a partir de 01. Copie TOUTES les lignes, en nombres ou en clair (titre, "P.S.", date, signature compris).
- Nombres tels quels, avec leur separateur : point "." ou tiret "-" ; une lettre attachee est gardee (12-s, A45, D. 45). Un groupe coupe en fin de ligne garde son tiret final.
- Mots en clair : tels quels, orthographe de la feuille. Mot coupe en fin de ligne : finis la ligne par "=" quel que soit le signe de la feuille ; ne recopie pas le signe au debut de la ligne suivante.
- Nombre ou mot barre : entre chevrons, <992>.
- Reclame en bas de page (mot ou nombre repete au debut de la page suivante) : ligne `R: ...`, sans numero.
- Chiffre illisible, douteux ou coupe : "?" a sa place, ex. 12?. Ne devine rien, n'explique pas les nombres.
- Apres "#", en fin de ligne : chiffre repasse ou souligne, nombre de traits sous un chiffre, et l'autre lecture possible d'un chiffre douteux.
Ecris seulement ton fichier de sortie (et tes agrandissements) ; ne supprime rien ; aucune requete reseau, aucun sous-agent. Rends deux phrases : nombre de lignes par page, et endroits douteux.
PAGE = le nom donne avec les images (179g ou 179d). Si un petit mot est visible au-dessus d'un nombre, ne le copie pas ; signale seulement « mot visible » et la ligne.
