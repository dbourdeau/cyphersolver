# PREREG — haye-1705 (Rigsarkivet TKUA Nederlandene 262119 [1705] ; réserve 262118 [1705])
Date : 2026-12-02. Agent Opus (fil 🔓). Écrit AVANT toute mesure sur la portion réservée. Les gloses des pages réservées
n'ont pas été lues par l'agent constructeur (le sous-agent qui les a transcrites a rendu un compte rendu sans contenu).

## Gel
- Manifeste measure/FREEZE.sha256 = 96f928e88089b5e960041611542582c4d0d95a09404dbeefbb7b8fe9cc970129
  (transcriptions aveugles tA/tB/tC, gloses gA/gB/gC, T-TRAIN.txt 659a184c…4821, T-HELDOUT.txt d637be64…5150,
  outils, KEY-TRAIN.json 96b87c18a8b4f3a16398733ea908f835880423034c23e0aebf32e04397008662 (225 entrées), calib.log).
- Pages d'entraînement (measure/TRAIN.txt, unité 262119) : v039 g/d, v120 g/d, v126 g/d, v168 g/d, v242 g/d, v243 g/d
  (239 lignes, 1 461 groupes).
- **Portion réservée = autre unité** : 262118 v182 g/d, v183 g/d, v184 d (v184 g sans chiffre) — 36 lignes, 215 groupes,
  ≈ 520 lettres de glose selon le compte rendu du transcripteur (≥ 300 requis).
- 262116 (1704, 25 vues glosées) : NON utilisée ici ; gardée pour un second test, pré-enregistré séparément.

## Mesure UNIQUE
- `python3 -I tools/measure.py transcription/T-HELDOUT.txt key/KEY-TRAIN.json` (depuis le dossier du cas).
- Statistique S = accord caractères avec les gloses : chaque page réservée est alignée (programmation dynamique monotone,
  tools/align.py, clé figée, groupes non valués libres) sur le texte de ses gloses (a-z, sans accents) ;
  S = 1 − Σ lev(valeur, portion alignée) / Σ max(longueurs), sur les groupes valués. (Même statistique que stoecken-1700.)
- Témoins : 200 clés obtenues en permutant les valeurs de KEY-TRAIN entre ses codes (graine 20261202), même calcul.
- **Critère (fixé avant)** : S ≥ 0,85 ET S ≥ max(témoins) + 0,30 → PASS ; sinon FAIL. Aucune retouche après la mesure ;
  portion grillée.
- Rapportés, non décisifs : S par page, couverture des groupes par la clé.

## Calibration (entraînement seul, measure/calib.log ; 4 pages laissées de côté tour à tour)
v243d 0,834 ; v126g 0,798 ; v168d 0,867 ; v039g 0,740 (moyenne 0,81) ; témoins max 0,36–0,41.
**Puissance modeste** : une clé juste peut manquer 0,85 (gloses décalées, fins de ligne coupées à la reliure, homophones
peu attestés). Le seuil est néanmoins maintenu à 0,85 (consigne).

## Écarts déclarés
- Transcripteur « aveugle » : les gloses sont visibles sur l'image ; consigne de ne pas les lire.
- Transcription canonique = lecture aveugle ; un groupe marqué ?/~ par l'aveugle est remplacé par la lecture de la passe
  gloses quand la ligne a le même nombre de groupes (tools/merge.py ; 130 groupes en entraînement, 14 en réserve).
- Correctif repris de stoecken-1700 : common.py lit `*.txt` (et non `v*.txt`), les fichiers réservés s'appelant hNNN.txt.
- Comparaison avec la clé Stöcken 1700 : faite APRÈS la mesure, sans fusion.
