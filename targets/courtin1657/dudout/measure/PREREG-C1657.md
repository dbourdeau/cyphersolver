# PREREG-C1657 — Courtin → Charles X Gustave, Paris 29 juin 1657 (Riksarkivet R0003500, vues 068-070)

Rédigé le 02/12/2026 par l'agent 🔓 (Opus), AVANT tout décodage de la portion B.

## Objet
Valider sur une portion tenue à l'écart la clé reconstruite par cryptanalyse (pas de paires chiffré/clair dans le volume).

## Fichiers gelés (SHA-256)
- Transcription arbitrée `transcription/T-C1657.txt` : ebe64839445667e203a17e8f69a6ec0dab1ea0d4ecf98c528d4830a63633f1ff
- Portion A (construction de la clé : v068 d. + v069 g. et d., 449 unités) `transcription/PORTION-A-v068-v069.txt` : 184be7881393492c5e364e4bd89dafacc494c5bbc8852f67c767c1d4670a72d3
- **Portion B réservée** (v070 g., 102 unités) `transcription/PORTION-B-v070g-RESERVEE.txt` : 4a82b1419bc11c4548a7cd197fa323a0d92b4b474a3fa23b366a712317a2e825
- Clé construite sur A seule `measure/KEY-A-1657.json` : 3113f2a26b0001487c1a2dbeef5d4253c9898c31c31904cc90ffa4ab15c1357b
- Métrique `tools/measure_final.py` : f4079d2f5787481172019dd3e1af7c62b601c5047a84ac9ab079c267b238c5ad
  (dépend de `tools/measure.py` 0791c935…a244 et `tools/common.py` 6d132…35d0)
- Corpus français `amerongen-berlin-1736/lm/fr_corpus.txt` : fe99b93eba3e434f150e80b8539269886a0dbcef1e77abd5698d7061dc3e6d47

## État de connaissance de B
Les groupes de B ont été transcrits à l'aveugle (passes A et B) et arbitrés ; le clair environnant de v070 a été lu
(pour situer le chiffre). **Aucun groupe de B n'a été décodé**, ni à la main ni par script, avant la mesure.

## Métrique (pas de glose : l'« accord caractères » est impossible ; adaptation déclarée)
- Décodage de B avec KEY-A ; unité absente de la clé → « # » (jamais couverte).
- S1 = couverture lexicale graduée (segmentation optimale ; mots de 2 lettres fréq. ≥ 2000, 3 lettres ≥ 100, ≥ 4 lettres ≥ 5
  dans le corpus, + « a », « y » et les noms Duquesne, Dannemarc(k), Sund, Elbe, Danois(e)).
- S2 = couverture par mots de ≥ 5 lettres (fréq. ≥ 3, + mêmes noms).
- 200 témoins : permutations aléatoires des valeurs de KEY-A entre ses unités, graine 20261202 ; S2 calculé pour chacun.
- **Critère fixé avant : PASS si S1 ≥ 0,85 ET S2 ≥ max(S2 témoins) + 0,30.** Une seule mesure ; portion B grillée ensuite.
- Accord en mots : non applicable (pas de référence).

## Calibration (sur A seulement, portion d'entraînement)
S1 = 0,906 ; S2 = 0,584 contre témoins max 0,304 (moy. 0,112) → marge +0,280 : **la bonne clé échouerait de peu sur A**.
Puissance faible déclarée : un FAIL n'invaliderait pas la clé ; un PASS serait significatif.
