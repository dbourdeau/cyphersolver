# wachschlager1699/dudout: frozen files, the single measure, the reading

Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, 30 Nov - 2 Dec 2026. Text files only: **no image or
derivative of the Riksarkivet images is in this folder.** Cite "Riksarkivet SE/RA/2115/I/22/109 (R0003743), image 077".

The frozen files are committed byte for byte as hashed, so the pre-registration and the transcription headers stay in
French; this README is the English account. `frozen.sha256` lists them (`shasum -a 256 -c frozen.sha256`: 14 OK).

## Files
- `transcription/T-A.txt`, `T-B.txt`: two blind passes (agents with no table and no hypothesis).
- `transcription/T-W1699.txt` (SHA-256 `b153668b...035a`): reconciled transcription, 48 groups in 4 lines; the three
  disagreements were settled by eye without the table. `PORTION-A-L1.txt` (line 1, not measured) and
  `PORTION-B-L2-L4.txt` (lines 2-4, 40 groups, the held-out portion).
- `measure/PREREG-W1699.md` (SHA-256 `56efce21229ac8d7dc396a062311e7fdcbd7952959ae60219809e7ac3985216b`): the
  pre-registration, written before any decoding of the letter. `PREREG-W1699.md.tsq` / `.tsr`: RFC 3161 query and
  reply from freetsa.org, time **2026-12-01 22:56:21 GMT** (only the hash was sent). Check with
  `openssl ts -reply -in measure/PREREG-W1699.md.tsr -text` (message imprint = the SHA-256 above).
- `measure/LEX-W.txt`: the frozen lexicon (15,222 words). `measure/MEASURE-W1699.txt`: the result of the single run.
- `tools/wmetric.py`, `run_measure.py`: the scorer; `build_lex.py`: builds the lexicon; `calib.py`: the calibration on
  Dörffler's own pages. `build_lex.py` and `calib.py` carry the author's local paths: they are kept unchanged because
  their hashes are in the pre-registration.
- `decryption.txt`: unedited output of the table, group by group. `reading_27feb1699.md`: the reading, word by word,
  with an English translation.

## The key
`../../../research/dudout_dorffler1773/c06/TABLE-C06.json` (SHA-256 `7f6c28908a40...c062f`), unchanged: TABLE-C04
(PR #567) plus Mike German's additions (PR #742), merged in PR #761. It was built on Dörffler's letters of 1686-89 and
never fitted to this letter.

## The measure (one only)
- This letter has no gloss, so the C06 pre-registration in `research/dudout_dorffler1773/c06/PREREG-C06.md`, which
  scores against a clerk's decryption, cannot be used here. The metric chosen instead, and calibrated before any
  decoding, is **lexical cover**: the share of decoded letters covered by words of a frozen period-German word list
  (DTA 1630-1670 from `lang/`, Dörffler's gloss and clear text, the table's word values, names from the clear text of
  images 070-085; nothing from the cipher). A group not in the table counts as 2 uncovered letters.
- Controls: 200 keys permuting the table's values within length classes (1, 2, 3+ letters), seed 20261201.
- Rule, fixed before: **PASS = S >= 0.85 and S >= best control + 0.30.**
- Expected power, written into the pre-registration: on 40 random 40-group stretches of Mike German's transcription of
  19/100-103, the right table passed only 7 times out of 40 (**about 18 %**). A FAIL was therefore the likely outcome
  even with the right table.
- **Result: S = 0.7391; controls max 0.4865, mean 0.3339. FAIL** (below 0.85; margin +0.253 < +0.30). Lines 2-4 are now
  spent.

## Deviations from the protocol, declared
1. Brice Dudout's brief asked for a character-agreement metric, which needs a gloss; there is none, so lexical cover
   was chosen and calibrated before decoding.
2. During calibration on Dörffler's pages, a first set of controls (values permuted over the whole table) was dropped
   because the word values inflated the controls; this was before the pre-registration was written.
3. `tools/holdout/` (freeze.py / measure.py) was not used: the order of events rests on the RFC 3161 stamp of the
   pre-registration, which hashes the table, the transcription, the portions, the lexicon and the scripts.

## What this shows and what it does not
The decode is fluent German with no change to the table, one clause that continues the clear sentence before it. That
is consistent with Dörffler's code being in use at the Warsaw residency in 1699. The pre-registered test did not
confirm it: the passage is too short for the test fixed in advance. Nothing here is claimed as a validated key.
