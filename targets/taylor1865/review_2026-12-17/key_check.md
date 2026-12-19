# The lower 11 April key outside the two-group search

**RALLYTOTHEFRONT is the unique best 15-letter key on all four readings after applying only the definite November E/F checks.** This holds counting either whole groups or their letters. Before those changes, the result depends on the reader and how words are counted. The [two-group winners](followup.md) are unique within that search. They do not exhaust possible competitors.

These are follow-up comparisons of [Andrew Beling's key](../blind_2026-11-15/rally_key/README.md). The proposed reading, earlier experiments and earlier scores were known. The original frozen verification still misses. Here the dictionary is different, includes inflections and admits OCR errors and abbreviations. No manuscript letters or reading grades are certified by a maximum score.

## Search

Use the same [22 groups and dictionary](pairs-plan.md). Take a point per group that decrypts exactly as one dictionary word. In the second comparison give it as many points as its length. No partial credit within a word, no word splits and no reward for a plausible-looking key. Scores here include **all** 22 groups. The pair search previously reported scores for the 20 other groups only.

[global_key.py](global_key.py) searches all possible A–Z keys of length 15 by elimination. For any word in a group the differences between ciphertext and word fix a fragment of the key. Precompute which pairs of these fragments agree on every shared position. To reach a target score a key must have a mutually compatible set of fragments of at least that weight.

1. Take the score of the proposed key as a lower bound. Pick a group. Either leave the group out or take each of its compatible words in turn. Selecting a word rules out incompatible options in all the remaining groups.
2. When even counting every remaining group cannot reach the bound, stop that branch. If the key becomes fully determined, directly check the remaining groups. Group order affects runtime only.
3. Once the bound is met, record the key or partial assignment. Every completion has at least that score. For a maximum, raise the bound if necessary until the surviving assignments are all full keys, then rescore and deduplicate. For the combined comparison expand the partial keys explicitly.

The constructed control recovers HISTORYOFTHEWAR as the only 22/22 and 107/107. The search is exhaustive **within the specified model**. [Raw results](global_key.out) include some competing plaintexts.

## First choices

| Stream | RALLY groups | Highest groups | Keys at highest | RALLY letters | Highest letters | Keys at highest |
|---|---:|---:|---:|---:|---:|---:|
| helper A | 12 | 14 | 1 | 54 | 56 | 2 |
| helper B | 13 | 14 | 5 | 55 | 57 | 2 |
| B1 | 16 | 16 | 1 | 76 | 76 | 1 |
| B2 | 14 | 14 | 80 | 63 | 63 | 1 |

[Combined check](combined.py) and [results](combined.out). For groups, the most any key can gain over RALLY on the two helpers and B2 is 2 + 1 + 0. Thus B1 must reach 13 to tie or beat the sum. Enumerating all 16,201 qualifying keys gives RALKYTOTHEFRONT and RAGEUTOTHEFRONT with 56 each, above RALLYTOTHEFRONT with 55. The first competitor turns B1's RTNNING and TNTIL into RUNNING and UNTIL, but EXACTLY, THETRAINS, TOMORROW and ADDITIONAL become EXADTLY, THETRAIOS, UOMORROW and ADDITIOOAL. Its sole change is K for the second L of RALLY. The second competitor earns points for WARNING and ARTIL.

For letters the largest possible gain elsewhere is four. Only one key reaches 72 or more on B1. RALLYTOTHEFRONT therefore wins uniquely on the summed whole-group letter count, with 248 of 428. These streams share the same manuscript. Summing scores is a sensitivity check, not independent evidence from four telegrams.

## A test using the earlier reader's marks

[ticks.py](ticks.py) uses the [November tile positions](../blind_2026-11-15/rally_key/verification/tick_check/tick_key.tsv) and [reader's decisions](../blind_2026-11-15/rally_key/verification/tick_check/tick_classification.tsv). Take all twelve present or absent calls, without looking up the expected letters in the answer table. Retain each reader's original signs at both unclear positions, 64 and 107, even though the tile reader offered a letter for each. At most five changes per stream. This test was suggested by the raw competitors and their E/F dependence. Only the earlier tile reading was blind. The sites were previously selected with the proposed reading known.

| Stream | E changed to F, one-based | Groups of 22 | Letters of 107 |
|---|---|---:|---:|
| helper A | 12, 16, 34, 76, 81 | 16 | 76 |
| helper B | 12, 16, 34, 76, 81 | 16 | 69 |
| B1 | 34, 76 | 17 | 83 |
| B2 | 34, 76, 81 | 15 | 70 |

[Every one of the eight maxima](ticks.out) is unique and gives RALLYTOTHEFRONT. F at 34 makes RUNNING. E at 64 stays in the input and gives TNTIL. The same key position is shared by both signs, so changing the key to repair UNTIL would now spoil RUNNING. WIVL and CLOQK persist in all four outputs. The key and the disputed letter forms remain separate questions. See [the reading and source](followup.md) and [reproduction instructions](sources.md#additional-checks).
