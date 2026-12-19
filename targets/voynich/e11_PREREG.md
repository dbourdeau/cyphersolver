# e11: does the cipher fit the text without its filler words? (pre-registration)

Written 14 Dec 2026 before `e11_tune.py` exists or is run. v_e9 found that of the 6,768 distinct forms a C7 run
writes, 3,960 occur only as nulls. In C7 a null is a form drawn uniformly from the whole table with probability
p_null (fitted: 0.217), written in place of nothing. This asks whether the fit survives without that supply.

## Procedure

C7 re-tuned with b7's tuner unchanged (21 fit items, same objective, tuning seed 101, 150 random trials and 75
refinements, b7's ranges for every other parameter, table size not capped), with p_null constrained:

- **N0**: p_null = 0 (search seed 7078). First trial: frozen C7 with p_null 0.
- **N5**: p_null <= 0.05, drawn uniformly in 0 to 0.05 (search seed 7079). First trial: frozen C7 with p_null 0.05.

Best parameters then run at seeds 1 to 5. For the best N0 and N5 settings and for frozen C7, also reported: the
share of tokens that are nulls and the share of distinct forms that occur only as nulls (from an instrumented run,
seed 1).

## Readings, fixed now, per variant

- **Fits without filler:** 17 or more of 21 at the tuning seed and a five-seed mean of 16 or more. Then the nulls
  were a convenience of the fit, and v_e9's observation carries no weight.
- **Does not fit:** 13 or fewer at the tuning seed. Then this cipher shape reaches the manuscript's statistics
  only by writing a large share of words that stand for nothing.
- **Between:** anything else, with numbers.

Limits stated now: one cipher shape; a 226-trial search; a different null mechanism (nulls from a small fixed set,
as in period keys) is not what C7 has and is not tested. Nothing here shows the manuscript has no content: a text
that is one fifth filler still has four fifths of something.
