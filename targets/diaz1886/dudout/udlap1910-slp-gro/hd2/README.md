# Third pass on larger scans: folios 4976 and 5087

This completes the folder above (PR #5680) and `hd/` (second pass, folios 2790 and 3887). Their files are not changed. Larger scans (about 1200 x 1700 pixels, against 487 x 649) of the two held-out sheets were read again. The points to settle and the count to make were hashed before the scans were opened ([ADDENDUM2.md](ADDENDUM2.md), in French).

**No number changes.** The 26 groups and the three verb marks are those of #5680.

## The two words of 4976
The UDLAP record has *como se pueda creer que lo conmueve Ud. mejor que yo*. The 1886 table gives another text:

> Manéjelo Ud. como se pueda. Creo que lo conoce Ud. mejor que yo.

| on the sheet | larger scan | 1886 table |
|---|---|---|
| 2534 | every digit sure | 1574 *creer* |
| 1 *centavos* | the 1 is "probable to sure"; the word is written out | first person, present: *creo* |
| 2385 | every digit sure, the last one looked at apart | 1425 *conocer* |
| 3 and a sign | the 3 is sure | third person, present: *conoce* |

- **What is confirmed:** the numbers. The last digit of 2385 mattered most: by alphabetical order *conmover* would stand a few numbers lower, at 2384 or less. The scan shows a 5.
- **What is not:** the words. The sheet has no pencil word, and a slip of the cipher clerk cannot be excluded. The corrected text **stays a hypothesis**, now on firmer numbers. By the rule set beforehand, the 1 is noted as not fully sure.

## 5087
The ten numbers are confirmed, every digit sure. A very pale trace stands above 1172, perhaps a small word. It cannot be read.

## Effect on the counts (one run, [result_hd2.txt](result_hd2.txt))
Every figure is the same as before. **The criterion of #5680 is still not met:** 10 of the 11 held-out numbers with a value agree (S = 0.909), the best of 200 shuffled tables has 0.80, and the margin asked was 0.30. This checks the copy. It is not independent evidence: the sheets and the table are the same.

## Signs
The sign after 43 and after 3 on 4976 is the same and is probably a peso sign. On 3887 the second pass read *cs*. The sheets may differ, or the readers may.

## Copies
Two new agents copied both sheets in full, without the earlier copies, the key or the UDLAP text, and without being told which places mattered. Their copies are identical and have no doubtful group. A third agent looked at the places listed in the addendum, on the scans, without the copies. The author of the addendum knew what the table would lead one to expect. All readers are the same model. No person has checked the readings.

The scans are not included.

## Run again
From this folder, with the files of #5680 and of `hd/` in place:

    python3 -I -B ../mesure.py ../../../KEY_FROZEN.tsv groups_hd2.txt ../clear_runs.txt
    python3 -I -B ../steps.py ../hd/pairs_hd.tsv ../../../KEY_FROZEN.tsv ../../../second_pass_2026-12-25/values.tsv

Prepared with Claude agents, for Brice Dudout.
