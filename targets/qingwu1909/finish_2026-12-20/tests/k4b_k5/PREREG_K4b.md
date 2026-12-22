# Pre-registration: held-out test of the untested K4 values against new clear texts (20 Dec 2026)

AI agent Claude Opus 5.5, for Andrew Beling, written before the run; frozen with the script and inputs in `MANIFEST.sha256`.

**Values tested**: K4 (`item10_k4/freeze/K4.tsv`, 41 values from 7142 aligned with item 10), less the 7 values K2 already held (0356 1593 3695 3871 4922 6449 7364) and any code in K1 A/B: the values the stamped test of 11 Dec could not test.

**Held-out text**: the bodies of 7146, 7147, 7151 and 7152 (settled readings, `readings/T<cat>_reading.tsv`), none of which K4 came from.

**Reference**: bigrams of three clear texts not used to build K4: the clear copy of no. 267 (`ref_267.txt`), item 128 (`ref_item128_D.txt`) and item 129 (`ref_item129_D.txt`), the last two in reader D's blind reading of 20 Dec 2026. Items 8 and 10 (the source of K4) are left out. Variants 烟/煙 and 于/於 count as one.

**Measure**: decode with K1 (A/B, 1735 excluded) plus the K4 values; take every adjacent pair with at least one K4 value and both characters decoded; score = share of those pairs found among the reference bigrams.

**Controls**: 1,000 permutations of the K4 characters over the K4 codes; 1,000 random assignments of the K4 characters to codes of the held-out bodies that are in neither K1 nor K4 (seed 20261220).

**Pass mark**: score at least the permutation maximum and at least three times the random-code mean. Fewer than 20 pairs: undecided. A pass supports the tested values as a set, not any single value.
