# PREREG — mesure unique, lettre n° 530 (f. 0842, 16 juillet 1903) contre la clé navale n° 394 filmée

Écrit le 2026-12-04 (fil 🔓), AVANT tout téléchargement ou lecture des pages de la « Разборная тетрадь » du Ключ № 394
(f. 0896-0951 ; seules les 60 premières lettres OCR des en-têtes de f. 886-898, 902, 909, 918, 920, 927, 951, 952 ont été vues,
pour établir la pagination : page p = codes 150(p-1)…150p-1, vue = 895 + p).

## Hypothèse
Les 26 groupes de 4 chiffres de la lettre 530 sont des valeurs du Ключ Морского Министерства № 394 (dictionnaire à 4 chiffres,
homophones 3/6/9 par mot ; Разборная тетрадь filmée sur le rouleau 83). Les gloses au crayon de la lettre sont un clair d'époque partiel.

## Entrées figées (hachées ci-dessous)
- blind/T1_claude_0842.txt et blind/T2_opus_0842.txt : deux transcriptions indépendantes ; les 26 groupes concordent 26/26.
- mesure530/reference_R.tsv : 18 groupes dont la glose est lue avec le même préfixe par T1 et T2 (exclus : g05, g11, g12, g19-g22, g26, gloses divergentes ou signes).
- mesure530/score.py : règle de score et témoins.

## Procédure (une seule fois)
1. Télécharger (NARA, 1 requête / 8 s) les vues 895 + floor(code/150) + 1 des 24 codes distincts ; SHA-256 dans frames-roll83-0412.tsv.
2. Lire dans la vue l'entrée imprimée/écrite en face du code exact ; l'écrire telle quelle dans mesure530/lookup.tsv (code, vue, valeur, remarque). Entrée illisible ou absente = valeur vide (compte comme échec). Pas de correction après le score.
3. Lancer : `/usr/bin/python3 -I score.py reference_R.tsv lookup.tsv` → mesure530/score_out.txt.

## Règle
Valeur normalisée (minuscules, ѣ→е, і→и, lettres cyrilliques seules) qui commence par le préfixe de référence = juste.
Score = justes / 18. Témoins : 200 dérangements (graine 20261204) des valeurs lues entre les 18 groupes ; meilleur témoin retenu.
**PASSE si score ≥ 0,85 ET score ≥ meilleur témoin + 0,30.** Seuil jamais assoupli ; en cas d'échec, pas de seconde mesure sur ces données.

## Ce que la mesure dit et ne dit pas
Elle teste l'identité de la clé (394) et l'accord des gloses d'époque ; elle ne « lit » rien de nouveau : la lettre a été lue à l'époque.
Le texte complet (groupes sans glose sûre) sera donné ensuite à titre descriptif, hors score.
