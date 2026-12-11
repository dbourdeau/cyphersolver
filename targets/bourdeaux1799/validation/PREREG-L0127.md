# PREREG v3 — inv. 363 — 3ᵉ lettre tenue à l'écart L0127 — 04/12/2026 (N09 et L0109 brûlées pour la mesure)

## Lettre tenue à l'écart (choisie AVANT toute lecture de sa copie)
**L0127** = chiffre 0127 page droite (en-tête « Gelykheid Vryheid … Burger »), 0128 gauche, 0128 droite, 0129 gauche ;
copie d'époque en clair 0129 droite → 0131 (vue seulement en vignettes 400 px, illisibles). Ni son chiffre ni sa copie
n'ont été transcrits ou alignés. Son chiffre sera transcrit en double passe aveugle avec le lot d'entraînement (sans
copie) ; sa copie ne sera recadrée lisiblement qu'APRÈS le gel de la table v3 et de la fusion de son chiffre. Si la
copie fait < 300 caractères ou ne correspond pas au chiffre → « non concluant », aucune substitution sans nouveau PREREG.

## Table v3 (syllabique)
- Sources : tous les alignements d'entraînement (N01 N02 N04 N07 N09 N10 L0109 T0113 T0118 T0122 T0135 + nouvelles
  paires 0139-0175) ; jamais L0127 (le script refuse un fichier nommé L0127).
- Valeurs admises : mot, préfixe « x- », suffixe « -x », infixe « -x- », plusieurs mots, « <nul> ».
- Candidates : ≥ 1 témoin HIGH, ou ≥ 2 MED venant de ≥ 2 lettres ; majorité stricte (H+M) sinon code exclu ;
  **règle H** : la valeur gagnante doit avoir ≥ 1 témoin HIGH.
- Script : scripts/table_v3.py ; sortie TABLE-entrainement-v3.tsv, gelée (sha256) avant la recadrage de la copie L0127.

## Mesure (une seule exécution)
`/usr/bin/python3 -I scripts/mesure_v3.py TABLE-entrainement-v3.tsv transcriptions/L0127-chiffre.txt clairs/L0127-clair.txt 1799 200`
- Assemblage : « x- » se colle au morceau suivant, « -x » au précédent, <nul> supprimé, code absent = « # » ; un mot
  contenant « # » n'est pas décodé.
- Normalisation (chiffre et clair) : outil.norm + ch→g, ph→f, dt/th→t, finale -en/-e/-n retirée ; coupures de ligne
  « -\n » recollées dans le clair ; clair = corps SANS en-tête ni « (get.) Bourdeaux ».
- Score = LCS(mots décodés, mots du clair) / nb de mots décodés ; contrôles = 200 permutations des valeurs (graine 1799).
- **Seuils : score ≥ 0,85 ET score − max(contrôles) ≥ 0,30, avec ≥ 40 mots décodés** (sinon « non concluant »).
  Jamais assoupli ni refait.

## Conception déclarée
La forme syllabique, la normalisation de flexion et la règle H ont été choisies après essais exploratoires sur
N09 et L0109 (déjà brûlées) et sur N04 (entraînement) avec la table des 8 lettres d'alors : H seule 0,907 (43 mots)
sur L0109 et 0,919 (37 mots) sur N09. Ces chiffres ne valent pas validation.

## Lecture visée si validation : 0224R (1/7/1800, sans copie)
Notation : **sûr** = mot entièrement assemblé de codes de la table v3 (règle H) ; **{probable}** = mot dont ≥ 1
morceau vient d'une valeur d'alignement non retenue par la table ou de l'ordre alphabétique des sections (marque =
section du répertoire) ; **[restitué]** = complété par le contexte seul ; **‹irrésolu›** = code inconnu non restitué.
Règle de Daniel : 95 % de mots sûrs sur ≥ 300 caractères ; sinon lecture partielle déclarée comme telle.

## Empreintes des scripts (avant tout alignement des nouvelles lettres)
f23ddc335d11368f7688faca7ac33ff9959d19d04d40cf83de9e688381d37c6b  scripts/table_v3.py
7f2816ee8afdab5c3cb76d364668268b536cda278b470a4144e6e498b35c974e  scripts/mesure_v3.py
cc4659d918ea0cd550f76c44788a66519bfb30f5576feaf448a7f22dbaa8c984  scripts/outil.py
