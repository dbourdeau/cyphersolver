# Plan: BNE MSS/20212/61/5 (Juan Manuel to Charles V, Rome, 13 Aug 1521), round 2, written 17 Nov 2026 before any helper starts

Written by the AI worker (Claude Opus 5.5) BEFORE any round-2 helper transcribed anything and BEFORE any round-2 decode.

## What the worker has already seen (stated so nothing below is mistaken for a blind test of Kolosova's key)

- Round one's notes, plan, test output, and its **mechanical decode of all three pages** (`diplomatic5_mechanical.txt`,
  printed in full on screen at about 10:58 EST), including every place where `ru` and `pif` occur on f. 16r and round
  one's reading of f. 16r ll. 16 and 26-27 ("dexar passar", "los venecianos dexaren passar los lanzcanetes").
- Round one's four helper transcriptions (G1, G2, H1, H2) and their notes.
- ff. 16v and 17r at full size (cutting the sheet examples and checking crops).
- **Not inspected this round:** the image of f. 16r, apart from a 317-px-wide overlay of the line traces (illegible at
  that size) and an automatic ink check of each f. 16r crop (`scripts/straighten.py`; A14 flagged and given a flat
  band at y = 700, the only manual change).
- So every measure on ff. 16v-17r and on round one's already-read places is a **consistency check, not a test of
  Kolosova's key**. The one test in this round is the held-out test of OUR code-value proposals (below), and even that
  is weakened for `ru` and `pif` because the worker saw their f. 16r contexts in round one's decode (said again in the
  results).

## Images

BNE serves nothing larger than round one's images (checked in Chrome 17 Nov, `sources/raw/juanmanuel1521_round2_2026-11-17/requests.log`):
f. 16r 1059 x 1395, spread 16v-17r 2086 x 1414. Show-through removed on ff. 16r and 16v by registering the mirrored other
side (round-5 scripts `st_register.py`, `st_clean.py` unchanged; correlation after refinement 0.754 for f. 16v, 0.752 for
f. 16r; version "sub", k = 0.553 and 0.505). Lines traced and straightened (`scripts/straighten.py`), 3x, band centre-30
.. centre+24 source px; halves split at the emptiest column near the middle, no overlap (`scripts/helper_lines.py`):
`helper_pack/lines/` (A01-A27 f. 16r, B01-B27 f. 16v, C01-C07 f. 17r; C07 is the short last line "d res"). Helpers get
the cleaned halves and the unprocessed halves.

## Held-out page

Drawn at 11:00:18 EST with `random.Random(20261117).choice(['f16r','f16v'])` -> **f. 16r** (`hidden/holdout_draw.txt`).
f. 17r was not in the draw: 7 lines are too few for the three-place rule. f. 16r stays out of the worker's own
inspection (image, transcriptions, decode) until `hidden/proposals.tsv` and the judging rule below are fixed and hashed.

## Sign sheet and mapping (fixed now)

`helper_pack/sheet/` (45 rows S01-S45, ids in a seeded random order): 37 rows cut from ff. 16v-17r of THIS letter
(selection `hidden/selection_v2.tsv`, cutter `scripts/cut_sheet.py`, boxes from `scripts/segment.py`), 8 rows (S04, S14,
S17, S21, S26, S29, S37, S39) are Kolosova's own p. 158 tiles because no clean example was found on ff. 16v-17r.
Hidden mapping `hidden/sheet_mapping.tsv` (id -> Kolosova's value, unchanged) and `hidden/sheet_ids.tsv` (shape notes),
made by the worker by shape against her p. 158. Departures from round one's tile set, all by shape and stated before any
decode: (a) the g-with-double-hook shape of this hand is mapped to her `s` (K35), not her `q` (K29); (b) three shapes have
NO value: S15 (looped d + b; an element of her markers, p. 166; dropped, it breaks a run but is not a hole), S08 (e-like
loop before a crossed looped d) and S31 (sideways 8 with tail): holes.

## Transcription

Two FRESH blind readers R1 and R2, each split into two fresh agents (R1a/R2a: A01-A27; R1b/R2b: B01-C07), Opus, medium
effort, `helper_pack/INSTRUCTIONS.md`. They see only `helper_pack/` (sheet, lines, instructions). Outputs hashed on
arrival (`HASHES_helpers.txt`).

Alignment (`scripts/align_r2.py`, written before the outputs arrive): per line, tokens normalised (code groups
lower-cased, `k` = `r`, `?` inside a bracket dropped for comparison but kept in the record; `{...}` clear text and `{M}`
kept as single tokens); Levenshtein alignment of R1 and R2. A position where both give the same token is AGREED. Every
maximal run of non-agreed positions (with the agreed tokens on each side as anchors) is a STRETCH.

Third reader: fresh agents R3a (A lines) and R3b (B, C lines), same sheet and instructions; for each stretch they get the
line image, the agreed anchor tokens on each side (ids or bracketed letters only, never a value) and transcribe what
stands between the anchors. Closing rule (`scripts/vote_r2.py`):
1. If R3's stretch equals R1's or R2's stretch token for token, the stretch closes with that reading.
2. Otherwise, if all three have the same number of tokens, each position closes on the majority (2 of 3) of the
   readers who gave a sign there (`?`, `…` and empty answers are not signs).
3. Otherwise the stretch stays open (holes, one per position of the longer of R1/R2).
A blank never closes or deletes a position: if R3 gives nothing for a stretch, it stays open; a stretch closes to
"nothing" only if two readers wrote nothing there AND the third wrote something different (i.e. never on a blank).

## Decode rule (mechanical, Kolosova unchanged)

Sheet id -> `hidden/sheet_mapping.tsv` value; MARK (S15) and `{M}` drop and break the run; NOVALUE ids, `?`, `…`, open
positions = holes. Code group -> Kolosova's list `../juanmanuel1521_2026-11-17/key/ko2_codes.tsv` (unchanged; k = r):
`sure` -> its value (main reading); `doubt` -> shown with its value in brackets but NOT counted as read; not in list ->
hole (shown as the group). A code group followed directly by S06 is read as the value plus plural `s`. Clear text in
braces is not cipher.

## Proposals of ours and the held-out test (one run)

Proposals are fixed in `hidden/proposals.tsv` before the worker looks at any f. 16r transcription or decode:
- P1 `ru` = y (round one's proposal), P2 `pif` = lo, and `pif`+S06 = los (round one's proposal),
- plus any proposal the worker forms from ff. 16v-17r only (code groups not in Kolosova's list, or a reading of her
  doubtful entries), each with the contexts that suggested it.
Held-out places: every CLOSED occurrence of the group on f. 16r, EXCEPT f. 16r ll. 26-27 for P1 and P2 (the lines round
one used to suggest them).
Judging, at each place, from the round-2 f. 16r decode with all OTHER values Kolosova's (sure) only: FIT = with the
proposed value the words on both sides (at least one read word on one side) form a grammatical Spanish sequence; BREAK =
the read neighbours are clear and the value makes the sequence ungrammatical; CANNOT TELL = neighbours not read.
Every place is written to `tests/holdout_places.tsv` with its window before the verdict. **Pass: FIT at 3 or more places
and BREAK at none. Miss: any BREAK, or 3+ judgeable places with fewer than 3 FIT. No result: fewer than 3 judgeable
places.** Proposals that pass are reported as "ours, passed a held-out check"; they are still kept out of the main read
count and counted separately.

## Reading and read share

Diplomatic text with every hole and every departure from the mechanical decode marked; normalised Spanish; English
translation marked as an AI agent's. Word table by hand, per page. Read share the repository's way: cipher words only
(clear text excluded); a word is READ when every letter comes from a closed position decoded by the mapping or from a
Kolosova `sure` code, and the result is the Spanish word itself in context (period spelling allowed, no changed or
supplied letter); a code group counts only where her list gives a `sure` value; words that need one of OUR values are
counted separately ("with ours"); words read only by closing a hole by sense are not read.

## Consistency check (not a test)

Letter trigrams per letter and word share of the new decode (round one's `tests5.py` model and lexicon, unchanged),
reported against round one's figures; agreement before and after the third reader by page.
