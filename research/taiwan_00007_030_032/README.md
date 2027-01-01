# Telegrams 002-090101-00007-030 (24 February 1927) and -032 (April 1927): no known rule fits; a candidate rule for the code 中密

國史館 / Academia Historica, Taipei, volume 002-090101-00007. By the catalogue, -030 is from 楊森 and -032 from 楊樹莊, both to 蔣中正. A character is written on or beside each four-digit group, so the sheets carry both the cipher and its plaintext.

**In one line.** Address and signature are in the public Chinese telegraph code; the bodies are not. **None of the thirteen private rules known to us fits either body: 0 places each.** Afterwards we saw a regular pattern in -032 that accounts for 37 of its 38 body places. It was found on that same sheet and has **not** been tested on another telegram.

## The names of the codes

| | name in the address | numbers on the sheet | register |
|---|---|---|---|
| -030 | 工密 | 1562, 1??? | 工密: agrees |
| -032 | 中密 | 0022, 1375 | 中密: agrees |

These are the public numbers of 工 (1562) and 中 (0022). 密 is 1378 in the public code; on -032 both readers saw 1375. On -030 three of its digits are under the ink.

## The planned test

Rules taken from other telegrams exactly as written there, nothing adjusted, run once. A place counts when the character and at least three digits are settled. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30; fewer than 12 places, no verdict.

| rule | -030 | -032 | |
|---|---|---|---|
| -019 | 0 of 37 | 0 of 40 | **failed** |
| -023 | 0 of 37 | 0 of 40 | **failed** |
| 京密 (-027, -028, -033, -034, -035) | 0 of 37 | 0 of 40 | **failed** |
| 達密 (-031) | 0 of 37 | 0 of 40 | **failed** |
| -039 | 0 of 37 | 0 of 40 | **failed** |
| eight older ones: 革密 新革密 戰密 相密 帷密 集密 平密 參密 | 0 of 37 each | 0 of 40 each | **failed** |
| public code, no key | 5 of 37 | 1 of 40 | **failed** |

- The best shuffle is never above 0.027.
- The rule of -031 had been written down and hashed before -032 was opened. So this was a fair trial for it, and it failed, as the different code name suggested.
- **The program cut the address too short**, because the group of 密 was hidden on -030 and is 1375 on -032. Six places of the address of -030 and two of -032 were counted as body. The six places that fit the public code are all among them. In the true body the public code fits **0 of 31** and **0 of 38**. The verdicts do not change.
- By every digit that can be read, the public code fits 8 of 9 places of the address and 5 of 5 of the signature on -030, 7 of 8 and 6 of 6 on -032. Many of these groups have only one or two legible digits.
- No group is shared, with the same character, between the two bodies or with -019, -023, -027, -028, -031, -033 to -035 or -039.

## A candidate rule for 中密 (-032), found after the measure

Take the public number minus one, and split it into page p, tens t and units u. Let q = p + 26, with tens digit a and units digit b. The group is:

| digits 1-2 | digit 3 | digit 4 |
|---|---|---|
| q | u + b | t + a if p is odd; a - 1 - t if p is even |

Sums are taken without carry. Example: 軍 is 6511, so 6510: p = 65, t = 1, u = 0; q = 91; 0 + 1 = 1; 1 + 9 = 10, written 0: **9110**, as on the sheet.

- It fits 37 of 38 body places (33 of 34 distinct pairs). The one that does not is 矣, copied 6857, for which the rule gives 6851. We left it as copied.
- To see how easily such a pattern could come by chance, we let a program choose the page shift, and for each parity the source, sign, page digit and constant of digits 3 and 4. Leaving out one character at a time and choosing again, it foretells **32 of 33** groups. On 200 shuffles of the characters, chosen again each time, the best is 1.
- **This is not a held-out test.** The family of rules was written after the pattern had been seen on these same pairs.
- Here the third digit comes from the units and the fourth from the tens, and the two shift with the page. In the other telegrams of the volume each digit had a fixed table.
- Pages above 73 are not on the sheet. With q = p + 26 they would pass 99, and we do not know how they were written.
- The rule fits none, or one, of the pairs of the other telegrams listed above. It has been written down and hashed for the next telegram whose address names 中密 (`acc3b2e498f5c2db5286b707e6e89fc396386435f91afde65d660f38ed40455c`).

## What can be seen in 工密 (-030), exploratory

Too few whole groups for a rule. Hints only:

- For public pages 23 to 58, the tens digit t seems to become 10 - t and the units digit u + 1: 14 of 16 pairs, best of 200 shuffles 5.
- Lower and higher pages follow something else, on too few pairs to say what.
- Page numbers go down in runs: 49, 51, 52 are written 64, 62, 61, and 65, 66 are written 86, 85.
- The clerk marked two characters, 悉 and 敬, for exchange. The group beside 悉 (3297) is the one this pattern gives for 敬. Hypothesis: the groups were in the right order and the clerk's characters were not.

## How it was copied

For each telegram two AI readers (Claude) copied the sheet separately, with no table, no rule and no sight of the other copy or the other telegram. A third read the open places again without being told the values. A digit or a character is settled by two readings out of three.

| | places | same group | same character | read again | settled in full |
|---|---|---|---|---|---|
| -030 | 49 | 32 | 47 | 30 | 25 |
| -032 | 52 | 49 | 52 | 7 | 47 |

- **The numbers were not copied blind to the characters.** On -032 the plaintext stands in red beside each body group, and page 1 carries a handwritten summary of the message. The catalogue summary shows on the captures of both items.
- On -030 black brush strokes hide many digits.
- One place of -030 (應) was left out because its character was struck and rewritten. The rule for this was set beforehand.
- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code. They were told not to use it. One reader said he knew the public number of 國, which is in the address.
- The writer of this note has not opened the images. He worked from the copies.

## What was known before

The protocol and programs were hashed before any image was opened (`e779806314df3ec5a6c570e9ef65e43ccf3fb5ee73cb7633982eb787635de1eb`, a local hash with no outside timestamp). The writer knew the senders, dates, approximate lengths and the code names of the register. The rules were first checked against the published counts of the telegrams they come from. Failure was the expected result.

We found no earlier mention of either shelfmark in this repository on 31 December 2026, apart from the notes on -031 and -033 to -035, which name -032 as not examined. The printed literature was not searched. Both messages can be read without this work, since the characters are on the sheets. What is added is the pairs, the failed rules and the candidate rule.

## Files

- `pairs.tsv`: the pairs sorted by group, `?` for what was not settled, variant forms of a character merged. `part` is the corrected division; `measured` marks the places counted in the planned test.
- `replay.py`: recounts the figures, except those of the eight older rules, of the readers and of the comparison with other items.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules for the other telegrams come from separate notes on this volume, which may not be merged yet. No image, no order of the places and no running text is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
