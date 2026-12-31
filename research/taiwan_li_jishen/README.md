# Telegram 002-020100-00026-004 (李濟琛, Canton, 1 December 1926): no known rule fits; a candidate renumbering for 勝密, below its bar

國史館 / Academia Historica, Taipei, volume 002-020100-00026 (series 革命文獻). The catalogue gives 李濟琛 as sender, 廣州, 1 December 1926, 143 words. On pages 3 and 4 a decoder of the time wrote one Chinese character on each four-digit group, so the sheet holds both the cipher and its plaintext.

**In one line.** Twenty-four rules written earlier on other telegrams, frozen and applied without adjustment, all **fail**: at best 1 of 46 characters. A new rule, written on the first half of the sheet and tried once on the second, gives **14 of 19** new characters (0.737; best of 200 shuffles 0.105). The bar was 0.85, so this **fails too**. It is given below as a candidate, to be tried on another telegram.

## The name of the code

Both readers copied 勝密 at the end of the address. The digits they could settle, `0??4 1??8`, agree with the public code: 勝 0524, 密 1378. The middle digits are under the ink.

A sheet of September 1926 (002-020100-00008-035, #5763) names 勝師密, and the rule of 師密 gives 22 of 28 there. That rule gives **0 of 46** here. The two names look alike; on this evidence the codes differ.

## Measure 1: frozen rules

Protocol hashed before any image was opened. One run. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted first.

| rule | from | agree | best shuffle | |
|---|---|---|---|---|
| public code, no change | | 0 of 46 | 0.022 | failed |
| 東密 | #5754; also #5763, #5764 | 0 of 46 | 0.000 | failed |
| 師密 (item 00002-003) | #5754, #5761 | 0 of 46 | 0.022 | failed |
| 戰密 | `targets/gemi1927`, #5761 | 0 of 46 | 0.022 | failed |
| 希密 | #5761 | 0 of 46 | 0.022 | failed |
| 和密 (item 00007-005) | #5700 | 0 of 44 | 0.023 | failed |
| 新和密 (item 00002-092) | a neighbouring folder, not published yet | 0 of 46 | 0.022 | failed |
| 參密 | written earlier in this series | 1 of 46 | 0.043 | failed |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 京密, 達密, 中密 | written earlier in this series | 0 of 46 each | 0.043 at most | failed |
| rules of items 00007-002, -006, -010, -019, -023, -039 | written earlier in this series | 0 of 46 each | 0.043 at most | failed |
| rule of item 00007-009 | written earlier in this series | 0 of 28 | 0.036 | failed |

Same number, same character, against the tables already written for these codes: one number in common at most. No verdict.

## Measure 2: learned on one half, tried on the other (exploratory)

Planned in the protocol for the case where every frozen rule fails. The body was cut in two at its middle, 63 places each. The rule was written from the first half alone and hashed before the measure. Cases: characters absent from the first half.

| on the second half | agree | best shuffle | |
|---|---|---|---|
| candidate rule | **14 of 19** (0.737) | 0.105 | **failed** |
| the same, without four characters seen too early | **11 of 16** (0.688) | 0.250 | **failed** |
| tables filled by program, no formula for the pages | 6 of 9 | 0.083 | no verdict |
| repeating additive key (period 2 kept, 1 to 12 tried) | 0 of 19 | 0.053 | failed |

**The second line is the one to use.** While settling the copies, before writing the rule, the writer saw four places of the second half on screen (示, 祗, 遵, 職; three of them are cases). This was declared in a hashed note before the measure.

## The candidate rule

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

- **Tens and units, one table:** 0 to 9 become 8 6 3 5 1 9 0 4 7 2. It is also the units table of item 00007-002 (#5700).
- **Even pages**, rising two by two and leaving out the doubles: 0-12 give 72-79 without 77; 14-28 give 61-69 without 66; 30-44 give 51-59 without 55; 48-62 give 91-98; 64-78 give 81-89 without 88.
- **Odd pages:** 1, 3, 5, 7, 9 give 11, 22, 33, 44, 55; 11 gives 01; 13, 15, 17, 19 give 66, 77, 88, 99; 21-35 give 02-09; 37 gives 10; 39-53 give 12-19; 55-69 give 21-29 without 22; 71-79 give 31, 32, 34, 35, 36.
- Page 46, and pages from 80 on, are left open.

Example: 不 is 0008, so 0007: page 00 gives 72, tens 0 gives 8, units 7 gives 4: 7284, as on the sheet.

36 of the 79 pages have a pair that agrees. **Eleven of these appear only in the second half**, where the series had foretold them (one of them, 43, stands under two characters seen too early). The other 43 are extrapolated; 37 to 10 is a guess. `key.tsv` marks each.

## Why we still give it

- Fact: over the whole body, places with two digits or more, the rule fits 99 of the 111 it covers: 50 of 55 in the first half, 49 of 56 in the second. One more place, 節 copied 98??, is on page 46, which the rule leaves open; the rule already gives 98 to page 62. The first figure proves nothing, since the rule was made from it.
- Fact: with three digits or more, 45 of 53 places. Seven of the eight misses differ from the rule by one digit. The eighth, 名 copied 577? for 7576, would fit with its first two digits exchanged.
- Analysis: such misses look like slips of the clerk, of the operator or of our copy. We cannot tell which, and nothing was corrected.
- Hypothesis: 勝密 is the public code renumbered as above. **A second telegram in the same code would be the real test.** The rule is frozen here for that purpose.
- Tried after the measure on the pairs of six neighbouring folders (41 lists), it gives 1 place at most on any of them.

## Pairs that do not fit (three digits or more)

| copied | character | the rule gives |
|---|---|---|
| 11?7 | 件 | 1161 |
| 286? | 職 | 1862 |
| 665? | 東 | 6857 |
| 122? | 源 | 5223 |
| 644? | 既 | 6744 |
| 546? | 時 | 0465 |
| 915? | 統 | 9130 |
| 577? | 名 | 7576 |

## How it was copied

Two AI readers (Claude) for each page copied separately, with no rule, no table, no item number and no code name. A third read the 34 places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| page | places aligned | same group | same character | digits seen by both, equal |
|---|---|---|---|---|
| 3 | 98 | 75 | 97 | 215 of 216 |
| 4 | 43 (42 on the sheet) | 32 | 41 | 86 of 87 |

- **The ink of the characters hides many digits.** In the body only 9 places have a whole group settled, and 53 have three digits or more. This is why the counts are small.
- The character stands on its number, so the numbers were not copied blind to the characters. Some characters were recognised partly from the sense.
- One reader of page 4 reported that a code number known by heart came to mind at one place. The unsure digits were left as `?`.
- The path of the working folder given to the readers held the sender's name in Latin letters. They were told not to use it.
- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.

## What this does and does not say

- Address and signature are in the public code: 9 of 10 places with two digits or more.
- The message was readable without this work, since the plaintext stands on the sheet. The running text is not given.
- Prior mention: at commit 99e3e8e4a50 neither the item number nor 勝密 occurs in `targets/`, `research/`, `catalogue.json` or `leads.json`. 李濟琛 occurs once, in an archive notice about another item. The printed literature was not searched.
- Known to the writer beforehand, from the request: sender, place, date, length, layout, and that another pass had seen the name as 勝密. The readers were not told.

Protocol `dbf93965e6444dc733c7fbc18c0640f36e72ab576e8b4f7f880492891a1f24b2`; note before measure 2 `7ee90debe3aba380e41f4f9526a108b17cf0c6cb53261c50bb975fff46c34d7f`; candidate rule `d6092f1720d92397ea87b52b9ce2a71ff9094a714fedfaed3c4dac04db0034cc`. These are local hashes with no outside timestamp.

## Files

- `pairs.tsv`: the pairs sorted by group within each part, at least two digits settled, `?` for a digit not settled. `case` marks the 46 cases of measure 1, `new_in_half_2` the 19 of measure 2, `seen_before_rule` the characters seen too early. Common variant forms are written as one character.
- `key.tsv`: the candidate rule, page by page, with the places that support it. Everything in it is exploratory.
- `replay.py`: recounts the figures. 19 of the 24 rules and the rules learned by program are not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheet was opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
