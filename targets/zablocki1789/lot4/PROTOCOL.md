# Protocol, lot 4: key B completed from Zabłocki's own despatches, tested on pages of 1787-1788 (catalogue 424)

Written on 24 December 2026 by an AI agent (Claude Opus 5.6) for Brice Dudout, before any key was applied to any test passage below.

## Why
In lot 3, Malcolm McBratney's key B v3 (`targets/jablonowski1791`) gave a value to only 337 of 566 groups of a despatch of June 1789 and **failed** the 65 % line (317 of 566, 56.0 %).
What it did give was right (94 %). This lot completes the key and asks whether the completed key decodes other pages.

## The key (v4)
* **It extends Malcolm McBratney's key.** Method, scripts, status rules and 18 training files are his. `em_align_ab.py` and `build_key.py` are used unchanged; run on his files alone they give back his key v3 exactly (560 rows, no difference).
* New training text (`training/pairs_1788-1792.txt`, 175 blocks, 9,080 groups): eight despatches of ZbPop 13 set against their Warsaw clear copies in ZbPop 423 (30 December 1788, 10 January, 7, 14 and 17 February, 16 and 20 June,
  1 August 1789), and his five published pairs of 1792, which were test pieces of v3 and are spent.
* The training despatches were the first ones in the order drawn in `DRAW4.txt`, after the one kept back for T5; 30 December 1788 was added because its cipher was already copied (lot 3, P2c).
  Left out: scans 213-214 (23 January 1789), whose clear copy is not the one of 24 January; and P2d of lot 3, a failed passage on which no repaired key is measured.
* One change of rule, made before any test page was decoded (`tools/audit_v4.py`): the alphabetical audit. As it stood it turned 493 = se (142 of 148 places) into a mere proposal, because the code is alphabetical only roughly.
  A value off the alphabetical run now keeps status S if it meets the S rule and begins with a letter its section allows; 122 rows. Four rows keep their v3 status because their commonest value is the same.
* Result: 1,047 codes; S 453, P 66, T 412, N 116. v3 had S 159, P 59. **519 codes with a value, against 218.** No value was put in from sense alone, and no T value is used in a measurement.

## Test passages: drawn by scan number only
`tools/draw4.py`, seed 20261225, run before this work opened the images. First window of each stratum, no replacement. The strata cover scans 59-187, all between 30 June 1787 and 30 December 1788.

| Test | Scans | Groups | Content by the headings |
|---|---|---|---|
| T1 | 68-69 | 481 | end of the despatch headed 6 November 1787 (scan 67); start of 20 October 1787 |
| T2 | 96-97 | 679 | end of 12 February 1788 (scan 95) |
| T3 | 132-133 | 839 | end of 3 June 1788 (scan 131); start of 10 June 1788 |
| T4 | 166-167 | 585 | end of 21 October 1788 (scan 165) |
| T5 | 227-228 | 969 | 28 February 1789, whole. **Already known in clear**: ZbPop 423 scans 33-34. Kept out of the key |

## Already seen: not a clean slate
* An earlier session of ours had looked through scans 4-341 on contact sheets, applied key B v3 to scans 4, 14, 38, 52, 101, and noted words or groups on others. Those scans are excluded with one scan of margin (list in `DRAW4.txt`).
  Matches made by eye elsewhere cannot be ruled out.
* The writer of this protocol has seen thumbnails of the test scans and their neighbours (to look for clear text: none), and the first lines of the clear copies in ZbPop 423. He settled no sign and no word.
* Nobody has applied any key to T1-T5 in this work. The passages used in lot 3 are not reused.

## Clear copies
All 573 scan headings of ZbPop 423 were looked at. It holds the Berlin despatches from 10 January to 22 December 1789 and, out of order at the end, 30 December 1788 and 6 January 1789. **For T1-T4 no clear copy was found.** Not searched: ZbPop 19 and 20, and units we do not hold.
So T1-T4 have only the lexical test, which does not show how complete a reading is. T5 is there to show that.

## Transcription
Two key-blind AI copyists (A, B), same brief; 3,503 of 3,553 test groups agree with no doubt mark. Any other place is `?`. Two other copyists (C, D) for the clear copies: 4,908 of 4,914 words agree; any other word is left out.
Records are made by script (`tools/prepare4.py`, `tools/final4.py`). All copyists are AI agents of one model family and can share errors, above all on 3 and 5.

## Measurements: one run each, no value added or changed
1. `tools/holdout/measure.py` on each of T1-T5, key v4 (S and P): metric lex, words of at least 5 letters from at least 2 groups, word list `verification/lexicon_1790-93.txt`, 1,000 shuffled keys, seed 20261225.
   **Pass: score >= 0.06 and >= best control + 0.03** (the line of lots 1-3).
2. T5 against its clear copy: `targets/jablonowski1791/scripts/scorer_B.py`, SP, all lengths. **Pass: R >= 65 % and rank 1 of 5,001 in all four control runs.**
3. For comparison, no pass line: key v3 on T5 with the same scorer, and the number of groups to which v3 and v4 give a value on each passage.

Each passage is reported alone, passed or failed, whatever comes out. A passage that fails stays "decoded, not read (test failed)", and no repaired key is measured on it.

## Afterwards
Two readers blind to each other on the decoder output, with one shuffled-key decoy per batch. Words sure / probable / not read, with proper names and without; a strange word carries `[?]` in the text. The lower reader is the figure of record.
`read` needs 0.95, `read in part` 0.80; otherwise `decoded, not read`. T5 is never presented as new content.

## Publication of the freeze
The SHA-256 of `MANIFEST_v1.sha256` is posted on issue #1023 before any key is applied to T1-T5. The measurements are run after that, with the comment's URL.
