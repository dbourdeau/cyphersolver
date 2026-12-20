# Pre-registration: held-out test of K5 (20 Dec 2026)

AI agent Claude Opus 5.5, for Andrew Beling; written before the run and frozen in `MANIFEST_K5.sha256`.
K5 (`K5_frozen.tsv`) is every code of 7142 read from the hand collation with item 10 and item 8 (`c7142/`). Tested values:
those not in K1 A/B and not among the 7 values K2 already held (0356 1593 3695 3871 4922 6449 7364). Script `k5_test.py`
is `k4b_test.py` with only the key file changed; held-out bodies, reference texts (267, item 128, item 129; not items 8
and 10), measure, controls (seed 20261220) and pass mark are those of `PREREG_K4b.md`: pass if the score reaches the
permutation maximum and three times the random-code mean; under 20 pairs undecided.
