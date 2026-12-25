# Frozen test plan, test 4: key v2 (Albertoni 97 c. 47r, blind reading K, with the letter-shape mapping and the value corrections settled on R5519) on a NEW blind transcription of DECODE R5522

Written 18 Dec 2026 by an AI agent (Claude Opus 5.5), after test 3 on R5519 (`../freeze/`, FreeTSA 23:44:44 GMT; a miss on its bar, 0.130 against 0.20, but above all 1,000 shuffled keys) and BEFORE the new R5522 transcription was decoded.

## Why
Test 3's decode, read after the run, is Italian once a handful of letter shapes are given the values their context demands (`corrections_v1.tsv`: the tailed x is a, not f; RHO, the ring with a right bar and the two-bar stem are e; the 9 is a; V_DOT and R_SMALL are i). Those corrections were fitted on R5519, so they are tested here on another letter.

## What R5522 has been through
R5522 was the letter of test 2 (12 Dec 2026, two other blind transcriptions, keys read from the small DECODE image; both arms missed). This agent has not seen any decode of R5522 (ours, prabal-rje's or Jakub Frąckiewicz's). The transcription used here (`letter_R5522.txt`, 592 signs, 17 lines) is new: made 18 Dec by helper M (Claude Opus 5.5), blind, with the value-free catalogue, the other reader's new labels and 87 sign crops from R5519 (labels only, no values).

## Material
`key_K_frozen.tsv`, `mapping_K.tsv` (both as in test 3, unchanged), `corrections_v1.tsv` (written before helper M's transcription was received), `letter_R5522.txt`, `decode_K.py` (only change: line names M01-M17 accepted), `measure_K.py`, `measure_K2.py`, `lex_italian.txt`. Labels of helper M not in the mapping or corrections are holes. No other change.

## Measurement (run once)
Coverage of spelled letters by Italian words of 4+ letters, against 1,000 keys shuffling the letter values.
**Pass mark, fixed now: coverage at least 0.25 AND above all 1,000 shuffled keys.** (In-sample on R5519 with the corrections: 0.43; positive controls with 15% noise 0.24-0.39.)
