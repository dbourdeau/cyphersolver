# Frozen plan v2 (after the plan of 06:02 UTC missed): Elphin and Strokestown telegrams, 11 Aug 1921

Written by the lead agent (Claude Opus 5.5) on 14 Dec 2026 after T1 (single keyword layout) and T2 (reciprocal annealing) missed and after an exploratory general-substitution run had been seen (run_exploratory.txt: fragments such as ORDINARY, RETIRE, HAS NO, not a reading; the gen key is far from reciprocal). This plan is therefore not blind to those fragments; it says so.

Why: Archer (BMH WS 819 p. 18) says the police moved from one keyword to a double form with two keywords, the first giving another cipher text and the second the plain text. A product of two reciprocal alphabets is not reciprocal, which fits the exploratory run.

Test D: double.py on the two bodies (letters 4-60 of E1, 4-36 of E2): gen annealing 200 restarts (seed 11), then every pair of dictionary layouts (/usr/share/dict/words) consistent with the frequent letters of the gen key (<= 1 conflict), scored jointly.
Qualification (after freeze, before the target): plants_double.py, 5 plant pairs of 57+33 letters, two random dictionary keywords; at least 4/5 recovered exactly. A failure stops the target run and is reported.
Controls: 10 shuffles of the joint body letters (seeds 3000-3009) through the same double.py pipeline (200 restarts each); best recorded.
Pass mark (all): best (La, Lb) score above the best control by at least 0.25 per letter; decode reads as English over at least 80% of the 90 letters (lead) and 70% (independent reader given only the decode). A miss is reported as a miss; the exploratory fragments are not a reading.
