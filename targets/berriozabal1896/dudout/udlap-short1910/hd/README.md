# Second pass on the large scans: UDLAP folios 1838, 2445, 2822 (1910)

Follow-up of PR #5681, folder `targets/berriozabal1896/dudout/udlap-short1910/`, which is left as it is. There the numbers were copied from screen
captures about 239 pixels wide, and 20 of the 66 groups stayed doubtful. Here they are copied again from the archive's larger images (1214 to 1309 × 1700
pixels). No image is included. The texts are those printed in the UDLAP records; this is not a new reading of the messages.

## Result

The test, the tables, the seed and the criterion are those of #5681. S = groups that agree with the record / groups that have a value in the table. Criterion:
S at least 0.85, and 0.30 above the best of 200 shuffled tables, with at least 12 groups to compare. The addendum (`AVENANT.md`, French) was hashed before the scans were opened.

| Folio | 1896 key: first pass, now | With the 1910 values of #5656, #5666, #5667: first pass, now | Best shuffled, now | Verdict |
|---|---|---|---|---|
| 2822 | 0 of 13, **0 of 15** | 0 of 17, **0 of 18** | 0.40; 0.39 | **not met** |
| 2445 | 0 of 5, **0 of 5** | 0 of 6, **0 of 6** | 0.60; 0.50 | none: too few groups |
| 1838 | 1 of 3, **1 of 3** | 1 of 6, **1 of 6** | 1.00; 0.50 | none: too few groups |

- **2445 and 1838 are still too short to judge.** Better images do not add groups: most of their numbers lie outside the 1896 table.
- **The fifteen 1910 tables on main:** none fits any sheet. The highest S is 0.16 (`hernandez1910` on 2822, 3 of 19), always below the best shuffled table.
- **The sheets against each other:** they share 7, 5 and 5 numbers, and only 59 = e (2445 and 1838) has the same letter twice.

## What the scans changed

- **The two new copies agree on 66 of 66 numbers.** Two doubts are left, both on 1838: 2:3 is 74, overwritten, perhaps 77; 3:7 is 25, blotted, perhaps 26.
- Of the 20 doubtful groups, 15 are confirmed, 4 are corrected and 1 stays doubtful (1838, 3:7). Two groups that were not marked were also wrong.
  All six corrections are on 2822 (`changes.tsv`): 43 to 42, 59 to 56, 13 to 23, 49 to 46, and 53 to 52 twice.
- No extra group is seen in the right margin of 1838.

**The shape of the tables.** In the 1910 tables described on main, a letter has one units digit and three tens digits. Pairs of groups that contradict this, under the best
grouping of the tens:

| Folio | First pass | Now | Lowest of 200 shuffles, now |
|---|---|---|---|
| 2445 | 0 | 0 | 2 |
| 2822 | 12 | **0** | 45 |
| 1838 | 4 | **4** | 8 |

- **2822 (fact):** all 12 contradictions of the first pass were copying errors, among them 43 = r and i. The sheet now fits the shape exactly, with tens 1-2-3, 4-5-6 and 7-8-9.
- **1838 (fact):** the contradictions stay, and the numbers behind them are now clear: 19 = v against 39 and 59 = e, and 79 = m against 99 = n. The sheet is
  far from chance, but it does not fit three rows of three tens. This limits what #5681 supposed.
- **Hypothesis:** each recipient had his own table; the one for Bandala may be built in another way. One sheet of 18 groups cannot settle it.

## Values

`values.tsv` replaces, for use, the one of the first pass: 14 numbers for 2445, 25 for 2822, 14 for 1838. Against the 1896 key and its 1910 values, 1 agrees (1838: 39 = e, now
clear), 24 disagree and 28 have no value there. Every repeated number keeps one letter within its sheet. They do not belong in `key.tsv`, and no gap is filled from the shape.

## Limits

- **Not a blind test.** The texts and the first result were known. The copyists and the arbiter were new agents without the first copies, the records, the keys or the list of doubts. But
  the pencil letters of 1838 and 2822, now easy to read, were in view; they match the record at all 51 places.
- **Order of the steps.** The first freezing script stopped at 1838, because it counted a copyist's note in brackets, "(77)", as a group. `measure.py` then stopped while loading and
  gave no figure, but `values.py` had already listed 2445 and 2822. Those two frozen sheets were not changed afterwards; 1838 was then frozen and the measurement run.
- All readings are by Claude models. No person has checked them against the images.

## Files

`AVENANT.md`, `hashes.txt` as written at the time · `gel/` frozen numbers · `copies/` both copies · `decisions.tsv` third reader · `changes.tsv` · `values.tsv` ·
`clair/`, `pr_values/`, `lib.py`, `power.py`, `measure.py`, `values.py` as in #5681 · `build_gel_1.py`, `build_gel_2.py` the two freezing scripts, for the record (they need our working folder).
`python3 -I -B replay.py` rebuilds `POWER.txt`, `RESULT.txt` and `values.tsv` from the keys of this repository.

Credit: the clerks of 1910 for the pencil letters; UDLAP for the scans and texts; Tarruck Wheeler for the 1896 key; Andrew Beling and the other authors of the 1910 folders for the tables.
