# PREREG-C1632 — single held-out test of key K4 (Casimir → Gustav II Adolf, 1631-1632)
Date: 2026-12-09 (evening), Brice Dudout with Claude (Opus 5.5 agents). Written and timestamped BEFORE any decoding of the held-out letters.

Key: cle/KEY-K4.tsv (polyphonic two-digit table, 23 numbers), built ONLY from the dispatch of 5 March 1632 (R0002222 frames 163-164
bare original, aligned with the glossed Doublet in another cipher, frames 166-168): K1 (aligned equal-length words) → K2 (DP alignment,
learn4.py 2 0.05) → K3 (+38 f, 52 a, 73 r) → K4 (+29 i, 36 t), the last five values read on construction words only.
Calibration on the construction letter (mesure/CALIB-construction.txt): S = 0.914, controls max 0.406.

Held-out portion: transcription/HELDOUT-arbitre.txt = mechanical arbitration of two blind transcriptions (A1/A2, B1/B2, four fresh agents)
of catalogue 5436 (93d-94g), 5392 (178d), 5349 (173d), 5437 (98d-100g), 5348 (150d-151g); frozen in GEL-TRANSCRIPTION.sha256,
DigiCert « Granted » 2026-12-09 18:58:04 GMT. None of these letters was used to build K1-K4.

Metric (mesure/mesure.py): units = enciphered words of >= 3 two-digit groups (codes of 3-4 digits break words); units with a group outside the
key or a '?' are excluded and counted. S = share of eligible units for which at least one polyphonic reading is a word of
mesure/LEXIQUE-fr-de.txt (German 1865 lexicon + French 16th-18th c. corpora + clear text of the construction letter and of the held-out letters).
Controls: 200 keys obtained by permuting the letter sets among the 23 numbers (same polyphonic freedom), seed 20261209.
Criterion: PASS if S >= 0.85 AND S >= max(controls) + 0.30. One run only; the result is reported whatever it is.

Declared deviations:
- The lexicon contains the clear text around the cipher in the held-out letters (context words, not plaintext of the cipher).
- Viktor Kvant's transcriptions of these letters (targets/casimir1631) and the failed casimir1629 decode of 5436 were seen by the coordinating
  agent only (applicability test of the 1629 key); the four transcribers did not see them; K1-K4 were built without them.
- Five values (K3, K4) were added by reading construction words; the 0.92 calibration aim was nearly met (0.914).
