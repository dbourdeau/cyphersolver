# Held-out test H6, Monterrey's Brussels cipher of 1674: a key from the Spanish letters only (written before key v5 is built)

Written 20 Dec 2026 by an AI agent (Claude Opus 5.5) working for Andrew Beling, continuing the follow-up of the same day.
Local only.

## Why
Key v4 (H5, 0.8464) was trained with the French memorandum of 1 Sep 1674 against its clear f. 166r-v. On the six
Spanish letters that have no clear it read worse than key v3 (546 against 559 strict words): some values moved toward
French (153 ince, 130 comte, 76 et). Key v5 is built from the Spanish letters and Spanish clears only.

## Key v5 (built after this file is stamped)
- Pairs: `key_build/pairs_v4.json` (the nine key v3 pairs, unchanged), plus the H3 held-out (2 Apr 1674, second letter:
  `verification/holdout_v3.txt` without `|` and `?`, against `verification/reference_v3.txt`), plus the 16 Sep 1674 letter
  (the H4/H5 held-out: `verification/holdout_v4.txt` without `?`, against `verification/reference_v4.txt`, i.e. f. 175r
  settled). Nothing from the 23 Sep 1674 letter (either copy, or its clear f. 281r-v), nothing from the 1 Sep memorandum
  or f. 166r-v.
- Procedure: the key v3 procedure unchanged: `scripts/em_align.py` with LMAX 10, SEED `key_build/seed_v2.json`,
  30 iterations; `scripts/key_from_viterbi.py`; each code's majority Viterbi segment is its value (empty = null).
- Frozen as `verification/key_v5.tsv` (code, value) with `key_v5_table.tsv`; the manifest is stamped by FreeTSA (RFC 3161,
  only the manifest's SHA-256 leaves the machine) before the measurement.

## Held-out passage (fixed now)
The 23 Sep 1674 letter, copy 2 (f. 262r-v, viewer images 266 R and 267 L), as transcribed by blind reader R3
(`transcription/raw/0923_266R_R3.tsv`), against its clear of the time on f. 281r-v (images 284 R, 285 L) as settled on
20 Dec (`transcription/settling/0923_clear_f281_settled.tsv`, readers H and X, three places settled on the image),
from line 284R4 ("Respondo a V.E. ...") to the end; the address and dateline lines 284R1-3 are left out. The pair is made
by `scripts/letter_pair.py` exactly as for the training pairs: the cipher letter's own clear passages are dropped from
the cipher and the matching words removed from the clear. No reader dispute is settled (pivot R3 throughout; this can
only lower the score).

## Metric and pass rule (as H1-H5)
Metric `char` (upstream `tools/holdout/measure.py`), **pass = score >= 0.70 and score >= best of 200 shuffled-key
controls + 0.30**, seed 16740923. Measured once. A fail is reported first and kept.

For comparison only (not a test, since key v3 was already scored against f. 281 on 6 Dec with reader H's unsettled
text): key v3 is scored on the same two files after H6 is measured.

## What follows from the result (fixed now)
- If H6 passes, the six Spanish letters with no clear (9 May, 29 Jun, April f. 337, September f. 247, 29 Apr f. 340r,
  May f. 332r) are decoded with key v5 unchanged and re-read by the method of reader W4: start from the key v3 reading,
  change only words whose groups decode differently, mark every word that the key value does not give as a departure.
- The counted reading of the six letters is then the key (v3 or v5) that gives more strict words **over the six letters
  together**, chosen once for all six, not letter by letter. Counts by `reading/W3/count_words.py`.
- If H6 fails, key v5 is not used and the key v3 readings stay counted.
