# Catalogue 1773 (Simon Dörffler to Charles XI, 1686-89): numeric table and three failed measures (Brice Dudout, Europe chiffrée)

Riksarkivet SE/RA/2115/I/19/102 (R0003596) and 19/100 (R0003594), Public Domain Mark. Text files only, no images.
Everything here is an **attempt**: three pre-registered measures, all FAILED. No reading is claimed.

## The table
- `table/TABLE-C03.json`: first table, built from the glossed training pages 470, 475, 467, 468 (transcriptions in `training/`) by a Claude Fable 5.2 run; `table/ALIGN.tsv` and `table/UNCERTAINTIES.md` are that run's alignment and its list of doubtful values.
- `table/TABLE-C04.json`: the same table corrected on training evidence only (470, 475, 467, 468, 476), frozen before page 474 was opened; every change and its evidence in `table/TABLE-C04-CHANGES.md` (French).
- System: 14-39 and 40-65 = two a...z sets (28/54 = n); 66-145 = 16 consonants x 5 vowels (ba...zu); 146-231 = words (der, die, und, von, nicht...); 255 and up = names (Bischof 260, König 317, Pohlen 331...).

## The three measures (each pre-registered and frozen by SHA-256 before the held-out page was transcribed)
| step | held-out portion | measure | result | threshold | verdict |
|---|---|---|---|---|---|
| C03 (`c03/`) | 19/102 img. 476 | gloss alignment S | 0.735 vs controls max 0.264 | 0.75 | FAIL |
| C04 (`c04/`) | 19/102 img. 474, two independent cipher passes (144/151 agree), two gloss readings | gloss alignment S | 0.660 vs max 0.250; only 112 scored groups of the 120 required | 0.75, +0.30 | FAIL |
| C05 (`c05/`) | 19/100 img. 277 + 304 (1682), 619 groups | lexicon share W (`c05/run.py`, `c05/LEXICON.txt`) | 0.488 vs max 0.343 | 0.55, +0.25 | FAIL |
| C06 (`c06/`) | none yet: no fresh glossed portion is digitised | clerk's letters (`c06/measure_c06.py`) | not run | 0.70, +0.30 | pre-registered, NOT measured |

Diagnostics written after each verdict (they do not change it): `c03/DIAG-POSTHOC-C03.txt`, `c04/DIAG-POSTHOC-C04.txt`. The gloss is not word for word and runs across the cipher's line ends; word boundaries are unmarked, which defeats a word-lexicon measure. 474, 476 and 277/304 are spent for us. A fair next test needs a fresh portion and a character-level measure.

## Character-level test on fresh pages (Mike German, November 2026)
`german2026/`: TABLE-C04, unchanged, on a new transcription of all 136 coded pages of 19/100-103. It reproduces 71.6% of the clerk's decryption letters on a held-out half against 10.5% for shuffled keys. A separate proposal adds 15 fills and 6 weaker values. No reading is claimed. The three pre-registered measures above stay on record as failed.

**Original key** (PR #742, 24 Nov 2026; recorded 1 Dec 2026): the original key, "Clavis Positiva et Resolutiva mit Resident Dörfler", is held by Riksarkivet in Chifferklaver vol. 3, III:20; Mike German (steps-re) found and transcribed it (https://github.com/steps-re/dorffler-cipher, `data/key_original.json`; reported in PR #742, 24 Nov 2026). Copied with his permission since 2 Dec 2026 (PR #742, comment of 1 Dec 2026; CC BY 4.0, his commit 5916c9a, sha256 c75edf5c...): `original_key/key_original.json`, with `original_key/README.md`. Nulls 1-13, 155 and 349+ (10 is a null, not e), as he reported. His figures rerun here on 2 Dec 2026 (`original_key/evaluation_2026-12-02.txt`): 75.8% on the held-out half with the original key against 73.9% for C04 + fills and 71.6% for C04 (best of 200 shuffled original keys 17.4%). By his report, not checked here: 17 of the 21 blind fills match the original, 3 differ in spelling, 1 is wrong (148 = ation). Next step, not taken (decision by Daniel Bourdeau, 2 Dec 2026): 19/100-103 read with the known key, as a target. See `german2026/README.md`.

## C06 proposal

**C06** (`c06/`, 17 Nov 2026): `c06/TABLE-C06.json` = TABLE-C04 unchanged + Mike German's additions (PR #742: 15 fills, 6 weaker values incl. 210 viel and 226 wur), with its single measure pre-registered in `c06/PREREG-C06.md`. Not measured: every coded page of 19/100-103 is already spent, and the best fresh candidate (Oxenstierna collection, letters from Dörffler 1681-91) is not digitised. See `c06/README.md`. See also `c06/PREREG-C06-CLARIFICATION.md` for the threshold calibration. Since 24 Nov 2026 the original key is known (above): it gives another check of the table and the additions, a key comparison, not the fresh-ciphertext measure C06 pre-registered; what becomes of C06 is open.

## Scripts
`c03/measure.py` (gloss alignment, 200 permuted-value controls), `c04/galign.py`, `c05/run.py` (decode / measure; reads `TABLE.json` and `LEXICON.txt` from `INPUT_DIR`), `tools/` (the EM experiments that preceded the table).
Several protocol files are in French (`TABLE-C04-CHANGES.md`, reconciliation notes); the PREREGs are in English.

Transcriptions: one reader (Claude agents), the C04 cipher in two independent passes. Licence CC BY 4.0. SHA-256 in `SHA256SUMS`.
