# Telegram 002-090101-00007-039 (李宗仁 to 蔣中正, 20 June 1927): a renumbered form of the public telegraph code; the planned test failed its bar

國史館 / Academia Historica, Taipei, volume 002-090101-00007 (蔣中正總統文物). The catalogue gives 李宗仁 (Li Zongren) as sender, 蔣中正 (Chiang Kai-shek) as addressee, 20 June 1927. A character is written in black beside each four-digit group, so the sheet carries both the cipher and its plaintext. The clerk signed 毛裕良譯.

**In one line.** The body is not in the public code (0 of 74 groups) and has no repeating additive key (0 of 37). The rule chosen on the first half, a renumbering of the public code, foretold 8 of 13 new characters in the second half, best shuffle 0: **below the bar of 0.85, so the planned test failed**. Afterwards we saw that four of the five misses are the signature, which is in the public code. A rule written after the measure fits 70 of the 74 body groups.

## The planned measures

Bar: at least 0.85, at least the best of 200 shuffles + 0.30, and at least 12 places. The rule was chosen on the first half of the settled places; the second half was measured once. The numbers of evaluable places were counted before the agreement was looked at.

| measure on the second half | agree | best shuffle | |
|---|---|---|---|
| (a) same group, same character | 4 of 4 | 1.000 | **no verdict** (12 needed) |
| (b) repeating key added digit by digit without carry, period 1 to 12 | 0 of 37 | 0.027 | **failed** |
| (c) best other link, characters absent from the first half | 8 of 13 (0.615) | 0 | **failed** |

For (c), 19 more new characters could not be foretold, their page not having been seen in the first half. The candidates were declared beforehand: the public code itself, eight private rules known from other 1927 telegrams, a page table with the last two digits public (as in item 005 of this volume), and page, tens and units renumbered by a table each. The last one was chosen, on the public number less one.

A second count with groups that have one unread digit was planned too. It gives the same figures (5 of 5 for (a), no verdict).

**Why (c) failed (seen afterwards).** Our program ended the body before the surname 李. The sheet has no 李: it closes with 宗仁叩真 and a Latin word. So four groups of the signature were counted as body, and they are plain public numbers (1350, 0088, 0661, 4176). Without them the count is 8 of 9, which is under 12 places and gives no verdict either. The remaining miss is 部, by one digit.

## The rule, written after the measure (exploratory)

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units, and renumber each part (`key.tsv`):

| part | becomes |
|---|---|
| page 00-09, 10-18, 19-28, 29-38 | 31-40, 91-99, 51-60, 41-50 |
| page 39-48, 49-57, 58-67, 68-77 | 21-30, 12-20, 81-90, 01-10 |
| tens 0 to 9 | 4 7 0 6 2 5 3 1 9 8 |
| units 0 to 9 | 0 9 7 5 3 2 4 6 8 1 |

Example: 軍 is 6511, so *n* - 1 = 6510; page 65 gives 88, tens 1 gives 7, units 0 gives 0: 8870, as on the sheet, four times.

- It fits **70 of 74** body places (59 of 63 distinct pairs). It was fitted on these same places, so this describes the sheet and does not prove the rule.
- With plain tables instead of the page formula, leaving one character out at a time, 30 of 34 foretold pairs agree; the best of 200 shuffles is 0. This check was also made afterwards.
- Pages not met on the sheet, the exact limits between blocks (19, 29, 57, 58 and others) and pages above 77 come from the pattern only.
- No other sheet has been tested with this rule successfully.

**Groups that do not fit.** Nothing was corrected.

| group | character on the sheet | the rule expects | remark |
|---|---|---|---|
| 8912 | 徐 | 9812 | two digits exchanged |
| 3564 | 出 | 3504 | one digit; elsewhere on the sheet 出 is 3504 |
| 5523 | 兵 | 3433 | elsewhere on the sheet 兵 is 3433. By the rule 5523 is 擊, which would give 出擊 (attack) for 出兵 (send troops); a hypothesis |
| 0949 | 魯 | 0904 | last digits |

9806 stands beside a blackened drawing and a corrected character that the readers did not settle. By the rule it is 張. The right side 長 can be seen, and the catalogue names 張宗昌 among the persons concerned. This is a proposal from the rule, not a reading; `pairs.tsv` keeps `?`.

## Compared with other telegrams of the volume (after the measure)

- **The tens table 4706253198 is the one we had written for item 010** (王天培, Xuzhou, 27 June 1927) in `research/taiwan_00007_1927/` (if merged). Counted again on the pairs of 010, 66 of 71 have the third digit it gives. The page and units tables of 010 are different, and this rule gives 0 whole groups there.
- **The units table 0975324681 is the units table of 戰密**, already in this repository (`targets/gemi1927/zhanmi_018/`). It is also the tens table written for items 007 and 020 of this volume.
- So codes of different correspondents seem to draw on a common stock of digit tables. This is our analysis, from a few items.
- **Items 025 and 026** (026: 柏文蔚, also with 毛裕良 as clerk) were compared through two unsettled copies still in progress. We found no common group with a common character, and the rule gives 0 whole groups. The same clerk does not mean the same code.
- We found no whole group explained by this rule in items 002, 005 to 010, 017 to 020, 027 and 028.

## What was known before the protocol

The writer **had not opened the images** before hashing the protocol. He knew from the request the groups of four characters (軍, 孫, 出, 兵) and the rules found on neighbouring items, which is where the candidates come from. The protocol and programs were hashed before any copying (`0849abe3a5e278bf0c0f910297483f7387a4004bcbe4de06baa30111659e92b1`, a local hash with no outside timestamp). He opened the images after the measure.

## How it was copied

Two AI readers (Claude) copied the sheet separately, with no table, no rule and no sight of the other copy; their copies were hashed before comparison. Of 89 places, they give the same group entry at 87 and the same character entry at 86 (unread characters count as the same when both wrote `?`). A third read 13 places again without being told the values. A digit or a character is kept if two readings agree. 78 places are settled in full.

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code.
- The character stands beside its number, so the numbers were not copied blind to the characters.
- The captures also show the catalogue summary, which may have helped in recognising some characters.
- **The sheet is not complete here.** Our captures begin at a line cut through its characters, on the second of two pages; 88 groups are visible, one of them struck out. The first six groups of that line are public numbers fitting 蔣總司令 and 鑒 (6879 would be 6874, 鈞, by one digit), the end of the address. The seventh, 675?, is not settled. No code name was seen.

## Prior art

On 31 December 2026 this shelfmark was not found in `targets/`, `research/`, `catalogue.json` or `leads.json`. 李宗仁 is mentioned in notes on other telegrams only. The literature on Nationalist ciphers was not searched. The message was readable without this work, since the plaintext stands on the sheet; what is added is the pairs and the rule. No running text is given here.

## Files

- `pairs.tsv`: the pairs sorted by group, with the public numbers of the character, the part (`body_1` and `body_2` are the halves of the test) and the number of places. Misses are kept, `?` marks what was not settled, the struck group is left out.
- `key.tsv`: the rule above (exploratory).
- `replay.py`: recounts the agreements and the leave-one-out check with its shuffles. It does not recount the additive key, which needs the order of the groups, the shuffles of the planned measures, the readers' agreement or the comparison with other items. The public numbers come from `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
