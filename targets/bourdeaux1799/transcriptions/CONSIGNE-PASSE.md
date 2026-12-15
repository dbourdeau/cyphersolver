# Consigne de passe aveugle (identique pour A et B)
Tu transcris des groupes chiffrés numériques (lettres diplomatiques néerlandaises, 1799). Chaque groupe = 1 à 3
chiffres + éventuellement UNE marque écrite au-dessus (parfois un peu à droite). Les groupes sont séparés par des
points sur le manuscrit. Une longue hampe descendante sous un 7 ou un 9 fait partie du chiffre, pas une marque.
Marques (notation) :  `=` double barre horizontale ; `-` barre simple ; `~` onde / petit m (comme « m » ou « w ») ;
`v` crochet / coche (tick, √) ; `:` deux points (tréma) ; `+` croix ; `.` point isolé au-dessus ; `^` chevron.
Aucune marque → rien. Doute sur un chiffre ou une marque → ajoute `?` après le groupe (ex. `457~?`).
Un tiret « — » sur la ligne entre groupes : écris `--`. Une parenthèse : écris `(` ou `)` comme un groupe.
Un chiffre écrit en petit au-dessus d'un groupe (correction) : écris-le entre crochets après le groupe, ex. `237v[498]`.
Le texte en clair (mots) éventuel : écris `CLAIR: <les mots>` sur sa propre ligne.
Format de sortie : un fichier par page (scan+côté), une ligne manuscrite par ligne de fichier, préfixée `Lnn`
(numérotation TA PROPRE, continue sur la page, dans l'ordre des bandes ; ignore les petits repères rouges s'ils
divergent). Première ligne du fichier : `# <scan><côté> passe <A|B>`.
Interdits : ouvrir tout autre fichier que les bandes listées et ta consigne ; consulter l'autre passe ; deviner
d'après un sens. Lis chaque bande en entier à pleine résolution ; recadre-la toi-même (scripts/crop non fournis :
utilise seulement l'outil Read sur les fichiers donnés).

## Ajout v2 (04/12/2026, après le lot 1 ; s'applique aux lots suivants)
- Marque « deux petits traits obliques/verticaux » (″) en haut à droite : `"` ; un seul petit trait de ce type : `"?`.
- Une bande peut contenir plus de lignes que n'en indiquent les repères rouges (détection imparfaite) : transcris
  TOUTES les lignes visibles, numérotation propre et continue sur la page. Agrandis chaque ligne (PIL autorisé,
  /usr/bin/python3 -I avec sys.path vers /Users/bdudout/Library/Python/3.9/lib/python/site-packages, sorties dans
  ton scratchpad).
- Lignes en clair (en-tête, « Heil en respect », signature, texte) : `CLAIR: …`, sans numéro Lnn.

## Ajout v3 (04/12/2026 soir, lot 4)
- Les bandes sont élargies : elles peuvent montrer un bout de la page voisine ou de la reliure → ne transcris que la
  page désignée (L = gauche, R = droite). Si une ligne semble coupée au bord, vérifie sur le scan complet
  images/scans/NL-HaNA_2.01.08_363_<NNNN>.jpg (même moitié seulement, recadrage autorisé) et termine la ligne.
- Post-scriptums chiffrés : `CLAIR: P.S.` puis lignes Lnn qui continuent la numérotation.
- Travaille dans TON sous-dossier du scratchpad (nom donné dans ta mission), jamais ailleurs.
