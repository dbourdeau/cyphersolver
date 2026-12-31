# Five telegrams of August 1927 (118-010100-0048-015, -016, -017, -030, -040): not an additive key; two renumberings of the public telegraph code

國史館 / Academia Historica, Taipei. The catalogue gives 龔浩 as sender of -015, -016 and -017 and 何鍵 as sender of -030; it does not name the sender of -040. The addressees are 汪兆銘 (Wang Jingwei) and the Presidium of the Military Commission. The address is in the public Chinese telegraph code. The body is not, and a character is written beside or over each four-digit group.

**In one line.** A repeating key added to the public code, as on 0046-009 of 1943, is ruled out here: **0 of 125 places** on the part held out. The groups agree instead with two rules already known to us, 新革密 on -015, -016 and -017 and 革密 on -030 and -040. The new test of 革密 on -030 **missed its bar**: 48 of 65 pairs (0.738, bar 0.85), against 4 of 65 for the best shuffle.

## What was known before

- The 革密 rule is in `targets/gemi1927` (#5423).
- The 新革密 formula was written on 30 December 2026 from 0049-007. In a separate change of ours (`targets/gemi1927/xingemi_rule`, not in this repository when this was written) it gives 172 of 197 pairs on 0048-015, -016, -017 and -046, and the 革密 rule gives 149 of 158 on 0048-040.
- So for four of the five telegrams the answer was known before this work, and the additive key was expected to fail. It had not been tested.
- 0048-030 had not been copied or measured. Its fair copy, 0048-029, names 革密; that is why 革密 was the rule chosen beforehand.

## Test 1: a repeating key added digit by digit without carry

The key was learned on -015 and -016 (152 places), for each period from 1 to 12; the period was chosen by leaving one place out. The best period, 11, already explained only 5 of the 152 places that way. Bar set beforehand: 0.85, and the best of 200 shuffles of the characters + 0.30.

| held out | places | agree | best shuffle | |
|---|---|---|---|---|
| **-017 and -030 (main test)** | 125 | **0** | 1 | **failed** |
| -040 (second part, hashed addendum) | 265 | **0** | 1 | **failed** |

A repeating key gives a character different groups at different places. Here a character nearly always keeps the same group within a telegram.

## Test 2: the 革密 rule of #5423, unchanged, on 0048-030

| pairs of 0048-030 | pairs | agree | best shuffle | |
|---|---|---|---|---|
| **革密 (chosen beforehand)** | 65 | **48** (0.738) | 4 | **failed: bar 0.85 missed** |
| the same, characters absent from 0049-062, where the rule was found | 35 | 24 | 5 | descriptive |
| 新革密 | 65 | 0 | 0 | descriptive |

The result is far above chance and under the bar. We report it as a failure, not as a confirmation.

## Seen afterwards (exploratory, no bar)

Places of the body, whole groups:

| telegram | date | places | 革密 | 新革密 | most frequent difference from the public code |
|---|---|---|---|---|---|
| -015 | 28 August | 60 | 0 | **58** | 3 places |
| -016 | 28 August | 92 | 0 | **87** | 3 |
| -017 | 29 August | 37 | 0 | **31** | 4 |
| -030 | 28 August | 88 | **71** | 0 | 4 |
| -040 | 26 August | 265 | **257** | 0 | 7 |

- **A fixed shift** of the public code, with or without carry, is ruled out by the last column.
- **A codebook without order** is not needed: both rules are formulas on the public number.
- On -030, 9 of the 17 misses are one digit away. By legible digit, including groups with a hidden digit, 革密 gives 127 of 150, 128 of 149, 118 of 148 and 83 of 90.
- On -030, 千 and 元 have the group of the rule at some places and another group at others. This points to slips in the copy or on the form, but the cause was not settled and nothing was corrected.

**Our reading of this (analysis).** The two codes were in use at the same time: -016 and -030 carry the same date.

## The two rules

n is the public number, m = n - 1, p = m div 100, t the tens and u the units of m; S = `0864213579`.

- **新革密**: digits 1 and 2 are 90 - p; digit 3 is S at u; digit 4 is `2609814735` at t. 軍, 6511, gives 2506.
- **革密**: digits 1 and 2 come from a table of the hundreds (`targets/gemi1927/key.tsv`); digit 3 is S at u; digit 4 is S at t. 軍 gives 5308.

## How the sheets were copied

- **-030**: two AI readers (Claude) copied it separately; a third read again the 69 places where they differed, without seeing the values. Of 192 places, the two copies give the same group at 132 and the same character at 176. Where both give four full digits, they agree at 78 of 80. A place counts when two readings out of three agree. The ink hides a digit in many groups: the body has 179 places, 91 with four settled digits, and 88 enter the measure.
- **-015, -016, -017 and -040**: not copied again. The settled copies of the earlier work were used (two readers and a third), with their hashes.

## Limits

- No person has checked the copies. The readers are one model family and can share an error.
- The numbers were not copied blind to the characters beside them. The catalogue notice stayed visible on the images of -030, and both readers say they saw it.
- Different ways of writing one character were merged before counting.
- The protocol was hashed before 0048-030 was opened (`40f17d2288708e52eabb106bf30fe237744028a9a7b4c791af9671b2c80aa2d0`, a local hash with no outside timestamp). The two views of each page overlap; seven repeated lines were removed under a hashed addendum, after the copies and before the measure.
- The running text is not given, and nothing here claims a reading of these telegrams.

## Files

- `pairs.tsv`: 383 lines sorted by group: group, character, telegram, public numbers, number of places. Misses are kept. The lines of the four telegrams other than -030 come from the earlier copies.
- `replay.py`: recounts the figures that do not need the places. The places are not published, so test 1 is replaced by a looser count: any of the eleven key groups learned fits 2 of the 125 places and 0 of the 265.

The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
