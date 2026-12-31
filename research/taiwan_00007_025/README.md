# Two telegrams of 柏文蔚 to 蔣中正 (June 1927): the private code 帷密, and a rule frozen beforehand that fits them

國史館 / Academia Historica, Taipei, volume 002-090101-00007.

| item | catalogue | form | words announced | cells copied |
|---|---|---|---|---|
| 002-090101-00007-025 | 柏文蔚 to 蔣中正, 5 June 1927 | five pages, dated 30 May | 439 | 440 |
| 002-090101-00007-026 | same sender, 21 June 1927 | two pages | | 186 |

A clerk wrote one character beside or over each four-digit group, so the forms carry both the cipher and its plaintext. The messages were readable without this work. What is added is the table of pairs and a test of the rule behind it.

**In one line.** The body is not in the public telegraph code (0 of 509 places) and no additive key fits. The two telegrams share one table, and a rule for the code 帷密, frozen on 30 December 2026 from another telegram, gives the whole group for **207 of 234** distinct pairs of -025 and **73 of 83** of -026.

## The rule

N is the public telegraph number of the character; n = N − 1; page p = the first two digits of n.

- q = p + 1 up to page 28, p + 2 from page 29.
- digit 1: tens of q, 0 to 7 → 2 3 9 8 7 6 5 4
- digit 2: units of q
- digit 3: tens of n, 0 to 9 → 1 0 6 7 8 9 2 3 5 4
- digit 4: units of n, 0 to 9 → 4 5 3 2 9 8 7 6 0 1

Example: 之 is 0037, so n = 0036, q = 1, and the group is 2177, as it stands in 17 places of the two bodies.

So this is a private code, but not an arbitrary list: it is the public code with its pages, lines and columns renumbered. The rule had been fitted on telegram 002-090101-00006-082 (李明揚, 23 July 1927), with 72 of 76 characters. The file and its criterion were hashed the day before these two forms were studied (rule: SHA-256 `7d19857881a5bdfb7cad6a9a935e9d33b25dc95ea0883c58de159a093080bfed`; local hashes, no outside timestamp). Nothing in it was changed here. In the address of -026 the group beside the code name is read 1602, the public number of 帷.

## The measures

Bar for all, set beforehand: at least 0.85, and at least the best of 200 random controls + 0.30; no verdict under 12 cases (40 distinct pairs for the frozen rule).

| measure, run once | result | best control | verdict |
|---|---|---|---|
| **frozen rule on -026** (images not opened before the protocol) | **73 / 83** (0.880) | 0.012 | passed |
| frozen rule on -025 (partly seen before) | 207 / 234 (0.885) | 0.021 | passed |
| same number, same character: learned on -025, measured on -026 | 53 / 54 (0.981) | 0.037 | passed |
| same number, same character: pages 2-4 of -025, then 5-6 | 47 / 51 (0.922) | 0.039 | passed |
| additive key without carry, period 1 to 12: -025, then -026 | 4 / 113 (0.035) | 0.009 | **failed** |
| additive key: pages 2-4, then 5-6 | 8 / 118 (0.068) | 0.008 | **failed** |
| page, line and column learned afresh, characters not seen before: -025, then -026 | 34 / 40 (0.850) | 0.049 | passed, exactly at the bar |
| the same, pages 2-4, then 5-6 | 45 / 56 (0.804) | 0.048 | **failed** |

- Overlap, reported before the measures: 39 of the 93 distinct numbers of -026 had appeared in -025; 37 of the 102 of pages 5-6 had appeared in pages 2-4.
- Public code without a key: 0 of 396 and 0 of 113 body places. Address and signature: 13 of the 18 settled groups are public numbers of their character.

**What was known before the protocol.** The writer had opened pages 2 and 3 of -025 and had seen by eye that about twenty groups of page 2 followed the rule. Success on -025 was expected. Pages 4 to 6 of -025 and the whole of -026 had not been opened.

**One departure from the frozen criterion.** It asked for copyists of the numbers who do not see the plaintext. Here the plaintext stands on the same sheet, so this was not possible.

## The table (exploratory)

- 509 settled body places, 304 distinct numbers, 288 distinct characters. 92 numbers come back (297 places, 58% of the settled places); **88 of the 92** always have the same character.
- The four others: 2177 (之 17 times, 不 once), 2116 (不 7, 凡 3, 勿 1), 9531 (日 2, 天 1), 9195 (成, 咸). In each the group fits one of the characters under the rule; the other may be a wrong reading of the brush or a clerk's slip. This was not settled.
- 309 rows (number, character), of which 256 fit the rule.
- Of the 58 places that do not fit, 31 differ by one digit. On -026 the last digit is often half under the ink: 元, for instance, is read 2472 three times where -025 has 2477.
- 銳 (4112) and 冊 (2432) are marked as not fitting in the table and left out of the frozen measure, because the public tables list them under the forms 鋭 and 册. The numbers of those forms do fit.
- On -026, 58 groups were not settled, almost always for the last digit. In 50 of those of the body three digits are settled; 45 of the 50 agree with the rule on these three.

Nothing was corrected by the rule: misses stand in the files as they were copied.

## How it was copied

Two AI readers (Claude) per page, working apart, with no table, no rule and no sight of the other copy; a third read the disputed cells again without being told the values. A value is kept when two of three agree. Different readers took pages 2-4, pages 5-6 and -026.

| | cells | same group | same character | complete groups in both copies, identical | group not settled |
|---|---|---|---|---|---|
| -025, pages 2-4 | 300 | 289 | 290 | 277 of 280 | 17 |
| -025, pages 5-6 | 140 | 131 | 137 | 126 of 126 | 11 |
| -026 | 186 | 144 | 180 | 104 of 115 | 58 |

- No person has checked the copies. The readers are one model family and can share an error.
- The numbers were **not copied blind to the characters**. One reader of -026 said that for a few doubtful groups the same character seen elsewhere had come to mind; this can raise the "same number, same character" figures.
- Some characters were recognised partly from the sense of the sentence. Several at the right edge of pages 4 and 5 are cut by the image.
- Variant forms were brought to one form (眾 and 衆, for instance).

## What this does and does not say

- Fact: the rule was found on one telegram of July 1927 (volume 00006, sender 李明揚) and fits two others of another sender (volume 00007), within the limits above.
- Analysis: the misses look like copying errors on one side or the other, not like a second table. This is a reading of the misses, not a measure.
- Not shown: that the rule holds for characters whose public page has not been met. It gives no group at all from public page 78 on, and one character of -025 (線) falls there.
- Prior mention: at commit 875ba1734f2, neither item number nor the name 柏文蔚 occurs in this repository. We have not searched the literature on the ciphers of the National Revolutionary Army.
- The running text is not given here.

## Files

- `pairs.tsv`: settled pairs, sorted by group, with item, part and number of places.
- `table.tsv`: number → character for the two bodies, with counts, the public number, and the group given by the rule.
- `replay.py`: recounts the figures, except the measures with an additive key and with the rule learned afresh, which need the places. The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

Protocol and programs were hashed before any copying (`7516ee43646041adc878736b8fb942fa429cc78dd13cdf56d25bf582fd0ceceb`, local). No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
