# e10: can the cipher fit the text with a key of recorded size? (pre-registration)

Written 14 Dec 2026 before `e10_tune.py` exists or is run. Follows e9, which found C7's fitted table (10,800
entries) far larger than any key recorded in this repository. e9 left open that a cheaper setting of the same
cipher might fit as well. This asks that.

## Procedure

C7 (`b7_generators.make_C7`) is re-tuned with b7's tuner unchanged (same 21 fit items, same objective, tuning
seed 101, 150 random trials then 75 refinements, same ranges for the other seven parameters) under a cap on the
table: (73 + round(nomen)) x round(homo) <= CAP, where 73 is the number of letter and letter-pair units. Draws
over the cap are redrawn. Two caps, fixed by e9:

- **K17**: CAP = 1,456, the largest key to 1700 (yard1699).
- **K15**: CAP = 150, just above the largest sign count to 1500 (144, ferdinand1477).

Search seeds 7074 (K17) and 7075 (K15). No warm start (the frozen C7 breaks both caps); the first trial is the
frozen C7 with homo and nomen cut down to meet the cap (homo first, to 6 for K17 and 1 for K15, then nomen).
Then the best parameters are run at seeds 1 to 5 and the fit items counted on each.

## Measures

Fit items matched out of 21 at the tuning seed (C7 unconstrained: 19), the mean over seeds 1 to 5, and which
items are lost.

## Readings, fixed now, per cap

- **Fits at that size:** 17 or more of 21 at the tuning seed and a five-seed mean of 16 or more. Then e9's cost
  argument fails for that cap: the fitted table was larger than it needed to be.
- **Does not fit:** 13 or fewer at the tuning seed. Then, for this cipher shape, a key of recorded size cannot
  produce the text, and the lost items say why.
- **Between:** anything else, reported with numbers.

Limits stated in advance: one cipher shape; 225 trials is a search, not a proof that no setting exists; the fit
items were those C7 was tuned on, so the unconstrained 19 is the favourable baseline. Nothing here tests meaning.
