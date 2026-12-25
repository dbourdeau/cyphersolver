# Protocol, lot 5: eight whole despatches never copied before (catalogue 424)

Written on 25 December 2026 by an AI agent (Claude Opus 5.6) for Brice Dudout, before any key was applied to any page below.

## Question
Lots 3 and 4 tested key v8 and key B v4 on short windows of ZbPop 13. Do the same frozen keys decode whole despatches that nobody here had copied? No value is added or changed.
* **Key v8** is Malcolm McBratney's (`targets/zablocki1780/key/v8`), unchanged.
* **Key B v4** (`lot4/key`) completes Malcolm McBratney's key B v3 (`targets/jablonowski1791`), unchanged since lot 4.

## Passages
| Test | Key | Scans | Despatch | Clear copy |
|---|---|---|---|---|
| A34 | v8 | 345-346 | No 34, 18 August 1789 | **already known in clear**, ZbPop 423 scans 188-189 |
| A40 | v8 | 356-357 | No 40, 12 September 1789 | **already known in clear**, 213-214 |
| A41 | v8 | 358-359 | No 41, 15 September 1789 | **already known in clear**, 215-216 |
| A42 | v8 | 360-361 | No 42, 22 September 1789 | **already known in clear**, 220-222 |
| B1 | B v4 | 71-72 | 20 November 1787 | none found |
| B2 | B v4 | 92-94 | 29 January 1788 | none found |
| B3 | B v4 | 143-144 | 5 July 1788 | none found |
| B4 | B v4 | 163-164 | 4 October 1788 | none found |

A: every despatch of Nos 33-47 lying wholly outside the scans excluded in lot 3. B: `tools/draw5.py`, seed 20261226, output in `DRAW5.txt`, one per stratum among whole despatches outside the scans excluded in lot 4 and the scans used in lots 3 and 4.
The limits of the despatches were taken from thumbnails before the draw; B2 was the only candidate of its stratum. The A pages had been copied before the B draw was made; neither choice used any content.
"None found" means what `lot4/NOTES.md` says and no more: ZbPop 13 and 423 looked at scan by scan, 372 and 373 only sampled, 19 and 20 not seen. **A clear copy may well exist.**

## Already seen
An earlier session of ours looked through scans 4-341 on contact sheets and may have matched words by eye. The writer of this protocol saw thumbnails of all the pages and the first two lines of the clear copies. He settled no sign and no word.

## Transcription
Two key-blind AI copyists (A, B) for the cipher, two others (C, D) for the clear copies, same briefs as lot 4. The records are made by `tools/prepare5.py`: a place where the copies differ, or either doubts, is `?`.
All copyists are AI agents of one model family and can share errors, above all on 3 and 5.

## Measurements: one run each, every result reported
1. `tools/holdout/measure.py` on each of the eight: metric lex, 1,000 shuffled keys, seed 20261226. **Pass: score >= 0.06 and >= best control + 0.03** (the line of lots 1-4).
2. A34-A42 against their clear copies: `../tools/scorer_A.py`, S+P strict, headline line, with controls. **Pass: R >= 65 % and rank 1 of 5,001 in all four control runs.**
3. No pass line: the number of groups to which the key gives an S or P value.

## Freeze: local only
The manifest is hashed and committed locally before any key is applied. It is **not** published first: neither pushed nor posted. So `measure.py` runs with `--dry-run`, its results are not held-out evidence by the rule of the repository, and `check.py` does not count them.

## Afterwards
Two readers blind to each other, on decoder output only, one shuffled-key decoy per batch, brief of lot 4. Words read, with and without proper names; the lower reader is the figure of record. `read` needs 0.95, `read in part` 0.80, and the stricter practice of lots 1-4 is kept:
no state above "decoded, not read" unless the words both readers give alike also reach the line. If a reader is stopped, that is reported and he is not replaced. A pieces are never presented as new content.
