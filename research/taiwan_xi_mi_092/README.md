# 希密 on seven new telegrams of 譚延闓 and 張人傑, October to December 1926: a frozen rule, five tests, two passed

國史館 / Academia Historica, Taipei. Seven telegrams sent, by the catalogue, by 譚延闓 and 張人傑. Four-digit groups with a Chinese character written on or beside them, so the sheets hold both the cipher and its plaintext. On all seven the last two groups before the body are 希密 (1585, 1378 in the public telegraph code; on some sheets part of the digits is hidden).

**In one line.** A rule for the code 希密 was proposed in `research/taiwan_zhang_tan` (#5761) from one telegram and marked untested. Tried here without any change, in five tests fixed beforehand, **it passes two (54 of 60, 68 of 76) and misses the bar of 0.85 in three (54 of 70, 156 of 187, 27 of 32)**. By the protocol it is therefore **not** called stable. The best of 200 shuffles never goes over 0.125, and 25 other rules give 2 characters at most.

## The measures

Protocol hashed before any image was opened. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives. One run per test, all after the last copy was hashed.

| test | item | date | 希密, frozen | best shuffle | verdict | best of 25 other rules |
|---|---|---|---|---|---|---|
| short sheets, one test | 002-090101-00005-023, 002-020100-00026-003, 002-020100-00026-002 | 30/11, 1/12, 22/11/1926 | 54 of 70 (0.771) | 0.071 | **failed** | 1 |
| 092 | 002-090101-00001-092 | 21/11/1926 | 54 of 60 (0.900) | 0.067 | **passed** | 1 |
| 087 | 002-090101-00002-087 | 3/11/1926 | 156 of 187 (0.834) | 0.027 | **failed** | 2 |
| 019 | 002-090101-00005-019 | October 1926 | 68 of 76 (0.895) | 0.066 | **passed** | 0 |
| 020 | 002-020100-00005-020 | 30/10/1926 | 27 of 32 (0.844) | 0.125 | **failed** | 0 |

- Dates are the catalogue's, except 00005-023: the catalogue gives 1926 only, the form has 30/11.
- The rule: take the public number *n*, split *n* - 1 into page, tens and units. Even pages + 1, odd pages - 1; tens 0 to 9 become 5 6 8 7 9 0 1 3 2 4; units 0 to 9 become 1 2 3 4 5 6 7 8 9 0.
- Counted alone, without a verdict: 00005-023 32 of 39, 00026-003 14 of 18, 00026-002 18 of 25.
- Characters that do not occur on 00010-008: short 48 of 62, 092 48 of 54, 087 142 of 172, 019 61 of 69, 020 25 of 30.
- Characters on a public page that 00010-008 does not have: short 23 of 30, 092 20 of 24, 087 68 of 79, 019 26 of 28, 020 13 of 16.
- Table number → character of 希密 from #5761: on 087, 25 of 26 numbers in common have the same character (passed). On the others 11 of 11, 3 of 3, 3 of 3 and 2 of 2, too few for a verdict.
- The 25 other rules, none adjusted: the public code, 師密, 戰密, 東密, 和密 (two forms of its page table), 新和密, 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, a candidate for 中密, and the rules of items 00007-002, -006, -009, -010, -019, -020, -023 and -039.

## A second copy of the two near misses

00005-020 failed by one character and 00002-087 by three. Both were copied again from the images by new readers, under an addendum hashed beforehand: same rule, same cases, same bar, one run each, no third copy. **They were chosen because they had failed; the two sheets that passed were not copied again.** The second copy stands beside the first and does not replace it.

| item | first copy | second copy | misses in both copies | first only | second only |
|---|---|---|---|---|---|
| 002-020100-00005-020 | 27 of 32 (0.844), **failed** | 26 of 32 (0.812), best shuffle 0.125, **failed** | 5 | none | 茲 |
| 002-090101-00002-087 | 156 of 187 (0.834), **failed** | 157 of 188 (0.835), best shuffle 0.021, **failed** | 28 | 先 法 事 | 鬥 政 索 |

- **No verdict changes.** The 25 other rules give 2 characters at most here too.
- The settled copies differ at 1 place of 73 on 00005-020 (0517, 前 then 茲) and at 23 of 333 on 00002-087. Of these 23, 14 differ in digits only, 6 in the character only, 3 in both:
  - digits, first then second copy: 總 41?0, 4120; 夏 1065, 106?; 衢 ?940, 5940; 步 2885, 288?; 除 7050, ?050; 學 ???7, ??7?; 得 1429, 1?29; 入 0202, 0204; 屬 21?6, 215?; 因 087?, 0878; 張 1??8, 1688; 事 6107, 0107; without a character 0703, 0203 and 0303, 0?03;
  - character: 0278 先, 兄; 3064 法, ?; 6632 鄧, ?; 4223 ?, 索; 4224 ?, 票; 8220 ?, 潮;
  - both: 7645 鬪, 7?45 鬥; 4??5 眄, 6??5 ?; 0451 功, ?451 政.
- **Analysis:** 33 of the 36 misses of the first copy come back. They are then mostly on the forms, or in a habit that all our readers share; new readers of the same model family cannot tell the two apart. A person's eye could.

## Why the three tests miss (written after the measures, exploratory)

Over all the bodies, 483 of 566 places agree and 2041 of the 2164 settled digits are the ones the rule gives.

- Of the 83 places that do not agree, 59 have one digit in conflict, 14 have two, 10 have three or four.
- 32 characters agree at one place and miss at another: 夏 is 1065 six times and 1066 once, 百 is 4052 and 4062, 無 is 3491 and 4891, 頃 is 7258 and 1258.
- The digit 2 where the rule has 3 accounts for 10 of the 59.
- Three misses come back: 鄂 6632 three times on 087 (rule 6609), 五 0112 on 087 and on 00026-003 (rule 0113, which 087 also has once), 一 0157 twice on 092 (rule 0151, which four other sheets have).
- Seven numbers stand here on two characters: 6632 鄂 and 鄧, 7985 堂 and 黨, 0278 先 and 兄, 5872 裂 and 裁, 0215 內 and 兵, 0136 亭 and 亦, 0157 一 and 下. Each time the second one is the character the rule gives, and other places carry it. Several of the pairs look alike in handwriting, so part of the misses may be characters wrongly copied. They were left as copied.
- Each of the ten tens digits and of the ten units digits has the value of the rule as its most frequent value, from 28 to 65 times, against 6 at most for any other value.
- **Analysis:** no tens digit and no units digit is contradicted as a whole, and no page rests on more than one contrary character without a fitting one. The misses look like slips of the clerk, of the operator or of our copy, not like another rule.
- **Hypothesis:** the same table served from October to 2 December 1926. The two tests that passed include the October sheet 019, but the protocol asked for all five.

Nothing was corrected from the rule.

## The page table (exploratory)

A page is called confirmed when at least two different characters on it follow the rule and they are the majority of its characters.

- **50 pages confirmed:** 00-07 09 11 13-26 28 30 31 36 39 41-43 45 48 51-53 58-61 63 65-67 70 71 73 74 78. For 27 of them 00010-008 had no fitting pair: 02 04 07 09 11 13 18-21 24 25 28 41-43 48 52 58-60 63 66 67 70 74 78.
- One fitting character only: 12 32 33 35 37 38 40 46 49 50 54 55 57 68 76. Two for and two against: 29.
- Seen, no fitting character: 10 (堂) and 44 (移), one character each.
- Not seen here, of 00 to 78: 08 27 34 47 56 62 64 69 72 75 77.

**The 46 rows of 希密 in the `key.tsv` of #5761.** That file is not changed.

- 16 rows are found again, same number and same character. All 16 are rows that follow the rule.
- Two rows that do not follow it, 5263 聞 and 6080 隊, are met here as 5063 and 7080, the rule's groups.
- 2532, given there to 山 against the rule, stands here on 心, which does not follow the rule either.
- 3872 生 is met here only as 8872 and ?673.
- 25 rows are not met. 7046 電 is met only with its last digit hidden.

## How it was copied

For each lot two AI readers (Claude) copied separately, with no rule, no table, no item number and no sender. A third took the places in dispute without being told the values. A digit or a character needs two copies that agree, otherwise it is `?`.

| sheet | places | same group | same character | digits seen by both, equal | whole groups settled |
|---|---|---|---|---|---|
| 00001-092 | 157 | 101 | 148 | 373 of 378 | 29 |
| 00002-087, p. 2-3 | 199 | 189 | 191 | 717 of 718 | 171 |
| 00002-087, p. 4-5 | 134 | 129 | 131 | 528 of 530 | 130 |
| 00005-019 | 128 | 127 | 124 | 484 of 484 | 122 |
| 00005-023 | 84 | 57 | 84 | 258 of 261 | 38 |
| 00026-003 | 48 | 24 | 47 | 125 of 125 | 18 |
| 00026-002 | 62 | 40 | 62 | 181 of 184 | 28 |
| 00005-020 | 73 | 73 | 71 | 168 of 168 | 42 |
| second copy: 00005-020 | 73 | 73 | 71 | 168 of 168 | 42 |
| second copy: 00002-087, p. 2-3 | 199 | 189 | 193 | 715 of 718 | 167 |
| second copy: 00002-087, p. 4-5 | 134 | 131 | 134 | 531 of 532 | 131 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.
- The character stands on the number or beside it, so the numbers were not copied blind to the characters.
- On the forms written in lines (092, 023, 003, 002) the ink often hides the last digits. A place with three digits settled is an easier case than one with four.
- For the first copy, the working folder given to the readers was named "xi-mi-092" (the code name in Latin letters and an item number), and an archive's pencil number was visible on some sheets. They were told to draw nothing from folder names. For the second copy the folder had a neutral name and the pencil page numbers, stamps and headings were cropped away; a faint modern watermark stayed on the images.
- One third reader of the first copy created an empty file, `arb_x.py`, outside the working folder, against the instructions. It holds nothing, was left where it is, and played no part in the measures.
- The images are screen captures of small size.

## Order of events

The protocol first covered one item. The others were pointed out while the work was going on, and each was added before its images were opened and before any measure:

1. Protocol, for 092, 087 and 019: `13cc47e0a45f7ae4c3b70577fbb14ffcbb0ac8bd3b0024a9a05148c8b4826984`.
2. Addendum 1, adds 00005-023: `a8dab2553060f102bbab06e8bd82bf6d02ab1c795b9ccdfcf86470d60c39952b`.
3. Addendum 2, joins 00005-023, 00026-003 and 00026-002 in one test, and closes the list: `7e90b03e3557fb7c5fb0c119cd88edb83259032f6cd32ece30490e4a61154af2`.
4. Addendum 3, opens the list again for 00005-020 alone, as a fifth test: `471f8e1d8e15e2319f800862c941ba7e7890597874bac34ec2f5496ed3a48d6a`.

5. Addendum 4, after the measures and after the first commit, orders the second copy of 00005-020 and 00002-087: `796c5d9de52e7a0d039bf5d88b1cf485958569558dbda9a6b78049de2f4e6cd3`.

These are local hashes with no outside timestamp. The writer opened some of the images to crop them, after the hash of each item, and saw the catalogue's summaries on the captures. He did not copy anything himself.

## What this does and does not say

- Fact: the pairs were copied from the sheets by AI readers; the counts are those of `replay.py`.
- Fact: two tests of five passed. The rule of 希密 remains below what the protocol asked for.
- Analysis: chance is excluded as an explanation (shuffles), and so are the 25 other rules.
- The messages were readable without this work, since the plaintext stands on the sheets. The running text is not given.
- Prior mention: at commit 99e3e8e4a50 none of the seven item numbers occurs in the repository. 譚延闓 occurs only in other telegrams (`ctcplain1913`, `gongmi1916`, `gemi1927/xiangmi_039`); 張人傑 does not occur. The printed literature was not searched.

## Files

- `pairs.tsv`: the pairs sorted by group within each sheet, at least two digits settled, `?` for a digit not settled. `counted` marks the cases of the measures. Common variant forms are written as one character.
- `key.tsv`: number → character for 希密, whole groups of the body only, 305 rows. **measured** (83 rows): pairs that fit the rule and occur on 092 or 019, the two tests that passed. **exploratory** (222 rows): all the rest, 67 of which do not fit the rule.
- `pairs_second_copy.tsv`: the same for the second copy of 00002-087 and 00005-020. `key.tsv`, the pages and the counts of misses use the first copy only.
- `replay.py`: recounts the figures of 希密, 戰密, 師密, 東密 and the public code, the misses, the pages and the second copy. The other rules are not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rule and the first table of 希密 come from #5761, where they were written on 002-020100-00010-008 alone. 師密 and 東密 come from #5754; 東密 is tried further in #5763 and #5764. The code 俊密 of #5763 was not among the rules tried here. None of these was on the main branch when this was written, and nothing here needs them to run. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
