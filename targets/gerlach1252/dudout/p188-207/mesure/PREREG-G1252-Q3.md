# PREREG — gerlach1252, pp.188-207 de Wellcome MS.309 (pages hors de toute transcription existante)
Date : 2026-12-02. Agent Opus (fil 🔓). Écrit AVANT toute mesure sur la portion réservée ; le lot Q3 n'a PAS été décodé
(seuls son sha256 et son nombre de lignes sont connus de l'agent).

## Gel
- Manifeste mesure/FREEZE.sha256 = 7575b9e741b556f69c5bccee32491199b7c60371ff6cd1762e9d862b403eaefd : clé key_v2 (Kohn 1889, telle que sur main, b4706238…8555, aucune valeur changée),
  transcriptions aveugles Q1 (ee2f7cbc…16a2, pp.188-196), Q2 (26519f2a…16c5, pp.197-201), Q3 (874e1f51…7728, pp.202-207),
  faites par trois sous-agents Opus SANS clé (fiche de libellés SHEET_v2 seule ; paquets gelés FREEZE_packets.sha256
  eab39964…b767 avant transcription), outils tools/*.py, lexique (lectures publiées de Gerlach pp.7-178 sur main et PR #1047,
  + lexique latin lang/lexicons/la.json.gz du dépôt de Daniel, fréquence ≥ 2).
- Entraînement / calibration : Q1 + Q2 seulement (mesure/calib2.log).
- **Portion réservée : lot Q3 = pp.202-207 (scans 0207-0212), environ 150 lignes, très au-delà de 300 caractères.**

## Mesure UNIQUE
- tools/measure.py (refuse une seconde exécution).
- Statistique S (« accord caractères ») : chaque mot décodé par la clé figée est comparé au mot attesté le plus proche du lexique
  (distance de Levenshtein ≤ 2 ; au-delà, mot compté entièrement faux) ; S = 1 − Σ distances / Σ longueurs. Mots contenant #,
  [...], {clair} ou un libellé hors clé exclus.
- Témoins : 200 clés obtenues en permutant la colonne des lettres entre les libellés (graine 20261202), même calcul.
- **Critère (fixé avant)** : S ≥ 0,85 ET S ≥ max(témoins) + 0,30. Sinon FAIL. Aucune retouche après ; portion grillée.
- Rapportés, non décisifs : S par page, accord en mots exacts.

## Calibration (entraînement seul)
Q1 S = 0,893 (témoins 50 max 0,457) ; Q2 S = 0,901 (témoins max 0,344). Pages : 0,82 à 0,96.
Écart découvert à la calibration : pp.199-201 sont en LATIN chiffré (lapis philosophorum) → lexique latin ajouté AVANT ce PREREG
(lexique allemand seul : Q2 0,767). Puissance : bonne ; échec possible si Q3 contient beaucoup de titres ou de signes rares.

## Écarts déclarés
- La clé n'est pas « nouvelle » : clé de Kohn (1889) déjà appliquée par McBratney (#439, #930, #1047) ; la mesure teste qu'elle
  vaut aussi pour ces pages (autre main ? latin) et la qualité de NOTRE transcription aveugle.
- Les transcripteurs n'ont pas zoomé chaque « 4 » (déclaré dans leurs rapports).
