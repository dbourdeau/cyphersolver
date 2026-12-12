# Plan v2, frozen before any decoding run on the target: German cipher message from Kain (Qaen), August 1915

Written 12 Dec 2026 (about 05:30 UTC) by the AI agent (Claude Opus 5.5) before any decoding run on the Kain figures.
This replaces the method of `output/india_nai_2026-12-12/PLAN_kain1915.md` (DigiCert stamp 04:12:56 GMT, 12 Dec 2026),
whose one target run was never spent. The method changed, so this is a new plan with its own stamp. To be hashed
(SHA-256) and time-stamped (RFC 3161, DigiCert, over http) before the qualification runs and the target run.

## Text
- National Archives of India, Foreign and Political Department, Cypher Confidential 1915, File 101/134,
  PR_000004052138, page 68: "figures of a German cypher message sent from Kain telegraph office", forwarded by HBM
  Consul Sistan, telegram 178-C of 13 Aug 1915.
- 68 five-figure groups, 340 digits, as settled in `output/india_nai_2026-12-12/work/transcription_settled.txt` (two
  readers, one blind, settled on enlargements). Typed figures are used; the red-ink corrections (83616 -> 82616?,
  26143 -> 26142) and the doubtful 13231 are not applied in the run; they are reported against the result afterwards.
  Copy used: `work/kain.txt`.

## What was seen before decoding (structure only; no letter was assigned to any symbol)
- Digits at alternate positions are almost all 1, 2 or 3: from digit 50 to the end every even-position digit
  (counted from 0) is 1-3; from digit 5 to 48 the same holds at odd positions. One digit at about position 48-50
  breaks the parity (two equal digits 1,1 at 49-50: probably a doubled digit in transmission). The first group,
  16193, does not fit and is taken as an indicator.
- Read as pairs (1-3 coordinate first) after dropping the first group and one digit at the break: 167 pairs,
  23 distinct, index of coincidence 0.068 (German letters about 0.076). Rows 1-3, columns 1-9: a 3 x 9 grid
  (27 cells) used as a simple substitution is the working hypothesis.
- Why a German party would do this (habit of the time, *imagined* for this party): a 3 x 9 or 3 x 10 checkerboard of
  letters written as row-column figures needs no book, can be drawn from memory with a key word, and passes a
  Persian telegraph office as an ordinary figure telegram. The Hentig-Niedermayer party crossed east Persia toward
  Afghanistan in August 1915 (the link to this message is inference only).

## Hypotheses, in order, each run once on the target
- H1: pairs = cells of a 3 x 9 grid, one letter per cell (simple substitution), plaintext German.
- H2: the same, plaintext French (run only if H1 misses).
Not run (listed as untried): English or Persian plaintext, homophones (two cells for one letter), nulls, a
transposition after the grid, the first group as text.

## Method (scripts in `scripts/`; run with `python3 -E` from that folder; downloads passed as arguments)
- Parse (`pipeline.candidate_parses`): drop the first group; try both orientations, start offset 0 or 1, and at
  most one digit removed anywhere; keep every parse with the fewest digits outside 1-3 in the small slot (a parse
  with no removal wins a tie). Every kept parse is solved; the best score wins.
- Language model (`build_lm.py`): letter 4-grams, log10, floor 0.01/total. German: Project Gutenberg 29336, 34811,
  36693, 53628, 68402, 68403, 71601, 75277, 76382 (downloaded 12 Dec, `sources/raw/persia1915_2026-12-12/`,
  SHA256SUMS) plus 2229, 22367, 6498 (india_nai corpora): 6,310,112 letters. Gutenberg 53662 (Hedin, Ein Volk in
  Waffen, 1915) is held out of the model and used only for plants. French: Gutenberg 17489 (512,933 letters).
- Solver (`polysolve.Solver.solve`): injective map symbol -> letter (more than 26 symbols: extra symbols share E);
  first-improvement hill climbing over all swaps, 30 rounds of 2-4 random swaps from the round best, 40 restarts
  (first from frequency order, the rest random), seed 1. Score = sum of 4-gram log10 probabilities.
- Settings fixed by a development check on two dev plants (both solved) that are not in the qualification set.

## Qualification before the target (positive and negative controls)
- Plants (`run_plants.py`, seed 2026): 12 German texts of 167 letters: the 6 telegram-style texts in `plants.py`
  (written by the agent) and 6 random passages of the held-out Hedin book. Each enciphered with its own random
  3 x 9 grid; half written column-first (to test the orientation finder); a random 5-figure indicator group in
  front; one random digit inserted at a random place; cut to whole 5-figure groups.
- The tool qualifies if at least 10 of the 12 plants come back with at least 90% of letters right (aligned).
- Nulls (`run_target.py`): the same solver, same settings, on 20 random reorderings of the parsed Kain pairs (pair
  frequencies kept, order destroyed), German model. Reported: mean, standard deviation and maximum.
- If the tool fails its plants, it is not run on the target; a second, different idea may be tried and reported as
  such. Settings are not tuned on the qualification plants.

## Pass mark for the target (written before the run)
A hypothesis passes only if all three hold:
1. its best score beats the best of the 20 pair-order shuffles by at least 3 standard deviations of those shuffles;
2. the decrypt, read by me, contains at least 8 distinct real German (or French) words of 4 or more letters in
   sequence, not scattered fragments;
3. a stretch of at least 40 letters reads as connected language.
Anything less is reported as a miss. A miss does not rule out a grid with homophones, nulls or a second stage.
After a pass, a second reader (a helper agent that has not seen my reading) reads the decrypt, and the two
corrections in red ink and the doubtful group are checked against the reading.
