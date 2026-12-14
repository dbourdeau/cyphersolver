# PREREG — stoecken-1700 (Rigsarkivet TKUA Nederlandene 262113 [1699-1700] + 262199 [1702])
Date : 2026-12-02. Agent Opus (fil 🔓). Écrit AVANT toute mesure sur la portion réservée ; les gloses des pages réservées
n'ont pas été lues par l'agent constructeur (seuls les nombres des transcriptions ont été comparés).

## Gel
- Manifeste measure/FREEZE.sha256 = 35e62c72ceef7be302e5ab962baebd544d4408aa07e7e12095a9e2da91c8f283 (transcriptions aveugles, gloses, transcription canonique
  T-STOECKEN.txt 0ab21d0b…7ccf, outils, clé d'entraînement KEY-TRAIN.json 41f9fd44…b5e4, 217 entrées).
- Pages d'entraînement (TRAIN.txt) : 262113 v059g/d, v060g, v088g, v102g, v120g/d, v161d, v189g, v205d, v206g, v299g/d,
  v331g/d ; 262199 v459d, v460g/d, v468g, v497g.
- **Portion réservée** : 262113 v340d, v058d, v101d, v204d ; 262199 v497d, b107d (= image 107), b496d (= image 496).
  (v207g = doublon de v206g, exclu ; v266d = sans glose, à lire, hors mesure.)

## Mesure UNIQUE
- tools/measure.py T-STOECKEN.txt KEY-TRAIN.json.
- Statistique S = « accord caractères » avec les gloses : chaque page réservée est alignée (programmation dynamique monotone,
  tools/align.py, clé figée, groupes non valués libres) sur le texte de ses gloses (lettres a-z, sans accents) ;
  S = 1 − Σ lev(valeur, portion alignée) / Σ max(longueurs), sur les groupes valués.
- Témoins : 200 clés obtenues en permutant les valeurs de KEY-TRAIN entre ses codes (graine 20261202), même calcul.
- **Critère (fixé avant)** : S ≥ 0,85 ET S ≥ max(témoins) + 0,30. Sinon FAIL. Aucune retouche après la mesure ; portion grillée.
- Rapportés, non décisifs : S par page, couverture des groupes par la clé.

## Calibration (entraînement seul, mesure/calib2.log)
Validation croisée en laissant une page de côté : S = 0,57 à 0,94 (moyenne ≈ 0,80) ; témoins max 0,30–0,48.
**Puissance modeste** : la bonne clé dépasse 0,85 sur environ une page sur trois ; l'échec reste probable même si la clé est juste
(gloses décalées, ligne coupée à la reliure, homophones peu attestés).

## Écarts déclarés
- Le sous-agent « aveugle » voyait les gloses sur l'image (impossible de les masquer) ; consigne de ne pas les lire.
- Une métrique par segments (alignement des sous-agents) a été écartée pendant la calibration (S ≈ 0,4–0,7, gloses décalées),
  avant ce PREREG ; un défaut de retour arrière dans align.py corrigé pendant la calibration.
- 1700 → 1702 : clé tirée des seules pages 1700 appliquée aux pages 1702 d'entraînement : 0,789 (témoins max 0,372) → même clé
  (une seule clé), décidé avant ce PREREG.
