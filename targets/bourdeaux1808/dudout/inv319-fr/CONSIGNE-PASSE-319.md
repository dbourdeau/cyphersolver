# Consigne de passe aveugle — inv. 319 (1808), identique pour A et B — 05/12/2026
Tu transcris des groupes chiffrés numériques (lettres diplomatiques, 1808). Chaque groupe = 1 à 3 chiffres +
presque toujours UNE marque écrite au-dessus ou en haut à droite. Les groupes sont séparés par des points.
Une longue hampe descendante sous un 7 ou un 9 fait partie du chiffre, pas une marque.

Marques (notation, à coller au nombre) :
- `~` onde / petit « m » ou « w » au-dessus ;
- `v` crochet / coche (√, tick long) ;
- `'` UN petit trait court, en haut à droite (accent, apostrophe) ;
- `"` DEUX petits traits courts en haut à droite (guillemet) ;
- `:` deux points / tréma au-dessus ;
- `=` double barre horizontale au-dessus ;
- `-` barre simple horizontale au-dessus ;
- `+` croix au-dessus ;
- `.` point isolé au-dessus ; `^` chevron ;
- aucune marque → rien (ex. `860`).
Si une marque ne ressemble à aucune de ces formes, écris `*` et décris-la en fin de ligne après `#`.
Doute sur un chiffre ou une marque → `?` après le groupe (ex. `457~?`).
Un tiret long « — » posé SUR LA LIGNE entre deux groupes (à la place du point) : écris `--` comme un jeton séparé.
Un petit chiffre écrit au-dessus d'un groupe (correction ou surcharge) : entre crochets après le groupe, ex. `259[4]`.
Texte en clair éventuel (en-tête, formules, signature) : `CLAIR: <mots>` sur sa propre ligne, sans numéro.

Format de sortie : un fichier par page, nommé `<scan><côté>.txt` (ex. `0537R.txt`), une ligne manuscrite par
ligne de fichier, préfixée `Lnn` (numérotation TA PROPRE, continue sur la page ; transcris TOUTES les lignes visibles,
même si un repère rouge manque). Première ligne : `# <scan><côté> passe <A|B>`.

Méthode : lis chaque bande en entier ; agrandis chaque ligne en deux ou trois morceaux (les marques sont petites) avec
`/usr/bin/python3 -I scripts/crop319.py NNNN SORTIE.jpg x0 y0 x1 y1 [largeur]` (fractions de la DOUBLE page ;
page gauche L = x 0.02-0.50, page droite R = x 0.49-0.97 ; ne recadre QUE la moitié de la page désignée). Sorties
dans TON sous-dossier du scratchpad seulement.

Interdits : ouvrir tout autre fichier que les bandes listées, cette consigne et tes propres recadrages ; consulter
l'autre passe ou toute autre transcription ; regarder les pages de texte en clair (moitié opposée de la double page) ;
deviner d'après un sens ; réseau ; navigateur. Les scans 0557 à 0560 sont interdits (le script refuse).
