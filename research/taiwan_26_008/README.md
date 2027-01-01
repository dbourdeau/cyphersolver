# A telegram of 朱培德 and 白崇禧, December 1926 (002-020100-00026-008): the frozen rule of 東密 holds on a sheet it was not made from

國史館 / Academia Historica, Taipei, series 革命文獻 (蔣中正總統文物). The catalogue gives 朱培德 and 白崇禧 as senders, 蔣中正 as addressee, and 2 December 1926. The form was sent from Nanchang to Kiukiang. It carries four-digit groups with a Chinese character written on nearly every one, so the sheet holds both the cipher and its plaintext.

**In one line.** The rule written on telegrams of another general, 王俊 (#5754), was applied without any change: it gives **121 of 130** groups (0.931; best of 200 shuffles 0.054; bar 0.85). The 24 other known rules, the plain public code included, give none.

## The measure

The protocol was hashed before any image was opened, and the measure was run once. A case is a place in the body with four settled digits and a settled character for which the rule gives a group; every place counts, as in #5763. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more.

| | agree | best shuffle | |
|---|---|---|---|
| **rule of 東密, main count** | **121 of 130** (0.931) | 0.054 | passed |
| table of 東密 (264 numbers of #5754), where it has the group | **42 of 42** | 0.167 | passed |
| rule, secondary: one case per character, three digits or more | 109 of 118 (0.924) | 0.034 | passed |
| each of the 24 other rules, main count | 0 | 0.015 at most | failed |

- The 24 others: public code, 師密, 戰密, 希密 (#5761), 和密 (the page table of item 00007-005), the formula of 00002-092, 俊密 (#5763), a candidate for 中密, 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, and the rules of items 00007-002, -006, -009, -010, -019, -023 and -039. They have 130 cases each, except 和密 108, 中密 and -023 129, -009 72. In the secondary count 相密 has one agreement; the others have none.
- The folder on 薛岳 (`research/taiwan_xue_yue/`, a separate contribution) has no rule of its own: it applies 東密.
- **The name on the sheet** is 東密: 2639 and 1378 in the public code. It was known beforehand that 東密 was expected here. The program does not use the name.

## The rule, unchanged

Take the public telegraph number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

| part | becomes |
|---|---|
| page 00-09, 10-19, 20-29, 30-39 | 41-50, 40-31, 21-30, 60-51 |
| page 40-49, 50-59, 60-69, 70-78 | 61-70, 80-71, 81-90, 99-91 |
| tens 0 to 9 | 0 9 7 5 3 2 4 6 8 1 |
| units 0 to 9 | 6 8 5 3 9 1 4 0 2 7 |

Example: 軍 is 6511, so 6510 gives 8696.

## New characters (counted after the measure)

- 79 characters of the body are not in the table of #5754. The rule gives **72 of 79** (0.911, best shuffle 4 of 79).
- 46 of them are not on the other 東密 sheets copied so far either (#5763, and the folders on 薛岳 and 何應欽): 43 of 46.
- 72 whole groups are absent from that table; 64 follow the rule.

They are marked in `pairs.tsv` (`new_character`: `yes`, or `other sheets`). All are candidates. **No table is proposed here.** No character with a public number above 7900 is on the sheet, and none on the public pages 12 and 77, which still rest on the formula alone.

## Pairs that do not fit

Nothing was corrected. Ten places with three digits or more miss the rule; the reasons are ours, suggested by the rule and not by the image.

| pair as copied | rule | possible reason |
|---|---|---|
| 發 3629, 展 5038, 固 54?3 | 6112, 3629, 5038 | page 3, line 5: nine characters, some blotted, stand over eight groups. Moved by one place, the three fit. One reader had copied them so, the two others had not |
| 籍 7422 | 6713 | 7422 is what the rule gives for 藉, a near twin of 籍 |
| 鬥 9419 | 9416 | 9419 is what the rule gives for 鬭, another form of the character |
| 定 3705, 座 3425 | 3725, 3423 | one digit differs |
| 帝 3575, twice | 3515 | one digit differs, 7 for 1 |
| 緩 9685 | 6985 | two digits exchanged |

## Date and signature

- **Fact.** The catalogue has 2 December 1926. The form has 4/12, 173 words, Nanchang, Kiukiang. The last two groups before the seal are 2388 and 2607.
- **Analysis.** In the public code these are 支 and 未: the 4th of the month, in the hour 未 (13 to 15 h). Our settled copy has 文 and 東 there, from the ink (one reader had 印 for the last). The groups and the header agree on **4 December**. The archive may wish to check its date.
- Address and signature are in the public code: 8 of 8 and 6 of 8 places, the two misses being those just named. The first character of the signature, 朱, had only two settled digits, so the program left it at the end of the body, where it is no case.

## What this suggests

- **Fact.** One table serves telegrams of 王俊, 薛岳, 何應欽 (see their folders) and this one, in the winter of 1926-1927.
- **Analysis.** 東密 was shared by several commanders; it is not private to one sender.
- **Hypothesis.** It may have been the common code of the headquarters for that winter. The sheets seen so far do not show who else held it.

## How it was copied

Two AI readers (Claude) copied the sheet separately, from cropped images, with no rule, table, item number, sender or catalogue text. A third read the 41 places where they disagreed or had an unread digit, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| places | same group | same character | whole groups in both copies, identical | whole pairs settled |
|---|---|---|---|---|
| 169 | 148 | 164 | 131 of 133 | 145 |

- **No person has checked the copies.** The readers are one model family and can share an error.
- The character stands on its number, so the numbers were not copied blind to the characters. Some characters were recognised partly from the sense.
- Many last digits are under the ink. One reader said that for a few half-hidden digits he had already seen the same character more clearly elsewhere on the sheet.
- The writer opened the images after hashing the protocol, to crop them, and saw the catalogue summary then. He copied nothing.

Protocol `f47a3e5febedd6c5215a303ec8a383949f209bb4b113df662c90f7c0612a1495`, a local hash with no outside timestamp.

Prior mention: at commit 99e3e8e4a50 neither the item number nor its volume occurs in `targets/`, `research/`, `catalogue.json` or `leads.json`; 朱培德 and 白崇禧 occur only in archive notices about other items. The printed literature was not searched. The message could be understood without this work, since the plaintext stands on the sheet; the running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group, at least two digits settled, `?` for a digit not settled. `case` = 1 marks the place counted for its character in the secondary count; `wang_jun_table` is the character that the table of #5754 gives for the group. Common variant forms are written as one character.
- `replay.py`: recounts the figures, with five of the 25 rules.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheet was opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
