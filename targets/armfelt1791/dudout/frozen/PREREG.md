# PREREG — armfelt1791 — lecture des groupes chiffrés de la lettre mixte d'Armfelt du 29 juillet 1791 avec une clé construite sur l'entraînement — 30/11/2026 (agent Opus, fil 🔓)

Haché (SHA-256) AVANT tout décodage de la portion test.

## Pièces (Uppsala UB, Alvin F 508, lettres de G. M. Armfelt à Gustave III, alvin-record:581329)
- Entraînement T1 : vue 823 (juin 1791), p. 2 chiffre mixte + p. 3 déchiffrement d'époque (autre main) → gel/TRAIN-v823.txt. Contenu EXISTING (déchiffré à l'époque).
- Entraînement T2 : Uppsala UB, Alvin F 493 n° 106 (Cazal, Breslau 18/8/1790), gloses d'époque ; transcription du dossier gustave3-apostilles-1772-1786 (F493_no106_Cazal_1790.md). Même code (9xxx mots alphabétiques, 3 chiffres noms/syllabes) : constat 30/11 (9027 bien, 9254 que, 9358 V.M., 385 Monsieur, 320 flotte, 105 Angleterre communs).
- Portion TEST : vue 834 p. droite + vue 835 (lettre du 29/7/1791, en clair avec 49 suites chiffrées, sans glose) → gel/CT-test.txt. Jamais utilisée pour la clé.
- Lettre ENTIÈREMENT chiffrée du même jour (vues 836-840, main de copiste, ≈ 3 970 chiffres) : AUTRE SYSTÈME (voir § Résultat structurel) ; la clé ne s'y applique pas ; hors mesure.

## Ce qui a déjà été vu (honnêteté)
- La portion test a été lue (transcription) et son clair français est connu de l'agent ; quelques hypothèses de mots ont été formées en lisant (ex. « le 9027 que vous voulez faire »), mais 9027 = bien vient de T2. Aucune valeur de la clé n'est tirée de la portion test. Les groupes de la portion test ne figurent pas dans les sources T1/T2 sauf coïncidence de codes.
- Règle de découpage (9 → 4 chiffres, sinon 3) et ordre alphabétique des séries : tirés de T1/T2 (voir KEY-v1.tsv, dernière ligne).

## Méthode de lecture (fixée avant)
1. `python3 -I tools/decode.py gel/KEY-v1.tsv gel/CT-test.txt` : valeurs de la clé gelée, sans retouche.
2. Groupes absents de la clé : proposition par l'ORDRE ALPHABÉTIQUE des séries (interpolation entre voisins connus de la clé gelée) + contexte clair → marqués {probable} ; mot rétabli par le seul contexte → [restitué] ; sinon ‹irrésolu›. Chaque cas justifié dans la fiche.
3. Variantes [x/y] de la transcription : on garde celle qui donne un sens, marquée {probable} si le choix dépend de la clé.

## Mesure (règle de Daniel)
- Portion : l'ensemble des mots du clair produits par les groupes chiffrés de v834 p. droite + v835 (≥ 300 caractères visés ; le nombre réel est rapporté).
- Taux = mots lus « sûrs » (valeurs de la clé gelée, sens complet dans la phrase) / mots de la portion ; seuil de publication : ≥ 95 % lus par le sens, {probables} et [restitués] comptés à part et justifiés.
- Une seule lecture ; pas de retouche de clé après coup (toute retouche = nouvelle version, portion grillée).

## Résultat structurel déjà acquis (avant mesure, sans clé)
v836-840 : flux continu de 4 chiffres en phase fixe ; dans chaque bloc de 4 le 1er chiffre n'est jamais 0, 3 ou 6 (9 rare), le 4e est surtout pair ; 991 blocs, 569 valeurs distinctes ; ruptures de phase = divergences de transcription. Code à 4 chiffres (≠ code de 1790) ; les essais de substitution homophonique (2 chiffres, demi-blocs) sur un modèle français échouent (contrôle synthétique résolu à 99,9 %). Armfelt l'annonce en suédois en v834 p. gauche (« le chiffre qui suit … V. M. devra se donner la peine de le déchiffrer Elle-même »).
