# Three telegrams of 薛岳, November 1926 to February 1927 (002-020100-00010-003, -051, -089): the rule of 東密 holds on two, the third is in the public code

國史館 / Academia Historica, Taipei, volume 002-020100-00010 (series 革命文獻). The catalogue gives 薛岳 as sender. The forms carry four-digit groups with a Chinese character written on or beside each one, so the sheets hold both the cipher and its plaintext.

**In one line.** The renumbering rule written for the telegrams of another general, 王俊 (code 東密), was applied without any change. It foretells **41 of 43** characters of -003 and **72 of 80** of -051. On -089 it gives 0 of 68; that telegram is in the public telegraph code (62 of 68).

| item | catalogue date, from | name before 密 | rule of 東密, frozen | public code | best of 200 shuffles, for the rule that passes |
|---|---|---|---|---|---|
| -003 | 22 Nov 1926, 貴溪 | copied 萬, doubtful (see below) | **41 of 43** (0.953), passed | 0 of 43 | 0.093 |
| -051 | 10 Jan 1927, 蘭溪 | 高 | **72 of 80** (0.900), passed | 0 of 80 | 0.050 |
| -089 | 18 Feb 1927, 杭州 | none on the sheet | 0 of 68, failed | **62 of 68** (0.912), passed | 0.059 |

Bar for every test: at least 0.85, and at least the best shuffle + 0.30; under 12 characters, no verdict. A place counts when its character and at least three digits are settled, and a character counts once per telegram. The shuffles exchange the public numbers among the characters.

## The rule

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

| part | becomes |
|---|---|
| page 00-09, 10-19, 20-29, 30-39 | 41-50, 40-31, 21-30, 60-51 |
| page 40-49, 50-59, 60-69, 70-79 | 61-70, 80-71, 81-90, 99-90 |
| tens 0 to 9 | 0 9 7 5 3 2 4 6 8 1 |
| units 0 to 9 | 6 8 5 3 9 1 4 0 2 7 |

Example: 軍 is 6511, so 6510: page 65 gives 86, tens 1 gives 9, units 0 gives 6: **8696**.

It is the rule given in #5700 and in the study of seven telegrams of 王俊 (`research/taiwan_00002_wangjun/`, commit c54d69b58d3, a separate contribution). Nothing was fitted here.

## Other measures

| | agree | best shuffle | |
|---|---|---|---|
| rule of 東密 on the characters of -051 that are not on -003 | **55 of 62** (0.887) | 0.048 | passed |
| tables learned on -003 alone, new characters of -051 | **19 of 21** (0.905) | 0.053 | passed |
| same character, same number, -003 to -051 | 10 of 11 | 0.250 | too few, no verdict |
| same character, same number, -003 and -051 to -089 | 0 of 22 | 0.045 | failed |
| tables learned on -003 and -051, new characters of -089 | 0 of 30 | 0.036 | failed |
| public code on the characters of -089 that are not on the two others | 34 of 38 (0.895) | 0.053 | passed |

- **Twenty other rules** were tried in the same way on each sheet: 革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密, those of items 002, 005, 006, 009, 010, 019, 023, 027 (京密), 031 (達密) and 039 of volume 002-090101-00007, and two untested candidates (item 002-090101-00002-003, and 中密). Each explains at most one character. The candidate of 00002-003 gives 0 on all three sheets.
- **With two digits settled instead of three** (secondary), the rule fits 75 of 79 characters of -003 (best shuffle 0.392) and 92 of 101 of -051 (0.208).
- Address and signature of -003 and -051 are in the public code: 12 of 13 and 29 of 32 places.
- **-089.** With no code name on the sheet, the program counted the address too, and an address is in the public code in any case. Counted afterwards: 25 of 26 characters are first met in the address, and 37 of 42 (0.881) in the text that follows.

## What this suggests

- **Fact.** The same table serves on telegrams of 薛岳 of 22 November 1926 and 10 January 1927, and on those of 王俊. Of 18 whole groups that stand both here and in the table made from 王俊, 17 carry the same character. The other is 2702, copied 去 here and 本 there; the rule gives 本.
- **Analysis.** The table is not private to one sender. The name written before 密 differs, 東 for 王俊 and 高 on -051, so one table seems to go under more than one name. We do not know why.
- **Hypothesis.** -089 is addressed to about ten generals and bodies. That may be why it went in the public code. It says nothing on whether the private table was still in use in February 1927.

**The name on -003.** Three readers copied 萬. Its group begins with 7 for two of them (4 for the third), the other digits being hidden. The public number of 萬 is 5502, that of 高 is 7559. Enlarged after the measure, the sign also looks to us like a cursive 高, with traces that suit 7559. We think it is 高 again, but it stays open. On -051, 7559 was read whole by both readers.

## Places that do not fit

Nothing was corrected. First places with three digits or more:

| item | group | copied as | the rule expects |
|---|---|---|---|
| 003 | 3542, 42?2 | 已, 來 | 3566, 4266 |
| 051 | 2702, 3219, 5196, 810? | 去, 德, 當, 就 | 4754, 3319, 5186, 3658 |
| 051 | 24?3, 4462, 4184, 5454 | 揮, 兼, 人, 西 | 2343, 4442, 4181, 8104 |
| 089 (public code) | 2174, 512?, 04?7 | 指, 我, 劫 | 2172, 2053, 0506 |
| 089 (public code) | 5853, 64?7, 22?3 | 眾, 路, 早 | 5883, 6424, 2483 |

Several differ by one digit, as a slip of the clerk or of our copy would. 4184 for 人 is also in the table made from 王俊.

## How it was copied

For each sheet two AI readers (Claude) copied separately, from crops without the catalogue summary and shelfmark, with no table, no rule and no sight of another copy. A third read the places in dispute or with a hidden digit, without the values. Nine readers in all, none used twice. A digit or a character is settled by two readings out of three.

| item | places | same group | same character | digits seen by both that agree | three digits or more settled |
|---|---|---|---|---|---|
| -003 | 141 | 94 | 136 | 322 of 323 | 70 |
| -051 | 173 | 133 | 166 | 541 of 542 | 147 |
| -089 | 156 | 97 | 146 | 403 of 407 | 95 |

- **No person has checked the copies.** The readers are one model family and can share an error.
- The characters stand on the numbers, so the numbers were not copied blind to the characters. The sense helped with cursive signs.
- They may know parts of the public code and were told not to use it. The third reader of -089 says it recognised some public numbers from memory, completed no digit with them, and cannot exclude an influence. This matters for -089, which is in that code.
- The black ink hides many digits, on -003 about one in three.

## What was known beforehand

The protocol, the rules and the programs were hashed before any image was opened; it named the rule of 東密 as the main test. Items -051 and -089 were announced later. Each was added by an addendum hashed before its images were opened and before anything was measured. The writer cropped the images himself. On -003 and -051 he had noticed 上 written on 4101, as in 東密, and on -089 some groups that looked like the public code; the first is declared in the addenda, the second in a note hashed before the copying. The measures did not change. Each was run once.

Local SHA-256, with no outside timestamp: protocol `1b70786b8b668b039f789565d27e0ece43ba610e6dd3e5fb19e2b02778e9b10f`, addendum for -051 `b78817ca204a0271869f36c545b9815d36a1b6cd2584b1f737fe58e60d77df7b`, addendum for -089 `5251bcfb36a1e21747b30aa5dfcc69409225ea99f9cf1ea47e2192f2809a9e02`.

The messages were readable without this work, since the plaintext stands on the sheets. The running text is not given. At commit 8a765eac596 these shelfmarks and the code name 高密 are not in `targets/`, `research/`, `catalogue.json` or `leads.json`; 薛岳 is there only in search results on other files (`research/asia_sinica/`). The printed literature was not searched.

## Files

- `pairs.tsv`: settled characters with their groups, sorted by item and group; `?` for a digit not settled. `measured` marks the places the program took as the body, `first_place` the one where a character counts. For -089, `part` separates the address from the text. Common variant forms are written as one character.
- `key.tsv`: 43 whole groups of -003 and -051, number → character. `measured` (36 rows) means that the pair agrees with the rule that passed; `exploratory` (7 rows) that it does not. `in_wang_jun_table` compares with the table made from 王俊.
- `replay.py`: recounts the figures, except the readers' agreement and the two-digit count. The other rules of volume 00007 are recounted if `research/taiwan_00007_serie1/` is present.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The archive asks whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
