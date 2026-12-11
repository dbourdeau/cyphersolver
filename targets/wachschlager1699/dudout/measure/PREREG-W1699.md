# PREREG-W1699 — Wachschlager au roi, Varsovie 27 février 1699 (Riksarkivet SE/RA/2115/I/22/109, R0003743, vue 077)

Rédigé le 01/12/2026 par le fil 🔓 (agent Opus), AVANT tout décodage de la lettre avec quelque table que ce soit.

## Hypothèse
Le chiffre de la lettre est le nomenclateur-syllabaire numérique de Dörffler (TABLE-C04, dépôt de Daniel, PR #567), déjà reconnu
sur Wachschlager 1700 (R0003744 v083-085, glose d'époque concordante, balayage du 30/11/2026).

## Clé gelée (aucun ajustement)
- `dorffler-1686/c06/TABLE-C06.json` SHA-256 7f6c28908a409508ac706ee4c51d495730ac8dd34e172ed009efd944d26c062f
  (= TABLE-C04 14b38f49… inchangée + ajouts de Mike German, PR #742/#761), appliquée telle quelle. Aucune valeur ajoutée ni modifiée
  avant la mesure. Les groupes absents de la table valent « inconnu » (pénalité 2 lettres non couvertes).

## Transcription gelée
- Deux passes aveugles (sous-agents Opus sans table ni hypothèse) : T-A 4e62da50…, T-B be3ed72d… ; réconciliation visuelle
  `transcription/T-W1699.txt` b153668b9a8ce511920923e4c9de99aca9d4943e4c1f3576be250eb90675035a (48 groupes, 4 lignes).
- Lecture principale de chaque groupe douteux (112, 82, 44) ; alternatives non mesurées.

## Portions
- **A (non mesurée, non utilisée pour ajuster la clé)** : ligne 1, 8 groupes — `PORTION-A-L1.txt` 99058972…
- **B (réservée, mesurée une seule fois)** : lignes 2-4, 40 groupes — `PORTION-B-L2-L4.txt`
  2e4e0fdfd8c71d8563fd54c320ec76dd86586e4f0fa179748e16cf1c17f04d6a
- Aucune portion ne sert à ajuster la clé (clé inchangée) ; A est seulement lue ensuite.

## Métrique (pas de glose sur cette lettre : couverture lexicale)
- `tools/wmetric.py` 23f76d30977420f366052f255bee66649a04e08ed0af24775ed64f3f8fd4edf7 ; `tools/run_measure.py` 7683b3efbeb3a127816405f23f8edde660650b813577bab5ff0b363cd84b0808.
- S = part des lettres du décodage (normalisation early : minuscules, sans accents, j→i, v→u) couvertes par des mots du lexique
  (segmentation DP maximale ; groupe inconnu = 2 lettres non couvertes).
- Lexique `measure/LEX-W.txt` af28b0185014610a5e1fd588455166b59e8a015291fc0d17903d635f71ea1beb (15 222 mots) construit par
  `tools/build_lex.py` a02dc75d… (freq ≥ 20, longueur ≥ 4) : DTA 1630-1670 (lang/ de cyphersolver), glose et clair de Dörffler
  19/100-103 (transcription M. German), LEXICON C05, mots-valeurs de la table, noms propres lus dans le clair des vues 070-085
  (aucun mot tiré de la partie chiffrée), + 73 mots-outils courts fixés (und, der, die, … an, in, zu …), liste ajoutée en fin de fichier après le filtre longueur ≥ 4.
- Témoins : 200 clés, permutation aléatoire des valeurs de la table **à l'intérieur de chaque classe de longueur** (1, 2, ≥ 3 lettres),
  graine 20261201.

## Critère (fixé par le brief de Brice, avant calcul)
**PASS = S ≥ 0,85 ET S ≥ max(témoins) + 0,30.** Accord en mots non décisif. Une seule mesure ; la portion B est grillée ensuite.

## Puissance attendue (calibration sur Dörffler 19/100-103, matériel distinct, `tools/calib.py` 1d00bddc…)
Avec la bonne table (C06) sur 40 tronçons de 40 groupes de la transcription de M. German : S moyen 0,82, max témoins moyen 0,61 ;
PASS dans 7/40 tronçons seulement (~18 %). Un FAIL est donc probable même si la table est juste : la portion est très courte
et la marge +0,30 est sévère pour une métrique sans glose. Un FAIL ne réfutera pas l'hypothèse ; un PASS la confirmera.

## Horodatage
Hash SHA-256 de ce fichier envoyé seul à freetsa.org (RFC 3161) avant la mesure ; réponse `measure/PREREG-W1699.md.tsr`.
