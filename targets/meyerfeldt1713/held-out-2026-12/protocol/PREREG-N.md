# PREREG-N — critère pour la portion tenue à l'écart : page 52, pièce N (16 décembre 1713)

Ce texte a été écrit APRÈS l'étalonnage sur la pièce I (RESULTAT-brut.txt, RESULTAT-ETALONNAGE.md). Il a été écrit AVANT que quiconque ne charge le clair de N (pages 49d à 51g), et avant toute lecture des pages 48 à 52 ou des sorties des lecteurs de N par son auteur. Il est haché dans PREREG-N.sha256. Un autre agent fera la mesure.

## Seuil tiré de l'étalonnage
- Étalonnage, pièce I (lecteur A, clé gelée 756b750d…, clair moderne lu par l'agent de mesure) : similarité **0,7267**. Meilleur témoin : 0,3071.
- Règle fixée dans PREREG-I : X est la plus grande valeur de {0,85 ; 0,80 ; 0,75 ; 0,70 ; 0,65 ; 0,60} qui reste ≤ 0,7267 − 0,05 = 0,6767. On obtient donc **X = 0,65**.
- L'étalonnage atteint 0,70 ou plus : la validation est jugée faisable avec ce type de lecture.

## Critère (pour chaque lecteur, séparément)
On note S la similarité du décodé de la page 52 contre le clair normalisé de la pièce N. On note W le meilleur témoin, c'est-à-dire le maximum sur les 200 tables permutées et les 200 chaînes mélangées, toutes deux décodées et notées de la même façon.

Le critère est **atteint** pour un lecteur si **S ≥ 0,65 ET S ≥ W + 0,30**.

- Lecteurs : A et B. Tous deux sont mesurés, une fois chacun. Les deux résultats sont rapportés, quel que soit le résultat.
- Les deux lecteurs atteignent le critère : « critère atteint sur la portion tenue à l'écart (page 52) ».
- Un seul lecteur l'atteint : « critère atteint pour le lecteur X seulement ». On rapporte alors le désaccord entre lecteurs, sans choisir après coup.
- Aucun lecteur ne l'atteint : « critère non atteint ».
- Les mots « lu », « validé », « solved », « 100 % », « inédit » et « premier » sont exclus du rapport. La classe honnête est « accord mesuré sur portion tenue à l'écart ».

## Règles identiques à PREREG-I (sha256 3fbc4dfd…)
- **Décodage.** On lit de gauche à droite et de haut en bas. `{a|b}` → a. `?` est ignoré. `XX`, `##`, `HP` et `-` seul (y compris en position a) donnent un joker `·`, compté comme erreur. `=` et les chiffres entre parenthèses sont ignorés. XB → ei ; HO → w (la variante v est rapportée) ; DM → m ; DK → k ; LH → l. Les autres codes suivent key.tsv (gelée, 756b750d2d489d6d59ad9035966d23a7b22f4e6654af4b02985a6854b5947e00). Aucune correction de la clé n'est permise, même si le diagnostic de I en suggère.
- **Normalisation du clair.** Mise en minuscules ; ä→a, ö→o, ü→u, ß→ss, ſ→s, j→i, y→i. On retire les diacritiques et on ne garde que a-z. On exclut, par des lignes commençant par `%`, l'en-tête, l'adresse, la date, les formules et la signature, ainsi que les notes du transcripteur entre `[...]`. L'orthographe n'est pas altérée et les passages douteux sont notés `?`.
- **Alignement.** Levenshtein SEMI-GLOBAL : on cherche le minimum de lev(décodé, u) sur les sous-chaînes u du clair normalisé de TOUTE la pièce N, ce qui laisse les extrémités du clair libres. La similarité vaut 1 − d / longueur(décodé).
- **Portion mesurée.** Page 52 seule, en entier, pour chaque lecteur. Aucune ligne n'est écartée après coup.
- **Témoins.** 200 tables permutées (`random.Random(1713070101)`) et 200 chaînes mélangées (`random.Random(1713070102)`). On rapporte le max, le q99 et le rang.
- **Outil.** `mesure_I.py` de ce dossier (sha256 d73c9d45125f2f9ebe71f2480c5d8cf36e1037c1c9573d7c5185191d9b2914a4), sans modification : `python3 -I -B mesure_I.py key.tsv clair_N.txt <lecture_page52_lecteurX.txt>`. Le fichier de lecture doit avoir le même format que la lecture A de I (`Ln: CODE CODE ...`).

## Ordre imposé à l'agent de mesure
1. Vérifier les SHA-256 de ce fichier, de mesure_I.py, de key.tsv et des deux lectures de la page 52. Geler ces dernières (hachage) AVANT de charger le clair.
2. Transcrire seulement ensuite le clair moderne de N (pages 49d à 51g) dans clair_N.txt, selon les conventions de clair_I.txt, puis le hacher.
3. Faire une mesure par lecteur, une seule fois. La sortie brute est conservée. Toute mesure supplémentaire (variante HO = v, variantes b, correction de clair_N) est marquée « descriptive » et ne change pas le verdict.

## Limites connues dès maintenant
- Le seuil est calibré sur une seule pièce (≈ 620 signes), un seul lecteur (A) et ma propre lecture d'une main moderne. La qualité du lecteur B n'est pas connue.
- La page 52 compte environ 450 signes : la variance de S est plus forte que sur I.
- Le clair moderne n'est ni d'époque ni garanti. Les abréviations du clair moderne absentes du chiffré (par exemple « Ew. Majt. » dans I) coûtent des insertions et abaissent S.
