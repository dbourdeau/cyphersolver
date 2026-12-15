# b10 pre-registration: b9 with one preference table for every seed

Written 13 Dec 2026 after b9 was scored (results/b9.md), before b10 was run.

b9's edge habit produced the within-line link and its loss at the line break, but the link's size ran from 0.20 to
0.46 bit over seeds because the preference table A was drawn afresh for each seed while kappa was tuned on one
draw. A writer has one set of habits. b10 changes one thing: A is drawn once (`random.Random(4109)`,
`B9_TABLE_SEED=4109`) and used for every seed. Everything else is b9's: S2's machinery and C7's frozen parameters,
kappa tuned at seed 101 on `h7_lb_within` (grid 0.75, 1, 1.25, 1.5, 1.75, 2), gamma on `g_gal_init` (b9's grid),
seeds 1 to 5, the same 23 fit and 24 held-out items, b7's real values and tolerances. The table seed 4109 was
chosen before any run with it and is not varied.

Readings as in b9_PREREG.md (Reached / Cost / Not reached). Known in advance: the forms available to each unit
still differ by seed, so some spread in the link's size will remain. If the tuned item is again reached on fewer
than 3 of 5 seeds, the size of the link is not something this habit fixes, and that is the result.

Run: `B9_TAG=b10 B9_TABLE_SEED=4109 B9_KGRID=0.75,1,1.25,1.5,1.75,2 PYTHONUTF8=1 python b9_run.py`.
