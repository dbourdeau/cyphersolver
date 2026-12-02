# PREREG — berlin-1699 (Rigsarkivet TKUA Brandenburg-Preussen, unité 260783, 1699 ; envoyé danois v. Ahlefeldt)
Rédigé le 2026-12-02 avant toute lecture du fichier réservé B-G2 par l'orchestrateur.

## Données gelées (transcription/GEL-TRANSCRIPTIONS.sha256)
- A-G1..G4 : nombres seuls (sous-agents Opus, consigne de ne pas lire les gloses — elles restaient visibles sur l'image : écart déclaré).
- B-G1..G4 : couples glose → nombres (autres sous-agents Opus). B-G2 = 26b85b39865a51cc9346f9758eb1e305adb8ba4227095c7a97777f582de695a7.
- Apprentissage : B-G1 (v005-006, v037-040), B-G3 (v096, v157-159, v169-170), B-G4 (v245-250).
- **Réservé : B-G2 (v054-055, v064-065, v119-120, v272)**, choisi avant la transcription (inventaire des vues du brief).

## Clé testée (key/GEL-CLE.sha256)
- K-GLOSS.json d00765a0592140fede53f8bfa3a3185e4ac60be0389d3cc1b70c0945f824e430 (416 entrées, tools/build_key.py 1f9bcf01…, EM de segmentation sur l'apprentissage seulement).

## Mesure UNIQUE (tools/measure.py 2347cb1b…)
- Par ligne de B-G2 : dec = concaténation de K-GLOSS[n] pour les nombres des couples glosés ; glose = concaténation des mots glosés ; normalisation norm() de parse.py (45e62624…).
- S = Σ M / Σ max(len(dec), len(glose)), M = caractères appariés difflib.
- 200 témoins : valeurs de la clé permutées entre entrées, graine 20261202.
- **Critère : S ≥ 0,85 ET S ≥ max(témoins) + 0,30.** Un seul passage ; la portion B-G2 est ensuite grillée.

## Statistique descriptive pré-enregistrée (non décisive)
- Même calcul, une fois, avec la clé S de l'unité 260610 (CLE-S-v2, copie key/CLE-S-v2.copie.tsv b2077a49…, transcrite le 01/12 par le fil tkua-chiffer, indépendante de nos gloses). Repérée le 02/12 en comparant une poignée de valeurs (78, 410, 503, 596, 791, 855) aux rapports des sous-agents d'apprentissage : hypothèse « même table ».

## Écarts connus
- Les nombres de la mesure sont ceux de B-G2 (lus avec les gloses), pas ceux de A-G2 ; A-G2 sert au contrôle de lecture des nombres.
- Confusions de chiffres entre sous-agents (« b » lu 6 au lieu de 8 ; « ʒ » lu 2 ou 3) non corrigées : elles pèsent contre S.
