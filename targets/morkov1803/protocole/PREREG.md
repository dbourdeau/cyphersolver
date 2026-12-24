# Test plan, Morkov 1803 (catalogue 12211), fixed before any computation

Date: 24 December 2026. Hashed locally only; the hash has not left the machine.

## Question
Do the printed four-figure groups carry the French text printed above them (H-code), or are they filler
written to look like code while the text stood between the rows in invisible ink (H-cover)?
A key can exist only under H-code.

## Already seen before this plan (so exploratory, never counted as confirmation)
- Tatishchev 1805: every third row is bare while the text runs on; bare row 9 (6018 2064 8756 ...) is repeated
  in row 10 with other first figures (8018 4064 2756 ...); the letter speaks of "encre sympathique" and "jus de citron".
- Morkov tail: the run 1357 2468 3579.
- Catalogue note: five recurring groups stand over unrelated words.

## Data
copie1.tsv (second blind copy copie2.tsv: no difference in any figure or word). The printer's stray line
"4080. 5151." (p. 177), repeated at the start of the next row, is dropped from row 7: 621 glossed groups in 75 rows, 81 in the tail.

## Tests (tests.py, seed fixed in the script)
T1. Rows sharing a group: mean trigram Jaccard of their French lines, against 2000 shuffles of the lines over the rows.
    Main version: whole group, gloss of the row only. Side versions: last 3, last 2, first 3, first 2 figures; gloss +/- 1 row.
    Power: 200 artificial homophonic codes of the same French text, tuned to the observed number of repeated pairs,
    with 0 % and 50 % of those pairs due to nulls.
    H-code supported if p < 0.01. Rejected if p > 0.05 and power (p < 0.05) >= 0.95 at 0 % nulls. Otherwise undecided.
T2. Held-out rows: key from pp. 176-178, control on glossed rows of pp. 179-180. Score: mean share of the trigrams
    of a held row found in the key's lines for its groups, normalised by random build rows; 200 shuffles of the held lines.
    Passes if above every shuffle. The key is applied to the 81 tail groups ONLY if T1 supports H-code and T2 passes.
T3. Morkov body only (not looked at): pairs of groups at lag 1-20 that differ in exactly one figure (same place),
    against 2000 shuffles of the group order. More than chance (p < 0.01) speaks for writing by eye from the groups above.
T4. Figures of the distinct four-figure groups of the Morkov body: share with two equal neighbouring figures (27.1 % if even),
    share of zeros in places 2-4 (10 % if even). Descriptive.

## Wording
No reading of the tail will be claimed without T1 and T2. If H-code is rejected the entry is reported as
"probably no cipher text; no key exists to publish", not as solved, since the original was not seen.
