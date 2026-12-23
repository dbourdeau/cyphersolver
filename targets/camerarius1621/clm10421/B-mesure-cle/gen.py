import sys
T='''498|1|50.64.10.35.19.60|submet|sur|b lisible en HD
498|2|26.45.59.70.40.69.19.49|insulter|sur|
498|3|1911|Majesté (Ma.té)|probable|bord droit coupé
499|1|1174|obeissance|sur|
499|2|1503|court|sur|
499|3|1686|Roy de la G. Bretagne|sur|
499|4|1975|ministres|sur|
499|5|1686|Roy de la G. Bretagne|sur|
499|6|1684|[Roy de la Gr. Bretagne, biffé]|douteux|renvoi marginal : 'son beaufils ...' (non lu en entier)
499|7|50.13.45.56.70.38.60|sensuit|sur|
499|8|628|conseil ?|douteux|glose pâle
499|9|1683|Conseil [...]|douteux|fin illisible ; peut appartenir au 628 de la ligne du dessus
500|1|2570|je|sur|
500|2|2508|restituer ?|probable|corrige 'ceremonie ?' ; coupé au bord gauche du zoom, sens de la phrase compatible
500|3|2537|Romaine Catholique|sur|
500|4|2485|religion|sur|
500|5|918|Angleterre|probable|corrige 118 : premier chiffre à boucle
500|6|2854|traitte|sur|
500|7|1476|mariage|sur|
500|8|6.8.17.43.32.44.34.38|accompli|sur|43 surchargé ; 'sont tels' est une retouche du texte clair
500|9|17.43.42.50.64.35.22|consume|sur|42 traversé par une tache
500|10|1569|Infante|probable|corrige 'illisible'
500|11|18|abfallen (all.)|probable|corrige 'illisible' ; nombre peu net
500|12|2485|religion|sur|
500|13|2215|Papstumb / papauté|sur|
500|14|2485|religion|sur|
501|1|14.6.64.19.64.58|faveur|sur|
501|2|2215|Papstumb / la papauté|sur|
501|3|1007|ennemis|sur|
501|4|2485|religion|sur|
501|5|14.55.46.29.12.13.64.49|froideur|sur|
501|6|29.8.67|[illisible ; 'agents' et un autre mot biffés]|douteux|
501|7|2854|traitte|sur|
501|8|1476|mariage|sur|
501|9|2119|utilité|sur|
501|10|1696|Roy d'Espagne|sur|
501|11|8.25.6.42.24.13.32.22.45.60|changement|sur|
501|12|26.61.49.13|jure|sur|
501|13|1727|couronnement / coronation|probable|deux gloses superposées
501|14|61.38.19.42.60|vint|sur|5 nombres pour 4 lettres
501|15|1725|Couronne|sur|
501|16|50.64.14.20.49.26.55|souffrir|probable|7 nombres pour 8 lettres ; f double probable, 'soufrir' possible
501|17|2485|religion|sur|
501|18|61.49.6.67.19|vraye|sur|premier essai biffé
501|19|13.50.8.55.29.60|escrit|probable|corrige 'esprit' : pas de p ; contexte 'par ... et de bouche'
501|20|10.43.61.8.28.22|bouche|sur|
501|21|2537|Catholique romaine|sur|
501|22|2485|religion|sur|
501|23|29.12.52.31.43.40.9.60.55.29.22|idololatrie|sur|
501|24|43.60.63.49.43.67.13|ottroye|sur|
501|25|12.6.32.42.19|damne|sur|
501|26|1633|jura|sur|
501|27|32.19.42.60|ment|sur|lettres écrites une à une
502|1|422|lettres|sur|vue non couverte avant
502|2|2358|Prince d'Angleterre|sur|
502|3|2209|pape|sur|
502|4|1476|mariage|sur|
502|5|182|articles|sur|
502|6|1476|[Prince ? biffé] mariage ?|douteux|
502|7|1364|Haye|sur|'''
open(sys.argv[1],'x').write('vue\tordre\tnombres\tglose\tetat\tremarque\n'+T.replace('|','\t')+'\n')
