# Protocol: key of rechteren1785 (DECODE R1039) from the period decipherment. Written before any alignment of R1039.

Seen before writing: the R1039 groups, their repeats, the 1785 decipherment (its last sentence was compared by eye with the last groups: 472 451 696: recurs where "cyffer" recurs), the counts of marked groups shared with R2032, R2051 and R2052. No program was run on the R1039 text.
Tuning used only R1036 (true alignment known from the 1765 key), R2051 and R2052.

1. Method: main.py (joint beam search over R1039, R2052, R2032; 8 runs = 2 document orders x 2 priors x 2 directions; cap 1000). Marks: dots of any width = ":", bars of any width = "_"; a group with an unread digit is its own type. The piece of a group = the plurality of the 8 runs; support = its votes.
2. Key rule, per type found in R1039:
   - "attested": at least 2 occurrences (R1039 or siblings, at least one in R1039) take the same value, at least one with 8/8 support, and the concordant occurrences outnumber the others;
   - "probable": the same with best support 6/8 or 7/8;
   - "single attestation": seen once in the three letters, support 8/8 (expected right about 57-81% on R1036);
   - everything else is left open and listed. Occurrences that disagree are listed as contradictions.
   Calibration on R1036 for "attested": 85/86 with, 50/51 without the exact word list.
3. Hold-out (once): in 5 folds chosen by SHA-256, one R1039 occurrence of every type with 2+ occurrences is relabelled as unseen; the piece it gets is compared with the value the other occurrences give. A = all; B = both sides 8/8. Controls: 200 random pairings.
4. C: the three letters aligned apart; do shared groups take the same value? Same controls. (Tests that the letters share a code.)
5. The key is usable if A exceeds all 200 controls and B is at least 60% on at least 10 cases. Otherwise nothing is committed.
6. No rule is loosened after the result. A later editor check may only remove or downgrade a value, never add or upgrade one.

