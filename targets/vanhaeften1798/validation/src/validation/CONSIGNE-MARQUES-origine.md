# Consigne de passe aveugle — Berlin 1799-1800 (NA 2.01.08 inv. 255 et 256), identique pour A et B — 07/12/2026
Tu transcris des groupes chiffrés numériques (lettre diplomatique néerlandaise, 1799-1800). Chaque groupe = 1 à 3 chiffres
+ éventuellement UNE marque écrite au-dessus (souvent un peu à droite). Les groupes sont séparés par des points.
Une longue hampe descendante sous un 7 ou un 9 fait partie du chiffre, pas une marque.

Marques (notation, à coller au nombre) — même notation que R1944 et inv. 363 :
- `=` double barre horizontale ; `-` barre simple horizontale ;
- `~` onde / petit « m » ou « w » ;
- `v` crochet / coche (√, tick) ;
- `:` deux points (tréma) ;
- `+` croix (barre traversée d'un trait vertical) ;
- `.` point isolé au-dessus ; `^` chevron ;
- `"` deux petits traits courts obliques/verticaux en haut à droite ;
- aucune marque → rien (ex. `114`).
Si une marque ne ressemble à aucune de ces formes, écris `*` et décris-la en fin de ligne après `#`.
Doute sur un chiffre ou une marque → `?` après le groupe (ex. `457~?`).
Tiret long « — » posé SUR LA LIGNE entre deux groupes : `--` comme jeton séparé. Parenthèse : `(` ou `)`.
Petit chiffre écrit au-dessus d'un groupe (correction) : entre crochets après le groupe, ex. `237v[498]`.
Texte en clair (en-tête, « Heil en respect », signature, mots isolés) : `CLAIR: <mots>` sur sa propre ligne, sans numéro.

Format de sortie : un fichier par page, nommé `<vue><côté>.txt` (ex. `0326L.txt`), une ligne manuscrite par ligne de
fichier, préfixée `Lnn` (numérotation TA PROPRE, continue sur la page, de haut en bas ; transcris TOUTES les lignes).
Première ligne : `# <vue><côté> passe <A|B>`.

Méthode : fais d'abord un aperçu de la moitié de page (largeur 1400), puis agrandis chaque ligne en deux ou trois
morceaux (les marques sont petites) avec
`/usr/bin/python3 -I <BERLIN>/scripts/crop_berlin.py <PHASE> <INV> <VUE> SORTIE.jpg x0 y0 x1 y1 [largeur]` (PHASE et INV donnés par l orchestrateur)
(fractions de la DOUBLE page ; page gauche L = x 0.00-0.51, page droite R = x 0.49-1.00 ; le script refuse les autres
moitiés). Sorties dans TON sous-dossier du scratchpad seulement.

Interdits : ouvrir tout autre fichier que cette consigne et tes propres recadrages ; ouvrir directement les images
(passe toujours par crop255.py) ; consulter l'autre passe, toute transcription, table ou clé (R1944, inv. 363, inv. 255 compris) ;
regarder une page de texte en clair ; deviner d'après un sens ; réseau ; navigateur.
