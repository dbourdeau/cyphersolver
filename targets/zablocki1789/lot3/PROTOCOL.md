# Protocol, lot 3: Zabłocki, Berlin, AGAD Zbiór Popielów 13, scans before 377 (catalogue 424)

Written on 24 December 2026 by an AI agent (Claude Opus 5.6) for Brice Dudout, before any key was applied to any passage below in this
work. No key value is ours: key v8 (`zablocki1780`) and key B v3 (`jablonowski1791`) are Malcolm McBratney's. Both are used unchanged.

## Questions
1. Does key v8 read the despatches of 8 September to 10 October 1789, before our published lot (scans 377-427)?
2. Does key B v3, built on Prince Jabłonowski's despatches of 1791, read Zabłocki's own despatches of 1787, 1788 and June 1789?

## Already seen: not a clean slate
* An earlier session of ours applied the keys, as unverified feasibility trials, to scans 4, 14, 38, 52, 101 (key B v3) and 343 (key v8),
  to ZbPop 423 scan 69 and to a piece in ZbPop 402. It says the result was French on 38 and 343 and mixed on 423/69.
* It also looked at contact sheets of scans 4-341, about 70 of them enlarged, and noted clear words or groups on scans 12-15, 22-23, 36-38, 48, 52,
  54, 65-66, 74, 78-82, 87-88, 115, 150, 264-265, 292, 316, 320, 333-334, 348, 367. Its scan numbers come from contact sheets and may be off by one.
* All these scans are excluded **with a margin of one scan on each side**. We cannot exclude that the earlier session matched a few
  groups in its head on other pages, or that it saw a drawn page on a contact sheet.
* Scans 376-377 are excluded too (No 48, published lot).

## Passages: drawn by scan number only
`tools/draw.py`, seed 20261224, run before this session opened any image of the volume; output in `DRAW.txt`. Windows of two scans, taken in the
drawn order; a window with fewer than 150 cipher groups would have been replaced by the next one (none was).

| Test | Key | Scans | Groups | Content by the headings |
|---|---|---|---|---|
| P1 | v8 | 353-354, 363-364, 373-374 | 1750 | end of No 38, start of No 39 (8 Sept. 1789), end of No 43, end of No 46, start of No 47 (10 Oct. 1789) |
| P2a | B v3 | 57-58 | 427 | end of a despatch; start of 30 June 1787 |
| P2b | B v3 | 108-109 | 466 | end of a despatch; start of 18 March 1788 |
| P2c | B v3 | 189-190 | 610 | 30 December 1788 |
| P2d | B v3 | 300-301 | 592 | end of No 16; start of No 17 (13 June 1789) |

## Clear copies of the time exist: P1 and P2d
**ZbPop 423 holds Warsaw clear copies of these despatches** (heading, number, date, "reçue le ..."): Nos 16 and 17 on scans 120-124, 38 and 39 on
209-212, 43 on 223-224, 46 and 47 on 233-238. This was found on header strips after the cipher had been copied. So P1 and P2d are **already known in clear**, and
the clear copies are the reference. By the headings, the same unit seems to hold the clear copies of the sixteen despatches of our published lots too (Nos 48, 50-64);
this has to be checked and corrected in `NOTES.md` separately.
For P2a-c no clear copy was found: the drawn scans themselves show none, and ZbPop 423 begins on 10 January 1789. Not searched: ZbPop 19 and 20 and the units we do not hold.

## Transcription
* Cipher: two key-blind AI copyists (A, B) per page, same brief. Digits, under-letters and group counts agree on 1719 of 1750 (P1) and 2075 of 2095 (P2) groups with no doubt mark in either.
* Clear: two other AI copyists (C, D) who saw no cipher and reported no word.
* Records are made by script (`tools/prepare.py`), with no judgement: any difference or doubt between A and B is `?` (no value); any word that differs between C and D is `[...]`.
* The writer of this protocol saw header strips (first lines) of the clear copies in ZbPop 423. He settled no sign and no word.
* All copyists are AI agents of one model family and can share errors, above all on 3 and 5.

## Measurements: one run each, no value added or changed
1. `tools/holdout/measure.py` on each of the five passages: metric lex, words of at least 5 letters from at least 2 groups, word list
   `verification/lexicon_1790-93.txt`, 1,000 shuffled keys, seed 20261224. **Pass: score >= 0.06 and >= best control + 0.03.** Same line as lots 1 and 2. For key B it was checked only on the five
   despatches of 1792 already published in `jablonowski1791` (0.083-0.231, best controls 0.033-0.067: `CALIBRATION_LEX_B.txt`).
2. P1 against its clear copies: `tools/scorer_A.py`, S+P strict, headline line, four control runs. **Pass: R >= 65 % and rank 1 of 5,001 in all four.** The clear text covers the
   five whole despatches, the cipher only parts of them; the controls carry the same advantage.
3. P2d against its clear copies: `targets/jablonowski1791/scripts/scorer_B.py`, SP, all lengths. **Pass: R >= 65 % and rank 1 of 5,001 in all four control runs.**

Each passage is reported alone, passed or failed. A passage that fails keeps the state "decoded, not read (test failed)". No pooled figure is a verdict.

## Afterwards
* Readings: two readers blind to each other, on the decoder output, with one shuffled-key decoy per batch. Words sure / probable / not read, counted with proper names and without; a strange word carries `[?]` in the text.
  The lower reader gives the figure of record. `read` needs 0.95 and `read in part` 0.80; otherwise `decoded, not read`.
* P1 and P2d are never presented as new content: the Warsaw cabinet deciphered them.
* If key B v3 fails on a passage, no repaired key is measured on that passage.

## Publication of the freeze
The SHA-256 of `MANIFEST_v1.sha256` is posted on issue #1023 before any key is applied. The measurements are run after that, with the comment's URL.
