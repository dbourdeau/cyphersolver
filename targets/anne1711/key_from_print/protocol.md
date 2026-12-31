# anne1711: key from the printed copy. Protocol fixed before any segmentation or count

Input: alignment.tsv as published at origin/main 316dda9fc2d (sha256 in SHA256SUMS). Not changed.
Units: runs 1-61 without 8 and 39 (no printed word); runs 48 and 49 are one unit (one word, "him"). 58 units.
Held out: the 19 units with the smallest sha256("anne1711-holdout-3112:"+run). The other 39 are the training part.
Text of a unit: printed words of alignment.tsv, lower case, letters only, j->i, v->u, spaces removed.
Step 1. Hand segmentation of the training units only: every group gets a string of letters (or "-" null, or "?" not settled). Joined strings must give the text of the unit.
Step 2. Value kept: at least 2 occurrences, all with the same value. Group with 2+ occurrences and different values: contradiction, not kept (majority noted). 1 occurrence: single attestation.
Step 3. Freeze (sha256) the training table, then one measurement on the held-out units.
Measure: groups of the held-out units that have a kept non-null training value. Best placement in the text of the unit (maximum number placed), in order, without overlap; two placed groups with only kept nulls between them must touch; other groups between them may take any number of letters; a first (last) group of the unit must start (end) the text. Agreement = placed / tested. Kept nulls are counted apart and not scored.
Controls: 1000 random permutations of the kept non-null values among their groups (seed 3112), same measure.
Clean key: held-out agreement >= 80% and above all 1000 controls. Otherwise nothing is committed as a key.
Step 4. Only after step 3: segmentation of the held-out units, final table on all 58 units with the rule of step 2, and the same measure on the whole set (circular, reported as such).
No change of threshold, split or training table after the held-out result.
Limit known in advance: the same reader saw the whole alignment before this protocol, so the held-out part is kept out of the table but was not unseen.
