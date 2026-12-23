# Protocol, BNE Mss/8695, royal cipher of 1604-1607 (system N), one held-out measure
Written before PDF 848-849 (letter of 20 January 1605, f. 891, clear leaf f. 892) were opened by this agent. Learning letters: f. 899 and f. 903 (2 June 1605), f. 930 and f. 934 (30 November 1606).
1. key.tsv and score.py are frozen (hashes in FREEZE-1). key.tsv holds values inferred from the regular rows (status grid); they count in the test.
2. The cipher of f. 891 is transcribed first, from a crop without the clear leaf, and hashed. Then the clear leaf is opened and transcribed. No correction of the cipher afterwards.
3. Measure: `score.py N6`, once. Similarity = 1 - Levenshtein/longer length after the normalisation in score.py. Curl and small-o groups are nulls (rule learnt before).
4. PASS if coverage >= 0.90 AND similarity >= 0.80 AND similarity >= best of 200 shuffled keys (seed 20261223) + 0.20. Otherwise FAIL.
Known weakness: the same agent transcribes and tests; the clear leaf is the period decipherment. Another agent saw these pages as thumbnails for the survey note.
