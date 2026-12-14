# PREREG-C1659 — dépêches de Peder Charisius, La Haye 1659-1660 (Rigsarkivet TKUA Nederlandene, AO unité 261383)

Rédigé le 02/12/2026 par l'agent 🔓 (Opus), AVANT tout décodage de la réserve R1. Brice Dudout with Claude.

## Objet
Tester si la clé Charisius v2 — EXISTING-BASED : tirée uniquement des gloses (déchiffrements interlinéaires d'époque de la
chancellerie de Copenhague) des pages de construction v200g, v223d, v224d, v238d, v240d, v242g (clé v1, haag-1660) et
v246d, v251g, v251d (extension du 02/12, cle/GLOSES-EXTENSION-v2.tsv) — lit les pages glosées tenues à l'écart.

## Portion mesurée (règle écrite AVANT, non choisie ici)
R1 = 261383 v247 page gauche + v250 page droite, fixée dans haag-1660/mesure/CHOIX-RESERVE.md (sha256 74da7297…, gelé et
horodaté avec GEL-H1660 le 02/12 à 07:27:24 GMT) : « elles ne servent PAS à construire la clé ». R1 a été transcrite à
l'aveugle (sans clé) par un agent Opus le 02/12 (R1-chiffre.txt, R1-reference.txt, R1-NOTES.md, copies identiques des
fichiers de haag-1660/mesure/, datés 08:15), puis laissée NON mesurée et non grillée (haag-1660/mesure/AVENANT-1.md).

## Fichiers gelés (GEL-C1659.sha256)
- mesure/R1-chiffre.txt, mesure/R1-reference.txt, mesure/R1-NOTES.md (réserve et référence = gloses d'époque).
- cle/CLE-CHARISIUS-v2.tsv (clé figée) ; cle/GLOSES-EXTENSION-v2.tsv ; haag-1660/cle/CLE-CHARISIUS-v1.tsv et
  GLOSES-CONSTRUCTION.tsv (sources).
- mesure/tools/groupmesure.py (métrique) ; mesure/CALIB-*.txt et CALIB.out.

## Métrique « group/chaîne » (référence alignée = gloses d'époque)
Voir l'en-tête de groupmesure.py. En bref : décodage séquentiel (la série de l'indicateur se transmet aux mots suivants) ;
code = 1 point si la glose de la clé égale la glose de référence (normalisée ; préfixe commun ≥ 4 lettres accepté) ;
mot épelé = lettres de référence (hors « - ») moins la distance de Levenshtein ; mots avec un « ? » dans la référence
exclus. S = points / poids. Codes absents de la clé = 0 point (la clé est jugée telle quelle).
- 200 témoins, graine 20261202 : permutation aléatoire des 24 lettres dans chaque série + gloses de codes permutées.
- **Critère fixé avant : PASS si S ≥ 0,85 ET S ≥ max(S témoins) + 0,30.** Accord en mots rapporté, non décisif.
- UNE seule mesure ; R1 grillée ensuite. Commande (depuis mesure/) :
  python3 -I tools/groupmesure.py ../cle/CLE-CHARISIUS-v2.tsv R1-chiffre.txt R1-reference.txt --controls=200 --seed=20261202 --show

## Calibration (pages de construction, gloses « sûr », donc optimiste)
98 unités, poids 338 : S = 0,973 ; témoins max 0,175 (moy. 0,047) ; marge +0,799.

## État de connaissance de R1 — écarts déclarés
1. En faisant l'inventaire, l'agent a LU les fichiers R1-chiffre/R1-reference/R1-NOTES (nombres et gloses de référence),
   avant de construire l'extension v2 et d'écrire cette métrique. Aucun décodage de R1 n'a été fait (ni à la main ni par
   script). Atténuations : (a) l'extension ne prend que des gloses des pages de construction ; (b) deux lectures de
   construction qui iraient dans le sens de R1 ont été ÉCARTÉES faute de lecture sûre : 775 lu « Hand/Hans/Sand ? » sur
   v246d et v251g (v1 : « Land », conservé) et 1137 lu « und ?/med ? » sur v246d (non ajouté) ; (c) les témoins subissent
   la même métrique.
2. La métrique (comparaison de chaînes plutôt que nombre à nombre) a été choisie en sachant, par R1-NOTES, que
   l'aligneur de référence attribue parfois une lettre à l'indicateur (ex. « n.e.g.o.t » sur 1.17.9.11.18).
3. Le « 34 = a + passage en série C » vient de v251d (« Skane »), page de construction.

## Famille (tkua-261381-1656)
Le post-scriptum du 4/4/1656 (261381 img 524) emploie la même construction (indicateur + alphabets décalés de 24 lettres)
mais d'autres indicateurs (6 → a=7, 33 → a=5, 34 → a=6) : 33 et 34 n'y ont pas la valeur qu'ils ont chez Charisius
1659-60. La clé a donc changé entre 1656 et 1659 ; la clé v2 n'est pas appliquée à 524 (grillée) et la mesure ne porte que
sur 261383.

## Limites
Codes du répertoire non vus en construction → 0 point (pénalise la clé) ; la référence R1 contient 43 « ? » et des gloses
incertaines (R1-NOTES) ; petite portion. Un FAIL n'invaliderait pas le modèle des lettres ; un PASS validerait la clé
v2 telle quelle (lettres + codes connus).
