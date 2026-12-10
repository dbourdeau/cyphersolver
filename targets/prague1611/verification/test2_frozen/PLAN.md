# Test 2 plan, rudolf1608 (HHStA Wien, Hausarchiv, Familienakten 2-3): frozen table against the decipherment of the time

Written 9 Dec 2026 by the checking agent (Claude Opus 5.5) before the run. To be hashed (MANIFEST.txt) and time-stamped
(RFC 3161, DigiCert public service; only the SHA-256 of the manifest is sent) before score2.py is run once.

## Why a second test
The test of 28 Nov 2026 scored the frozen table against a 19th-century German word list (0.527 against a mark of 0.55: a miss).
It did not compare the decode with the decipherment written under the cipher in 1611. This test does.

## Disclosure (what was known before this plan)
- The decipherments of letters 2 and 3 were written by the chancery in 1611 and have existed since; letter 2 is printed in
  Hurter 1853 vol. 6 no. CCLIII. This is not a blind decipherment, only a measure of how far a table built from letter 1 alone
  reproduces the period readings of letters 2 and 3.
- Before writing this plan the checking agent had read the 28 Nov mechanical decodes and readings of letters 2 and 3
  (READING_letters2-3.md), Hurter's text of letter 2, and had made its own reading of letter 3's German (ref_letter3_own.txt).
  So the agent could foresee the result roughly. The table, codes and cipher transcription are the files frozen on 28 Nov
  (hashes re-checked 9 Dec: all nine match the 28 Nov manifest); nothing in them is changed here.

## Inputs
- freeze/table_v1.json, freeze/codes_letter1.tsv, arbiter/agreed.txt from output/rudolf1608_2026-11-28 (frozen 28 Nov).
- ref_letter2_hurter.txt: Hurter's printed text of letter 2 as OCR, verbatim (OCR damage left in; it can only lower the score).
- ref_letter3_own.txt: the checking agent's image reading of letter 3's German (struck words removed).
- ref_letter3_helper.txt: the blind helper's reading of the same German (secondary only; no mark).

## Measure
Decode letters 2 and 3 with the frozen parse and decode code (copied unchanged from scripts/score.py). For each letter, M =
share of decoded cipher words of 3 or more letters (every sign with a table value; doubtful signs at their first reading;
code numbers and clear Latin left out) whose folded form is a word of that letter's reference text. Fold = score.py's norm
(lower case, long s, umlauts and accents dropped, v->u, j/y->i) plus collapsing doubled letters. Words are matched as a set
(position-free).

## Controls
- Null 1: 1,000 tables made by shuffling the frozen table's values over its signs (seed 1209), same M on both letters together.
- Null 2 (wrong text): letter 2's decode against letter 3's reference and letter 3's decode against letter 2's, true table.

## Pass rule (combined over letters 2 and 3, primary references)
Pass if combined M >= 0.50 AND above the highest shuffle AND above the wrong-text score. Otherwise a miss, reported as a miss.
Per-letter values and the secondary (blind helper) value are reported without a mark.

## Run
python3 score2.py ../../rudolf1608_2026-11-28/freeze ../../rudolf1608_2026-11-28/arbiter/agreed.txt ref_letter2_hurter.txt ref_letter3_own.txt ref_letter3_helper.txt result.json
(run from this folder, once).
