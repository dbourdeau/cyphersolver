# Frozen test: HHStA StK Interiora Chiffrenschlüssel Kt. 14 Fasc. 20, f. 100 (DECODE R1369) with the key on f. 98 (DECODE R1368)

Written 11 Dec 2026 before any decode of the letter with this key (AI agent, Claude Opus 5.5, for Andrew Beling).

**Why this pair.** The letter (f. 100) and the key (f. 98) lie two folios apart in the same Karton. The key sheet's verso is endorsed "Ziffra missa (e) Spira". The letter mixes clear Latin with signs of the same kinds as the key: the digits 1-19, small letters, and graphic signs. Its first sign, ∞, is one of the key's listed nulls. That comparison of the null list was the only contact with the key before this freeze. No letter sign has been converted to plaintext.

**Inputs (hashed in MANIFEST.txt).**
- `key_settled.tsv`: the key, read twice. Reader A was the builder. Reader B was a blind AI helper, who proved he loaded the images by reading the verso endorsement and the folio number 100. The two readings agreed on every cell but two, which were settled on a crop.
- `letter_R1369_settled.txt`: reader B's blind transcription. The builder checked it on the image for lines A1-A2 only. There, three differences were settled for B and one stays doubtful (A1, position 13: h or b). The builder's own letter reading is not independent of B's.
- `decode.py`: the decoder, with its rules in its docstring.
- `measure.py`: the measurement.
- `la_lexicon.json.gz`: the repository's Latin lexicon (`lang/lexicons/la.json.gz`).
- `calibrate.py`, `control_latin.txt`, `calibration.txt`: the calibration.

**Rules fixed now.**
- Nulls are ∩, ++ and ∞, plus the 7-like hooked sign ⊣. Reader B gives the letter's 7-like sign the same token as the table's O sign ⊣. The primary arm reads it as a null. A secondary arm reads it as o (`--o-sign`); that arm is reported but is not the test.
- Any sign carrying two dots or a small circle above is a null (the key note).
- A sign carrying the tilde/apex stroke stands for its letter doubled (the key note).
- These signs are not in the key and print '?': □, χ, ϕ and ·50·.

**Metric.** The share of decoded cipher letters covered by Latin lexicon words of 4 or more letters, in a best segmentation (u/v and i/j merged).
- The null is 1,000 keys with the plaintext values shuffled among the cipher tokens (seeds 0-999).
- Calibration, done without the real key on the letter:
  - shuffled keys on the letter: mean 0.070, 99th percentile 0.124, maximum 0.139;
  - a planted Latin control of the same length: 0.809 with the key, and a maximum of 0.158 with 200 shuffled keys;
  - the same control with 10% token noise: 0.551.

**Pass mark (registered).** The primary arm passes if its score is at least 0.40 and above all 1,000 shuffled keys. Below that, it is a miss and is reported as a miss. The decode is then read as sentences: a pass with no readable Latin is reported as no reading.

**Run.** Once, after the time-stamp:
`python3 -I measure.py key_settled.tsv letter_R1369_settled.txt la_lexicon.json.gz 1000`
