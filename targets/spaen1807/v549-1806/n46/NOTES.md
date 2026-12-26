# N° 46, Van Spaen to the Hague, Vienna, 13 December 1806: the 1807 table reads into it

Nationaal Archief, 2.01.08 inv. 247, views 545-549. https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/247

Status: in progress (decoded in part; the text is known from the period clear copy). Made by a Claude Sonnet 5.6 agent for Brice Dudout, 26 December 2026; no person has checked it. No image is included.

## The document
Cipher of 1,111 marked groups on 545 right, 546 both pages, 547 left and 549 right. The clear copy of the whole dispatch, in French, lies on loose leaves over views 547 right to 549 left (3,226 letters as copied). Nothing here was unread at the time. What is new is the key material: this is the 1807 code already in use in December 1806.

## Results (frozen local hashes, no third-party time stamp)

| test | key | matched / predicted | matched letters | 1,000 permuted tables, mean / max | status |
|---|---|---:|---:|---:|---|
| 1 | 93-entry table of March 1807, unchanged | 237 / 260 | 610 | 249 / 290 | **passed**, as frozen |
| 2 | table of this letter, 547L+549R held out | 83 / 90 | 207 | 79 / 102 | passed, **post hoc** (see below) |
| 3 | table of this letter, 545R held out | 44 / 55 | 126 | 44 / 61 | passed, new portion, amendment frozen before the run |

A match means: the value occurs in the clear within 4% of its length of the expected place, the matches being in order. It is not a token-by-token alignment.

**Test 2 has a history.** The frozen aligner stopped on a numerical underflow. A one-line patch printed a pass (45/59, 100 letters against 81), a second patch a failure (10 predictions). The cause was a defect of the model (`PROTOCOL-AMENDMENT.md`), so neither figure is used. `align2.py` corrects it. Its figure for test 2 comes after those runs and after the portion had been scored; test 3 had not been scored before, though 545R had been training material in the earlier runs.

**Beyond the 1807 table** (`posthoc_new.py`, written after the tests): counting only codes absent from 1807, the held-out portions give 28 of 29 (71 letters, controls at most 46) and 21 of 23 (63 letters, at most 35).

## Table
`table-all.tsv` (the corrected aligner on all 1,111 groups, not itself tested): 158 codes "sure" by a fixed rule (same segment in at least two occurrences and two thirds of them), 418 others as "probable", which should not be used as values. 538 groups carry a sure value. No value was changed by hand. The 50 codes sure both here and in 1807 have the same value: **this is not an independent agreement**, the 1807 values seed the aligner. Test 1 is the independent check of those.

## Limits
One reader for cipher and clear, same agent that ran the tests; no second reading. The agent had seen the opening of the clear copy and a few values of the 1807 table before copying. In the clear, two places follow the margin notes (the cipher's "Autriche"; "contre"). Priority was checked in this repository only.

## Files
`PROTOCOL.md`, `PROTOCOL-AMENDMENT.md`, `FREEZE-1..3.txt`, `cipher.txt`, `clear.txt`; `align.py` and `align-frozen.py` (the frozen script, same content), `align-fix1.py`, `align-fix2.py` and their printed outputs `result-*-run.txt`; `align2.py`, `result2.txt`, `posthoc_new.py`, `posthoc_new.txt`; `table-train-547held.tsv`, `table-train-545held.tsv`, `table-all.tsv`, `segmentation.tsv`, `decoded-1807.txt` (literal output of the 1807 table). Run the scripts from this folder; `align2.py` takes a few minutes.
