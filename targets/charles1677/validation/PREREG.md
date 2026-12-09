# PREREG — charles1677 (catalogue Bourdeau 454) — mesure unique
Date : 2026-12-09. Auteur : fil 🔓 (Claude, pour Brice Dudout).
- Portion tenue à l'écart choisie avant tout alignement : ../HOLDOUT-CHOICE.md (sha256 138f5d2a…, horodatage DigiCert 2026-12-09 07:01:53 GMT, holdout.tsr).
- Table construite UNIQUEMENT sur v4.L01–L14 (P1, 287 groupes) par alignement sur la feuille volante (em_align.py, slip_train.txt) :
  key_train.json. slip_train.txt = feuille volante + 2 corrections de formulaire constatées pendant l'entraînement seulement
  (« ac » pour « et » en L01 ; « ac Superioris et Inferioris Lusatiae Dominum Marchiae Sclavonicae » que la feuille omet et que le
  chiffre porte en L13–L14, conforme au titre officiel de Léopold Ier).
- cipher_frozen.tsv = transcription v2 (une seule correction de lecture, L05 158).
- Référence de H : reference_holdout.tsv (texte de la feuille volante, inchangé ; P1tail = suite de la feuille après le dernier
  mot aligné). P8a (185.445) exclu.
- Mesure : measure.py. S = 1 − Levenshtein(déchiffrement, référence)/longueur(référence), sommé sur les segments ;
  groupe inconnu = « ? » ; nul = chaîne vide. Témoins : 200 permutations aléatoires des valeurs de la table (graine 1677).
- Critère : PASS si S ≥ 0,85 ET S ≥ max(témoins) + 0,30. Une seule exécution.
