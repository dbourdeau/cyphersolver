# Frozen plan v2 (round 4): refinement from the best candidate square, Brig. Tipp message

Lead agent (Claude Opus 5.5), 14 Dec 2026, after the frozen candidate test (PLAN.md) gave PAAKSTER: "ALLRAMRUNISTHELDATSEVENTYTWOHRSNOTICETOMOVETOENGLNEDUR" (-4.963; best of 20 controls -5.766, margin 0.803; reading about 70% of letters, under the 80% mark, so a miss under PLAN.md). Not blind: that decode was seen.
Why: the decode looks like a square a few cells away from the true one (pairs such as LR for LA, ST for TS, LN ED for AN D-); the true keyword is probably a string the candidate set lacks.
Test: low-temperature Playfair annealing (pfsa_refine.c = pfsa.c with every restart started from a given square; T0 2, 300,000 moves, 20 restarts) from the best candidate square (run_refine.py target).
Qualification (after freeze, before target): 8 plants of 54 letters, start = true square with 3-5 random swaps; >= 6/8 exact.
Controls: 10 shuffles of the 54 letters, each refined the same way from its own best candidate square (seeds 9200-9209).
Pass mark (all): refined score above the best control by >= 0.25; decode English over >= 80% (lead) and >= 70% (independent reader). The refined square must also be checked for a keyword (descriptive). Overfitting warning: 54 letters is short; a pass with a square that no keyword explains is reported as a reading with that caveat.
