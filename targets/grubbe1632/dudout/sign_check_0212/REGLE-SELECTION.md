# Planche grubbe-0212 — relecture aveugle SIGNE PAR SIGNE (règle écrite et hachée AVANT les vignettes)
Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026, pour Brice Dudout (accord du 02/12 : « oui fais les trois planches »).
Lettre : Grubbe au Roi, Torgau, 30 oct. 1632, Riksarkivet R0000791, img 259 (original, gloses d'époque rangées 0-2) et 260 (« Doublett »).
Sources lues : `../FICHE-LECTURE-grubbe.md`, `../KEY-G259.json`, `../TRANS-260.json`, `../GLOSS-259.json`, `../RESULTAT-G260.md`,
`../PREREG-G260.md`, `../../HANDOFF.md` ; clé de Salvius 1633 (copie privée `../../salvius-0212/prive/`, DECODE, jamais republiée) consultée
pour situer les mots. **Aucun fichier gelé n'est modifié** (TRANS-260, GLOSS-259, KEY-G259, FICHE).
Modèles : `cobham-1588/planche-0212/` (copié) ; `wenmi/AUDIT-PAGES-2911/brouillons/lettres-0212/REGLE-SELECTION.md` (effets écrits d'avance).
🔴 Images Riksarkivet : privées. Vignettes seulement dans `_planches-serve/grubbe-0212/` (réseau local) et sur SPOF_2 ; jamais dans un dépôt.
Noyau : `scripts/planche_core.py`, copie TELLE QUELLE (sha256 6071fb5c…7529, non modifié). Spécification : `spec.json` (`scripts/make_spec.py`),
hachée avec ce fichier et les scripts dans `REGLE-SELECTION.sha256`. Correspondance réponse → forme : SPOF_2
`Archives-Veille-cyber/dechiffrements-europe/planches-prive/grubbe-0212/cle-PRIVEE-grubbe-0212.json`, jamais chargée dans la page.

## Présentation (consigne de Brice)
Un signe par question : la ligne (voisins visibles, cadre rouge) puis le signe isolé agrandi (le reste flouté). Ni glose, ni clair, ni valeur.
Pour D1–D3 (rangées glosées de 259), le cadre de contexte est serré en hauteur pour EXCLURE les gloses écrites au-dessus.
Options = FORMES de la même main, prises dans des groupes de mots sûrs (FICHE) : main de 259 pour les questions sur 259, main de 260 pour
celles sur 260 ; jamais une cible ni un contrôle (garde-fou de chevauchement dans make_spec.py). Options texte du noyau : aucune / autre forme ;
impossible à distinguer ; illisible ; pas un signe (tache, trait) ; remarque libre. Graines : questions 20261207, options 20261208.

## Base
FICHE : 158 mots, 114 sûrs, 21 {probables}, 4 [restitués], 19 ‹irrésolus› → **lus par le sens 139/158 = 88,0 %** (règle de Daniel : ≥ 95 %
sur ≥ 300 caractères, soit ≥ 151/158). Il faudrait 12 mots ‹irrésolus› de plus : **aucune planche de formes ne peut y conduire** (voir écartés).

## Cibles (6)
### D. Désaccords 259 / 260 : la forme seule tranche (3 demandés + 1 ajouté)
| code | position | lecture actuelle (259) → autre | formes |
|---|---|---|---|
| D1 | 259 rangée 1, 1er chiffre de `85` (260 : `75`), glosé g | 8 → 7 | 7 (79 kunna, 72 Magdeburg) / 8 (82, 83 de fotfolket) |
| D2 | 259 rangée 2, 1er chiffre de `45` (260 : `75`), glosé g | 4 → 7 | 7 (idem) / 4 (44 kunna, 46 wid, 47 Magdeburg) |
| D3 | 259 rangée 1, 2e chiffre de `14` (260 : `17`), glosé s | 4 → 7 | 7 2e chiffre (47, 77 de Magdeburg) / 4 2e chiffre (44 kunna, 64 fotfolket) |
| D4 | 259 r. 7, 2e chiffre de `54` dans « wid » (260 l. 8 : `57`) | 4 → 7 | idem D3 |
D4 est ajouté (déclaré) : en choisissant les formes, j'ai vu que 259 écrit **14, 54, 64** là où 260 a **17, 57, 67** dans tout un passage
(259 r. 6 = 260 l. 6-7 « Brunswiich hemptas muste så ») et `54` dans « wid » (r. 7) ; mais 259 écrit aussi des 17 à 7 net ailleurs (r. 3 après « Magdeburg », r. 7 fin de « dagars »).
D3 et D4 posent donc la même question (le 2e chiffre 7 de cette main ressemble-t-il à un 4 ?) sur un mot glosé et sur un mot non glosé.

### E. Un signe décide si un mot ‹irrésolu› devient lu (2)
| code | position | lecture actuelle | ce que la forme décide |
|---|---|---|---|
| E1 | 260 l. 5, petit groupe interlinéaire au-dessus de `83` dans ‹eftreendeel› (note de TRANS-260 : « 25 ») | ‹eftreendeel› irrésolu | `25` (= e, glosé) inséré après t → « efter een deel » : **irrésolu → lu** |
| E2 | 260 l. 28, petit groupe interlinéaire au-dessus de `83` dans ‹tiiset› (note : « 57 ») | ‹tiiset› irrésolu | `57` (= w) à la place de t → « på thet wiiset » : **irrésolu → lu** |
Formes E1 : 25 (rendevous, tusende) / 23 (fotfolket, effective) / 15 (rendevous, tusende). Formes E2 : 57 (wid, Brunswiich) / 51 (wid, Churfyrstlige) /
54 (hemptas : un seul exemple, le 54 de « på » l. 27 est barré d'un trait). Le petit groupe entier est le signe (les deux chiffres décident ensemble).

### Écartés (avec raison)
- ‹hotta› (l. 8) et ‹hkoningz› (l. 26) : le `66` est net dans 260 ET dans 259 ; le « h » est très probablement la fin de « widh » (widh otta dagars ;
  widh Koningz…) : question de coupe, pas de forme. Piste pour 🔓 (addendum), hors planche. De même l. 27 : la marge « 75 30 25 82 12 » (« gretz »)
  à insérer au signe F donnerait « Koningzgretz » (Königgrätz) : 5 groupes, pas un signe.
- {efter} (l. 34, `23` = f à la place de e) : le 3 de 260 est ambigu (3/5), mais 259 porte un `23` net au même endroit : une forme de 260 ne déciderait rien.
- {temmeligen} (l. 37, `18`) : 8 net ; {sexton} `37`, {fyra} `33` : identiques et nets dans 259 et 260 (question de valeur, pas de forme).
- {knechtar} (l. 33) et les ‹?› des l. 18 et 19 : taches d'encre couvrant un groupe ; aucune forme à comparer.
- 1253 (glose « Gallits?/Cellits? ») : aucune capitale G ou C de la main du gloseur ; glose de `rr` illisible ; `uu`, `aa`, `ee`, `dg` : codes de mots,
  la forme ne donne pas la valeur ; ‹twiistour›, ‹mosteuht› ‹sta›, ‹rsathmehren›, ‹kousin›, ‹iin› : plusieurs signes ou question de sens.

## Contrôles cachés (3), présentés comme les cibles, mêlés à elles
K1 = 259 r. 3, 7 de `78` dans « kunna » (formes 7 / 8, attendu 7) ; K2 = 259 r. 5, 1er 4 de `44` dans « fotfolket » (formes 7 / 4, attendu 4) ;
K3 = 260 l. 10, `57` de « wid » (wid Magdeburg) (formes 57 / 51 / 54, attendu 57).
Seuil : **2 contrôles manqués ou plus → planche non utilisée** (aucune modification) ; **1 manqué → seules les réponses qui CONFIRMENT la lecture
actuelle comptent** (D1 8, D2 4, D3 4, D4 4, E1 25, E2 57).

## Effets écrits d'avance (une réponse = la forme choisie ; remarques = notes, jamais une valeur)
« impossible à distinguer », « illisible », « aucune / autre forme », « pas un signe » = indécis.
1. D1, D2 : 7 → le `85`/`45` de 259 est un 7 mal formé : la glose g de 259 vaut pour `75` (75 = g attesté par les gloses, plus seulement par Salvius) ;
   8 / 4 → homophone gardé (85, 45 = g dans KEY-G259) ; indécis → non tranché (état de RESULTAT-G260).
   D3, D4 : 7 → la main de 259 fait le 2e chiffre 7 comme un 4 ; D3 : 17 = s attesté par la glose ; D4 : « wid » de 259 = 57 comme 260 ;
   4 → 14 / 54 sont écrits tels (homophone, ou faute du chiffreur pour D4, car 54 = p glosé) ; indécis → non tranché.
   **Aucun mot ne change de catégorie** par D1–D4 (ces mots sont déjà comptés lus par le sens) ; une clé v2 éventuelle va dans un addendum, KEY-G259 reste gelée.
2. E1 : 25 → ‹eftreendeel› = « efter een deel », **lu** ; E2 : 57 → ‹tiiset› = « wiiset », **lu**. Toute autre réponse → le mot reste ‹irrésolu›.
   Décompte : on garde la coupe de la FICHE (1 jeton par mot visé), pour ne pas gonfler le dénominateur.
3. **Meilleur cas : 141/158 = 89,2 %** (E1 et E2 confirmés). **Pire cas : 139/158 = 88,0 %** (inchangé). Le seuil de 95 % (151/158) n'est atteint
   dans aucun cas : la lettre reste *read in part*. (Hors planche, les coupes « widh » de l. 8 et 26 donneraient au plus 143/158 = 90,5 %.)
4. Les fichiers gelés ne sont jamais modifiés ; résultats dans un addendum daté et haché (`ADDENDUM-PLANCHE-0212.md` dans grubbe-0212/).
5. **Une seule mesure** : aucune seconde planche sur ces positions, quelle que soit la réponse.

9 questions (6 cibles + 3 contrôles). Une cible indécoupable est retirée avant toute réponse et notée ici en v2.

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des vignettes v1 — aucune vignette v1 n'a été montrée)
- Aucune cible retirée ; les 6 cibles et 3 contrôles sont découpables. E1 : le petit groupe semble repassé ou barré d'un trait ; « illisible » y est attendu possible.
- Boîtes recalées (la v1 coupait le signe ou mordait sur un voisin) : 7 de `79` « kunna » (sans le 9), 7 de `47` « Magdeburg » (sans le trait du 4),
  `23` de « fotfolket », `57` de « Brunswiich », `51` de « Churfyrstlige » (chiffre de droite entier), bas de E1 (sans le haut du `83`),
  haut de D2 (moins de la queue de la glose g, qui reste floutée hors du cadre).
- Spécification : `spec-v2.json` (scripts/make_spec.py et make_planche.py modifiés) ; hachés dans REGLE-SELECTION-v2.sha256. 9 questions (6 cibles + 3 contrôles).
