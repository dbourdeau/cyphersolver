# Two telegrams of 鄧演達, 3 and 4 November 1926 (002-020100-00011-002, -003): no known rule fits; each looks like a different renumbering of the public code

國史館 / Academia Historica, Taipei, volume 002-020100-00011 (series 革命文獻). The catalogue gives 鄧演達 (Deng Yanda) as sender and 蔣中正 as addressee. On each form a decoder of the time wrote one Chinese character beside almost every four-digit group, so the sheets hold both the cipher and its plaintext.

**In one line.** Thirty-six rules written earlier for other telegrams, frozen and applied without adjustment, all **fail** on both sheets: 0 of 109 characters on 00011-002, at best 1 of 69 on 00011-003. A rule written on the first half of each sheet and counted once on the second gives **35 of 46** new characters on 00011-002 (0.761, best shuffle 0.043) and **19 of 35** on 00011-003 (0.543, best shuffle 0.086). The bar was 0.85, so **both fail too**. They are given as candidates.

| item | date, place (catalogue) | name of the code, as copied | groups copied |
|---|---|---|---|
| 00011-002 | 3 Nov 1926 | 新演密, on 2450 3348 6971 | 190, page 4 not whole |
| 00011-003 | 4 Nov 1926, 武昌 | 須密, on 7312 1378 | 96 |

**The names.** On 00011-002 the public numbers are 新 2450, 演 3348 and 密 1378; the first two stand on the sheet, but 密 stands on 6971, a number both readers copied alike. Whether 新 belongs to the name, and whether 6971 is a slip, is open. It is not 新和密 (#5757), whose rule gives 0. On 00011-003, 須 is 7312 and 密 1378, as in the public code.

## Measure 1: frozen rules

Protocol hashed before any image was opened. One run per sheet; the two are never added together. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted first.

| rules | 00011-002 | 00011-003 | |
|---|---|---|---|
| public code, no change | 0 of 109 | 1 of 69 | failed |
| 東密 (#5754; also #5763, #5764, #5769) | 0 of 109 | 0 of 69 | failed |
| 師密, 戰密, 希密 (#5761, #5781) | 0 of 109 each | 0 of 69 each | failed |
| 新和密 (formula of 00002-092, #5757) | 0 of 109 | 0 of 69 | failed |
| 和密 (#5757), page table of 00007-005, and with the pages added later | 0 of 85, 0 of 93 | 0 of 58, 0 of 61 | failed |
| 俊密 (#5763), 中密 (#5764) | 0 of 109, 0 of 107 | 0 of 69, 0 of 68 | failed |
| 介密, 滌密, 禧密 (candidates, #5786) | 0 of 109 each | 0 of 69 each | failed |
| 黨密, 52 pages (exploratory, #5785) | 0 of 91 | 0 of 59 | failed |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密; rules of 00007-002, -006, -009, -010, -019, -020, -023, -039 | 0 of 55 to 109 | 0 of 42 to 69 | failed |
| four candidate rules of this project not published yet | 0 of 75 to 109 | 0 of 51 to 69 | failed |
| additive key 花落知多少 (`research/taiwan_0046_009`) | 0 of 109 | 0 of 69 | failed |

The best shuffle is 0.018 at most. No failure is a near miss. The telegrams of 葉楚傖 (#5775) bring no rule of their own. Tables number → character made from other telegrams have at most 6 whole numbers in common with a sheet: no verdict.

## Measure 2: learned on one half, tried on the other (exploratory)

Planned for the case where every frozen rule fails. Each body was cut in two at its middle. A second plan, to learn on one sheet and measure on the other, was allowed only if both named the same code. They do not, so it was not done. Cases: characters absent from the first half.

| on the second half | 00011-002 | best shuffle | 00011-003 | best shuffle | |
|---|---|---|---|---|---|
| **rule written from the first half, hashed before its count** | **35 of 46** (0.761) | 0.043 | **19 of 35** (0.543) | 0.086 | **both failed** |
| tables filled by program, no formula for the pages | 18 of 23 (0.783) | 0.000 | 9 of 14 (0.643) | 0.000 | both failed |

## The candidate rules

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

| part | 00011-002 | 00011-003 |
|---|---|---|
| page | 39 - p up to 39, then unchanged | runs of nine rising pages, without the round tens: 31-39, 51-59, 11-19, 21-29, 41-49, 71-79, 81-89, 91-99, 01-09 |
| tens 0 to 9 | 1 3 4 2 6 5 7 9 8 0 | 0 8 6 4 2 9 7 5 3 1 |
| units 0 to 9 | 2 1 8 7 3 9 4 5 6 0 | 9 8 1 2 7 6 3 4 5 0 |

- Example on 00011-002: 軍 is 6511, so 6510: page 65 stays 65, tens 1 gives 3, units 0 gives 2: 6532, as on the sheet. On 00011-003 the same character is 8989: page 65 gives 89, tens 1 gives 8, units 0 gives 9.
- On 00011-003 page 61 is written 30, out of its run, at three places of the first half, and pages 23 and 24 stand at 16 and 15. Pages 7 and 37 and those after 83 are left open, and the last run is a guess.
- `key.tsv` marks, page by page, what was seen and what is only foretold. On 00011-002, 15 pages not seen in the first half agree in the second; on 00011-003, 11.

## Why they miss, seen after the measures

- **Mostly one digit.** Over the whole body the rules agree at 122 of 158 places on 00011-002 and at 56 of 77 on 00011-003. Of the 36 and 21 misses, 21 and 16 differ by one digit. The two readers gave the same value for all but one of the 1,128 digits both saw, so a slip of our copy is an unlikely cause for most. *Hypothesis*: slips of the clerk or of the operator. Nothing was corrected.
- **Ten places on 00011-002 differ by three or four digits.** There the number and the character disagree outright.
- **One error of ours in the pages of 00011-003.** Page 34 was foretold as 27; its three places (潯, 瀟, 濟) all have 26. Moving pages 34 to 37 down by one gives 58 of 76 places. This comes from the half it was to be tested on, so it is no test, and `key.tsv` keeps the rule as frozen.
- **Two codes, not one.** The rule of each sheet gives 0 on the other (0 of 77, 0 of 156). The two bodies share a single whole number, 8989, with two different characters.
- **Known digit tables again.** The units of 00011-002 are those proposed for item 00007-020. The tens of 00011-003 are those of 平密, and its units are those of the even pages of 黨密 (#5785). This was noticed, not planned.
- **Tried on 133 lists of pairs** from the neighbouring folders, neither rule gives more than 7 of 47. No other telegram in these codes is known to us.

A second telegram named 新演密 or 須密 would be the real test. The rules are frozen here for that purpose.

## How it was copied

Two AI readers (Claude) for each page copied separately, with no rule, no table, no item number, no sender and no code name. A third read the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| page | places | same group | same character | digits seen by both, equal |
|---|---|---|---|---|
| 00011-002, page 3 | 100 | 98 | 95 | 382 of 383 |
| 00011-002, page 4 | 92 | 91 | 78 | 366 of 366 |
| 00011-003, page 3 | 96 | 95 | 94 | 379 of 379 |

- **Page 4 of 00011-002 is not whole.** Our captures stop above the last line or lines: 19 lines were copied, the 19th half hidden, and the signature is not seen.
- **On page 3 of 00011-002 the character stands to the left of its group from line 4 on, elsewhere to the right.** Pairs follow the order in the line. In line 10 one character could belong to either of two groups.
- The character stands beside its number, so the numbers were not copied blind to the characters. Some cursive characters were settled partly from the sense.
- One reader noticed that a group came back elsewhere on the page. The places were marked doubtful.
- The images were cropped by a separate agent. A pale watermark stays across the writing, and on page 4 of 00011-002 fragments of the printed caption and shelfmark. The folders given to the readers had neutral names.
- **No person has checked the copies.** The readers are one model family and can share an error.
- The writer of the rules never opened the images, but had seen the characters of both sheets, without their groups, to check the reading order. No group of a second half was seen before the rules were hashed.

## What this does and does not say

- Address and signature are in the public code: 10 of 13 and no signature seen on 00011-002, 9 of 10 and 5 of 5 on 00011-003. At the head of 00011-002 our pairing slips by one place: 急 is put on 3499, the public number of 火. This is outside the body and changes no count above.
- The messages were readable without this work, since the plaintext stands on the sheets. The running text is not given.
- Prior mention: at commit 8cf6ad478f0 neither the item numbers nor 鄧演達 occur in `targets/`, `research/`, `catalogue.json` or `leads.json`. The printed literature was not searched.
- Known to the writer beforehand, from the request: sender, dates, layout, the subject of 00011-002, and a doubtful sight of its code name.

Protocol `cd647439733e88b9cafec43e0559a9bd904b39a1ce10eebaf628534c5fd6f6ab`; addendum for the second sheet `333ed62c311714796abe1cd5f83c467bf15125b95759d4edf3e350a8357f18fa`; note before measure 2 `9a19c27ed8b5eb10f01dbb52797d0773ecc76c9e85ce4f73b3cb7b7b6eb01b04`; candidate rules `4c5be36fdacd379be73f44400cd3047c0a83d4d0eb319483ff9f1935a2fa076c` and `ab2cf34c4b4b2ae543d70fe747cf75fd6f2452d81a4908dc24f6916e038f4a09`. These are local hashes with no outside timestamp.

## Files

- `pairs.tsv`: the pairs sorted by group within each part, at least two digits settled, `?` for a digit not settled. `case` marks the cases of measure 1, `new_in_half_2` those of measure 2. Common variant forms are written as one character.
- `key.tsv`: the two candidate rules as frozen, with the places of each half that agree with the written page or differ from it.
- `replay.py`: recounts the figures. 30 of the 36 frozen rules, the rules learned by program, the comparison of the copies and the 133 lists are not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
