# kirchmann1717, final machine steps: protocol (written 20 Dec 2026 by Claude Opus 5.5, kirchmann_final, before any call below is made)

Two tests on the open hand-form places of the second cold check (output/verify_kirchmann2_2026-12-20/NOTES.md). Both
follow settlement rule c (targets/kirchmann1717/freeze/SETTLE_RULE_2026-12-20c.md, FreeTSA 20 Dec 2026 22:30:45 GMT).
This file, the place lists, the tile key and the blind inputs are hashed and the manifest's SHA-256 time-stamped by
FreeTSA before any helper is started. No decode or count is run between the stamp and the helpers' answers.

## Test 1: population test of this clerk's x204 / x264 forms (P159, P164, P167, P174)

Question. The four places are struck groups read `{x204|x264}`: the digit before the final 4 is the clerk's 0 or a 6.
Struck 204 is *e* in key R5075; struck 264 has no value. The second cold check found that the same "bowl with a rising
stroke" is transcribed undisputed as x204 220 times in the rule-c files (233 counted by the checker over all files) and
as x264 3 times, and that side by side they look alike. Does this hand, on these pages, have a 6-before-4 form that can
be told from its 0-before-4 form? If not, no reading of 6 (or of 0) at the four places can be told on this film.

Samples (located on the frames by the lead agent from the transcriptions; `pop/places_located.tsv`; locating is not a
call):
- Z, 16 tiles: every undisputed struck x204 on frames 0086 (0086L, 0086R) and 0087L, the pages of three of the places
  (0-before-4 as both transcribers read it; the key gives *e*).
- S, 9 tiles: every undisputed plain 64 on the same pages (the clerk's 6 before 4; unstruck, two-digit).
- C, 2 tiles: the undisputed x264 of this letter (0085L run 3 group 38, 0087L run 4 group 7); calibration only, scored
  for nothing. (The third, 0081L run 7, is in another paper and is left out.)
- T, 4 tiles: P159 (0086L run 3 group 57), P164 (0086R run 2 group 54), P167 (0086R run 2 group 125), P174 (0088R
  run 2 group 21).

Blind call. One helper agent (Claude Opus 5.5) that has seen no transcription, key, decode, reading, earlier call or
this protocol's sample classes gets the 31 tiles in a shuffled order (seed 20261221) under neutral names B01-B31,
each an enlargement (x3) of 160 x 90 px of the full-resolution frame centred on one group, with an enhanced copy, and
this question for each: "the group at the centre ends in 4; is the digit immediately before that 4 a 0 or a 6?" with
value (0 / 6 / cannot tell), confidence (sure / likely / cannot tell) and the feature it used. It is told nothing of the
classes, the key or the counts. Its answers are written to `pop/blind/CALLS.tsv` and hashed before they are compared.

Pass mark (fixed now). The hand is SEPARABLE on this film only if all three hold:
1. S: at least 7 of the 9 plain 64 are called 6 (sure or likely);
2. Z: at most 1 of the 16 undisputed x204 is called 6 (sure or likely);
3. Z: at least 12 of the 16 are called 0 (sure or likely).
If SEPARABLE, each T place with a sure or likely call is settled to that value under rule c (a blind non-party call,
value within the options); a T place settled as x204 changes its word, and only then is the count rerun. If NOT
SEPARABLE, a 6 cannot be told from a 0 in this hand on this film, and the four places are classed IMAGE-LIMITED whatever
the helper calls them (blocker: a colour image of the original, or a look at it in Dresden).
Known limit, stated before the run: S tiles are unstruck two-digit groups and Z tiles struck three-digit groups, so the
context differs; the test can show the hand NOT separable (0s called 6), but a SEPARABLE result rests partly on context.

## Test 2: third blind call at P067 (0061R run 16 group 31, options {x211|x214|x219})

Earlier calls: settler S1 (rule c) {x211|x214}, cannot tell; second cold check x211, likely (that checker had read the
package, so it is not a blind settler under rule c). One new helper agent (Claude Opus 5.5), not a party, that has
seen no key, decode, reading or earlier call, gets only: frame 0061.jpg, the place's coordinates (about 3337, 2927 in
full-frame pixels; run 16, the 32nd group of the run, after "94"), the options, rule c, and an exemplar sheet
(`p067/EXEMPLARS_0061R_x211_x214_x219.jpg`) of eleven undisputed x211, x214 and x219 of the same page, labelled.
Its call is written to `p067/CALL_P067.tsv` and hashed before comparison.
Decision under rule c, point 4: SETTLED if the call is sure or likely and one of the options. The reading options:
only x219 makes a word read (reading/IMPACT_open_c.tsv); x211 or x214 leaves the word a hole. If unsettled, the place
stays open; with three blind calls it is PERSON-WORTHY only if the ink is present and no two calls agree on a definite
value (rule c, point 5), else IMAGE-LIMITED.

## What is not done
No place is moved toward the sense. No call is changed. A settled place is applied in a new file
(`transcriptions/<page>_d.tsv` is not made unless a word changes); the frozen `_c` files and their manifest stay as stamped.
