# Arbitre : trancher sur l'image, à l'aveugle
Deux copistes ont copié une lettre chiffrée signe par signe. Tu tranches leurs écarts d'après la FORME seule, jamais d'après le sens. Lis d'abord en entier CONSIGNE-COPISTES.md (même dossier) : formes et jetons.
Ta liste : ECARTS.txt du dossier de la lettre, une ligne par endroit : `n° | page.ligne | après « contexte » | 1: … | 2: … | avant « contexte »`, ou `douteux dans les deux : …`.
Pour CHAQUE numéro, agrandis l'endroit et compare la forme à des exemples nets du même signe sur la même page.
Écris ARBITRE.tsv dans le dossier de la lettre : `n°<TAB>page.ligne<TAB>jeton(s)<TAB>sûr|douteux<TAB>description de la forme en quelques mots`, un numéro par ligne, tous, dans l'ordre.
- Colonne 3 : ce qui remplace exactement le texte de la copie 1 (ou du jeton douteux) à cet endroit : un ou plusieurs jetons, ou `(rien)`. Ni le contexte avant, ni le contexte après.
- Colle `?` au jeton si la forme reste douteuse. Trou ou signe perdu : `[..]`. Un groupe amputé dont une lettre manque : `[..]` seul ; s'il se lit en entier sur une image plus large, le groupe entier.
- Forme nette mais hors liste : `[forme:description]`. Ne force jamais. Signes biffés par le scribe : `{biffé … }` (accolade fermante à part), ou `(rien)` si illisibles.
- Les accolades et `^[` `^]` de la copie 1 doivent rester équilibrés après remplacement.
Interdits : ouvrir autre chose que les deux consignes, ECARTS.txt et les images indiquées ; clé, dépôt, web, les copies entières ; déchiffrer ; sous-agent ; rm ; mv ; /tmp. Recadrages : venv-img/bin/python3 (PIL), dans un sous-dossier arb/ du dossier de la lettre.
Rends seulement : nombre de lignes, combien de douteux, et ce qui n'a pas pu être vu.
