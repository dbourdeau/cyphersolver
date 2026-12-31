# The 新革密 formula tested on four telegrams, the 革密 rule on one more, and 0005-037 decoded (31 December 2026)

**In one line.** A formula for 新革密, written on 30 December 2026 from the pairs of 0049-007 and left for a later test, gives 172 of 197 whole groups (0.873) on four other telegrams; the published 革密 rule (#5423) gives 149 of 158 (0.943) on 0048-040; and the 新革密 formula turns 0005-037, for which we know no clear text, into a text that a blind judge calls Chinese. Nothing is claimed as read.

## The 新革密 formula

Take the public number *n*, m = n - 1, p = m div 100, t the tens and u the units of m. Digits 1 and 2 are 90 - p; digit 3 is `0864213579` at u (the series of 革密); digit 4 is `2609814735` at t. Example: 軍 is 6511, group 2506. `rule_xingemi.py` does both directions. The formula was used exactly as frozen in `frozen/T17-ADDENDUM-2.md`.

## The two tests

Protocol hashed before the sheets were transcribed (`frozen/PROTOCOLE-2-VOISINES.md`). Two blind copies by separate agents, a third for the differences. Unit: different pairs of group and character in the body, whole group. Bar: 0.85, and the best of 200 shuffles + 0.30. For 新革密, every character that occurs in `../xingemi_007/pairs_007.tsv` is left out.

| code | telegrams | pairs | rule | best shuffle |
|---|---|---|---|---|
| 新革密 | 0048-015, -016, -017, -046 (28 and 29 August 1927) | 197 | **172 (0.873)** | 0.020 |
| 革密 | 0048-040 (26 August 1927) | 158 | **149 (0.943)** | 0.038 |

By telegram for 新革密: 42 of 45, 64 of 70, 20 of 25 (too few to judge), 84 of 98. For 革密, 108 of 114 on characters absent from 0049-062, where the rule was found. The 革密 rule had missed this bar of 0.85 on 003, 060 and 061 (`../NOTES.md`); that result stands. Many misses are one digit away and have the right group elsewhere in the same telegram.

## 0005-037

118-010100-0005-037 is addressed in 新革密 and has no plaintext on the sheet; we found no clear copy. Two copies of its digits, made apart, agree on 246 of 248 body groups, and the formula gives a character for each of the 246.

Protocol (`frozen/PROTOCOLE-3.md`) hashed before anything was decoded: a new judge receives six texts, the real one and five shuffles of its own characters, without knowing which is which. Bar: at least 5 stretches of telegram Chinese, more than in each shuffle, and the verdict "makes Chinese".

| text | stretches | verdict |
|---|---|---|
| real | **18** (12 strong) | makes Chinese |
| five shuffles | 5, 5, 6, 8, 8 (none strong) | does not |

**The bar is passed.** Two of the stretches: 講習所教職員已逃空 (the staff of the training institute have all fled) and 今晚偕王法勤同志赴寧 (tonight I go to Nanjing with comrade Wang Faqin). Some characters are plainly wrong and come back wrong at each place (嫌潼, 教莓局), so either digits or cells of the formula are at fault; none was corrected. The full decoded text is not given here. It is a proposal, not a reading.

## Limits

- Every copy and the judgement are by AI agents (Claude). No person has checked them.
- Before the protocol, two pairs of 新革密 (軍, 令) and one of 革密 (軍) had been checked by eye while cutting the images. The two characters of 新革密 are among those left out of the test.
- The first run on 0048-040 measured nothing: the sheet has 1398, not 1378, for 密, and the program did not find the start of the body. The marker was changed in a hashed addendum (`frozen/ADDENDUM-2.md`), then the measure was run once.
- The decoding program failed on its first run, on a line of the public table with two numbers. It was corrected before any text existed. The judge saw the six texts side by side and noticed that they hold the same characters.
- 0048-014 was left out: digits and brush overlap too much at the size we have.
- The hashes are local, with no outside timestamp.

## Files

`pairs_xingemi.tsv` (214 pairs) and `pairs_040.tsv` (158 pairs) were taken from sheets of 國史館 / Academia Historica, Taipei. They are sorted by group, with the number of places in each telegram and whether the rule agrees; errors are kept. No image and no table of positions is included. `replay.py` recounts the two tests. `frozen/` holds the protocols and outputs, in French; hashes in `SHA256.txt`.
