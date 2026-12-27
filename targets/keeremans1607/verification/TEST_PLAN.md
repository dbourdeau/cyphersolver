# Test plan, written before the run (25 Dec 2026)
Letter: J.B. Keeremans to the Prince of Orange, The Hague, 15 Dec 1607 (NA 1.01.02 inv. 8307 scans 229-230) and the cipher words of his letter of 23 Jan 1608 (scan 232).
- Key built ONLY from the clerk's interlinear on lines 229.01-229.08 (equal-length word pairs), frozen by sha256 (key_train.tsv).
- Tested on all other lines (229.09-229.23, 230.01-230.09, 232.01-232.03): a test word agrees when every cipher sign's key set contains the clerk's letter at that place.
- Pass bar: at least 85% of test words agree, and every disagreement is explained on the image (a sign the training lines never met, a clerk's misreading, or a writer's slip). Null: the same scoring with the interlinear lines shuffled among lines must stay under 15%.
- Sign normalisation fixed in advance: b = 6 and 9 = g (one sign each on the image); 4 and q kept separate.
