# Relevé de groupes de chiffres dans un manuscrit persan
Chaque image pNN.jpg montre deux pages indépendantes (gauche « g », droite « d »). Écriture nastaliq, chiffres persans ۰۱۲۳۴۵۶۷۸۹.
Ouvre avec Read CHAQUE image de ton lot, une par une, toutes, sans en sauter. Ne lis aucun autre fichier du dossier parent, ne cherche rien ailleurs, aucune requête réseau, ne supprime rien.
Relève, dans les phrases et dans les marges :
1. tout groupe d'au moins 2 chiffres posé dans une phrase (ou en marge en regard d'une phrase) ET souligné, surligné ou encadré d'un trait ;
2. tout groupe d'au moins 3 chiffres dans une phrase, même sans trait, qui semble prendre la place d'un mot.
Ne relève pas : folios, tables, grilles, carrés, figures, nombres d'une table astronomique. En cas de doute, relève et dis le doute. Les mots soulignés sans chiffre ne sont pas demandés.
N'interprète pas : ne propose aucun sens pour les chiffres.
Si un détail est trop petit, tu peux recadrer l'image avec ffmpeg dans ton dossier de sortie.
Sortie : un fichier JSON, une entrée par image, dans l'ordre :
{"image":"p01","type_g":"texte|table|figure|vide|mixte","type_d":"...","groupes":[{"cote":"g|d","x":..,"y":.. (pixels de l'image),"chiffres_gauche_a_droite":"..","trait":"dessous|dessus|aucun|cadre","encre":"noir|rouge","nature":"place d'un mot|date|quantite|degres|somme|renvoi|indecis","contexte":"mots avant / apres","doute":".."}]}
Une image sans groupe a "groupes":[]. N'écris une entrée qu'après avoir vraiment vu l'image.
