# Telegram 002-020100-00003-013 (李宗仁, 黃州, 15 September 1926, code 新軍密): 40 frozen rules fail; a candidate renumbering misses the bar on its own sheet (31 of 39) and passes on a telegram of another sender (23 of 26, then 26 of 29)

國史館 / Academia Historica, Taipei, series 革命文獻. The catalogue gives 李宗仁 as sender. Two pages, about 198 words announced, 188 groups copied. A decoder of the time wrote a Chinese character on almost every four-digit group, so the sheets hold both the cipher and its plaintext.

**In one line.** Two telegrams of 李宗仁 of 1927 were tried earlier (#5785: 師密, recognised but under the bar, and a table for 黨密). This one is of 1926: **neither rule holds on it (0 of 84, 0 of 66), nor any of 38 other entries**. A rule written on the first half of the sheet gives 31 of 39 new characters of the second half (0.795, bar 0.85): **failed**. The same rule, unchanged, was then tried on 002-020100-00002-011 (李濟琛, 23 August 1926), which no rule had fitted: **23 of 26, and 26 of 29 on a second blind copy, both over the bar**.

## 1. Rules already written, tried without adjustment

A case is one character, at its first place in the body with three digits or more settled. It agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. One run; the number of cases was counted first.

| frozen entry | from | agree | best shuffle | |
|---|---|---|---|---|
| 東密 | #5754; also #5763, #5764 | 0 of 84 | 0.012 | **failed** |
| public code, no change | also #5775 | 0 of 84 | 0.024 | **failed** |
| 師密 (also named 勝師密 in #5763) | #5754, #5761, #5785 | 0 of 84 | 0.012 | **failed** |
| 戰密 | #5761 | 0 of 84 | 0.012 | **failed** |
| 希密 | #5761, #5781 | 0 of 84 | 0.024 | **failed** |
| 和密, two versions | #5757 | 0 of 66, 0 of 70 | 0.015 | **failed** |
| 新和密 | #5757 | 0 of 84 | 0.012 | **failed** |
| 俊密 | #5763 | **7 of 84** | 0.012 | **failed** |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, 中密 | earlier in this series | 0 | 0.012 | **failed** |
| rules of items 00007-002, -006, -009, -010, -019, -023, -039 | earlier in this series | 0, one gives 1 of 84 | 0.024 | **failed** |
| *exploratory:* 黨密, 52 pages | #5785 | 0 of 66 | 0.000 | **failed** |
| *candidates:* 介密, 滌密, 禧密 | #5786 | 2, 0, 0 of 84 | 0.024 | **failed** |
| *candidates:* 勝密 (two versions), 學密 (two), 傑密 | #5794, #5787, #5793 | 0 | 0.015 | **failed** |
| *exploratory:* 會密, 新演密, 須密 | #5795, #5796 | 0 | 0.024 | **failed** |
| *exploratory:* rule of 00007-020; additive key 花落知多少 | earlier; `research/taiwan_0046_009` | 0 | 0.012 | **failed** |

- **Stability over time.** The two codes known for 李宗仁 in 1927 are not used here. With one sheet of 1926 this says that he used another code that day, no more.
- Twenty-four tables number → character of other telegrams have at most three whole numbers in common with this body, none agreeing: no verdict.
- The 7 agreements of 俊密 are not chance: that rule has the tens table found below.

## 2. The name of the code

**Fact.** The address ends with 新 軍 密 on 2450, 6511, 1?78 (public numbers 2450, 6511, 1378). Both readers copied the three characters. A first look at the captures, before this work, had reported no name; it stands on the fifth line of page 2. Address and signature are in the public code (25 of 31 and 3 of 3 places with three digits or more). The signature gives 李宗仁, then 刪, the 15th in the rhyme calendar; the form has 黃州 as office of origin.

**On 00002-011** the name was reported as 軍密 in #5794. 新 stands there too: it ends the line before 軍 密, on 2450. So both sheets probably name 新軍密. We noticed this after the first count below.

## 3. A candidate rule

Planned in case every frozen rule failed, and **exploratory**. The body was cut in two halves of 79 places. The rule was written by hand from the pairs of the first half alone, hashed, then counted once.

Take the public number *n*; split *n* - 1 into page (two digits), tens and units.

| part | becomes |
|---|---|
| page p | p + 51 for 00-48, p - 48 for 49-98 (so 51 to 99, then 01 to 50; 00 is never written) |
| tens 0 to 9 | 0 8 6 4 2 9 7 5 3 1 |
| units 0 to 9 | 2 4 1 8 6 3 9 5 7 0 |

Example: 有 is 2589, so 2588: page 25 gives 76, tens 8 gives 3, units 8 gives 7: 7637, as on the sheet.

| tried on | agree | best shuffle | |
|---|---|---|---|
| 00003-013, new characters of the second half | 31 of 39 (0.795) | 0.103 | **failed**, 34 needed |
| the same, tables filled by program | 16 of 22 (0.727) | 0.045 | **failed** |
| **00002-011**, first copy (pairs of #5794) | **23 of 26** (0.885) | 0.154 | **passed**, 23 being the least that passes |
| **00002-011**, second copy, made for this test | **26 of 29** (0.897) | 0.172 | **passed**, 25 needed |

- The test on 00002-011 was announced in the hashed note that fixed the rule, before its pairs were looked at. The note said that a failure there would not count against the rule, since the name seemed to differ.
- The margin of the first count was nil, so the protocol asked for a second copy by new readers: one count, no third copy, no merging.
- On the second copy, 17 of 19 cases stand on pages that had no support in the half sheet used for writing the rule (14 of 16 on the first): there the rule could only be right by carrying its series on.
- On 00002-011 none of the 40 frozen entries gives more than 1 agreement on the second copy.
- Tried afterwards on 153 lists of pairs from this series, the rule fits no other sheet. (Maintainers' note, 31 December 2026: that list did not include the sheets of #5810 and #5813. This rule, unchanged, also gives 89 of 104 on 00008-011, 72 of 83 on 00008-017, 83 of 109 on 00008-047 and 28 of 35 on 00008-014.)

**Analysis.** 新軍密 looks like one more renumbering of the public telegraph code by page, tens and units. It seems to have served two senders, 李濟琛 in Canton and 李宗仁 in 黃州, three weeks apart. The tens table is that of 俊密; the units table is new among the rules above.

**What does not fit.** On the sheet where the rule was born the bar is missed, and we do not move it. Over all places of the body 98 of 122 fit; of the 24 that do not, 21 differ by one digit. Some misses repeat with the same digits: 人 twice 573? (rule 5133), 二 twice 5177 (5197), 江 twice 517? (8175). *Hypothesis:* faint pencil digits read alike by readers of one model family, or slips made before the sheet reached the decoder. On 00002-011 the misses common to both copies are 一 (5162, rule 5102); 十 (5669), 何 (5?07) miss on the second only, 以 and 第 on the first only.

**The table.** `key.tsv` gives the 99 pages with their support: 24 agree on 00002-011, 25 more on 00003-013 only, 46 are extrapolated, 4 are contradicted by their only places. A third telegram in 新軍密 would be the next test.

## 4. How it was copied

For each page two AI readers (Claude) copied separately, with no table and no rule. A third read the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| sheet | places | same group, `?` included | same character | digits seen by both, equal | whole pairs settled |
|---|---|---|---|---|---|
| 00003-013, two pages | 195 | 110 | 187 | 549 of 583 | 95 |
| 00002-011, second copy | 62 | 41 | 60 | 165 of 166 | 17 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.
- **The character stands on its number**, so the numbers were not copied blind to the characters. Several readers say that a few doubtful digits may have been influenced by the same character seen elsewhere on the page.
- The black ink hides the last digit of most groups. The images are small screen captures.
- The folder given to the readers had a neutral name. A pale watermark, the name of the institution and the pencilled number of the item stayed visible in places; the top of page 3 is cut in our capture, above the first line of groups.
- One reader corrected his own file in place, before it was hashed, to add missing empty columns.

## 5. Protocol

Sender, place, date and length were known to the writer from the request. The protocol was hashed before any image was opened. The writer opened no image of 00003-013 before all its counts were done, and saw no pair of the second half before the rule was fixed.

Protocol `7c052f256ef032f058e9ba8f9c407a996328dca80e1facca3c74cdd8eb6c764c`; addendum 1 (images given to the readers) `856e68b0ab38acba1db4f6a612e11bd6bc5434fb59c01bc8c489a92b390c3060`; note 2 (candidate rule) `c9e9da8a9aaf850627c1ed3f7707cc8c4a01a5803cfdf54c51eeb83d655d48c9`; rule `6be2a74a31f66a8aace2f3c71961bf9274dedac0619c40561ca06a2f0cc1f15c`; addendum 2 (second copy of 00002-011) `1c16caafcb06f087b9a0e7596bd445fed38b9fd1e60be11286c477508d24bb91`. These are local hashes with no outside timestamp.

Prior mention: at commit 8cf6ad478f0 item 00003-013 does not occur in `targets/`, `research/`, `catalogue.json` or `leads.json`. The printed literature was not searched. The messages could be understood without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group, at least two digits settled, `?` for a digit not settled. `copy` 1 of 00002-011 repeats the pairs of #5794, `copy` 2 is ours. `case` = 1 marks the pair counted for its character; `new_in_half_2` the 39 cases of section 3. Common variant forms are written as one character.
- `key.tsv`: the candidate rule, with the places that agree and differ (00002-011: second copy).
- `replay.py`: recounts the figures, with six of the 40 frozen entries.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
