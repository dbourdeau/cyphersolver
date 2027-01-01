# Two telegrams of 李濟琛, 18 and 24 December 1926 (002-020100-00011-014, -015): the frozen rule of 戰密 passes on the long one (182 of 209) and misses the bar on the other (79 of 96)

國史館 / Academia Historica, Taipei, volume 002-020100-00011 (series 革命文獻). The catalogue gives 李濟琛 as sender and 蔣中正 as addressee. A decoder of the time wrote one Chinese character on or beside each four-digit group, so the sheets hold both the cipher and its plaintext.

**In one line.** Forty-two rules and tables written earlier for other telegrams were frozen and applied without any adjustment. Only **戰密** fits. It **passes** on -015 (392 words announced; 182 of 209 characters, 0.871, best shuffle 0.024) and **fails** on -014 (160 words; 79 of 96, 0.823; bar 0.85).

## The measure

The protocol was hashed before any image was opened, with 戰密 named as the main rule. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted first. One run for each telegram, one verdict for each.

| item | date (catalogue) | words announced | 戰密 | best shuffle | best other rule | |
|---|---|---|---|---|---|---|
| 015 | 24 Dec 1926 | 392 | **182 of 209** (0.871) | 0.024 | 1 of 210 | **passed**, 4.35 cases above the bar |
| 014 | 18 Dec 1926 | 160 | 79 of 96 (0.823) | 0.042 | 2 of 96 | **failed**, 2.60 cases below |

| 戰密, descriptive | all places, three digits or more | whole groups only | digit by digit |
|---|---|---|---|
| 015 | 301 of 345 | 282 of 322 | 1273 of 1357 |
| 014 | 94 of 115 | 59 of 66 | 371 of 411 |

- Neither result stands within one case of the bar, so the second copy planned for that situation was not made.
- **Both together:** 261 of 305 (0.856, best shuffle 0.023), on the bar by less than two cases. This sum was announced in the addendum before any image was opened. It is descriptive and changes neither verdict.
- Of the 96 characters of -014, 52 are not among the cases of -015: 40 of these agree.
- **Same number, same character, with no rule.** Tables number → character made from other telegrams in 戰密 agree at 117 of 125 places of -015 (table of #5800, best shuffle 0.072), 56 of 58 (#5786), 27 of 27 (#5761), 26 of 28 (#5797) and 12 of 13 (#5793); on -014, at 25 of 25 (#5800), the others having fewer than 12 places. Tables of other codes agree at no place, but for one place out of one in a table of 閻錫山. One more table, from a folder not published yet, is left out here. These tables rest on the same code as the rule and are not a second proof of it.

**What was planned after a failure.** For -014 the body was cut into halves; a program chose one form among 18 on the first half, learned its tables there, and tried them on the second: 18 of 24 new characters (0.750, best shuffle 0.042), **failed**. This is exploratory.

## The name of the code

Both readers of each sheet copied **戰** and **密** at the end of the address. The digits they could settle are `??69 ???8` on -015 and `2??9 15?8` on -014; the public code has 戰 2069 and 密 1378. The second group of -014 does not agree with 1378: we do not know whether the sheet or the copy is wrong. The name was noted before the measure and is not inferred from it. It decided nothing.

## The rule of 戰密

It is not new: `targets/gemi1927/zhanmi_018` gives it, #5761 tried it on 002-020100-00010-010, just under the bar, and #5797 and #5800 on telegrams of 何應欽. Take the public number *n* of the character and split *n* - 1 into page (two digits), tens and units.

- Page *p* becomes *p* div 9, then *p* mod 9 + 1; below page 9 it becomes 09 - *p*.
- Tens 0 to 9 become 0 7 5 9 3 6 8 1 4 2; units 0 to 9 become 0 9 7 5 3 2 4 6 8 1.

Example: 軍 is 6511, so 6510: page 65 gives 73, tens 1 gives 7, units 0 gives 0: 7370, as on -015.

## The 42 entries

| rules | from |
|---|---|
| **戰密** (main rule), 師密, 希密 | `targets/gemi1927/zhanmi_018`, #5761; 希密 also #5781 |
| 東密 | #5754; also #5763, #5764, #5769 |
| 和密 (item 00007-005), the same with the pages of 陳儀, 新和密 | #5757 |
| 俊密, 中密 | #5763, #5764 |
| 介密, 滌密, 禧密 (candidates) | #5786 |
| 勝密 (candidate), and with page 46 | #5794 |
| 黨密 (candidate, 52 pages only) | #5785 |
| 學密 (candidate, two forms), 傑密 (candidate) | #5787, #5793 |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, and the rules of items 00007-002, -006, -009, -010, -019, -020, -023, -039 | earlier in this series |
| five exploratory tables: 會密, 新演密, 須密 and two others | neighbouring folders |
| public code, no change; additive key 花落知多少 | `targets/sunyatsen`; `research/taiwan_0046_009` |

On each telegram, every entry but 戰密 gives 0, 1 or 2 agreements. The telegrams of 葉楚傖 (#5775) and 唐生智 (#5791) bring no rule of their own.

## What this suggests

- **Fact.** On both sheets 戰密 is far above every shuffle and every other rule, including on the one where the bar is missed.
- **Fact.** -015 is the largest sample tried so far under this rule in this series: 209 characters, against 136 on 002-020100-00009-022 (#5800). The rule was written on other telegrams, before this one was opened.
- **Analysis.** The simplest account is that 李濟琛 used, in December 1926, the same 戰密 as 何應欽 and others: a code shared by several commanders, not a private one. The pass on -015 supports this. -014 alone does not establish it.
- **Analysis, after the measure.** On -014 whole groups agree better (59 of 66) than groups with one digit hidden (35 of 49). In three of the 17 cases that fail (各, 其, 將), the three digits copied are the last three the rule gives, set one place too far left: the readers may have put the hidden digit at the wrong end of the group, a doubt both noted elsewhere on this page. Nothing was corrected and the verdict stays.
- **Analysis, after the measure.** On -015, 23 of the 44 places that do not fit differ by one digit. Some of the others may come from the character rather than the digits. On page 4, line 8, after a group that was struck out, 政, 治 and 部 stand one group too late for the rule: 3579 is what it gives for 治, and `756?` fits 部. The decoder may have shifted them there, or our copy.
- 職, first character of the signature, stays in the body under our cutting rule and counts as a miss on -015 although it belongs to the public code there.
- **We do not know** what the other misses are: slips of the clerk, of the operator, of the decoder or of our copy.
- Address and signature are in the public code: 8 of 9 and 5 of 5 places with three digits or more on -015, 4 of 5 and 3 of 4 on -014.

## How it was copied

Two AI readers (Claude) for each page copied separately, with no rule, no table, no item number and no sender's name. A third, for each page, looked at the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| item | places | same group | same character | whole groups in both copies, identical | seen by the third | whole pairs settled |
|---|---|---|---|---|---|---|
| 015 (4 pages) | 391 | 365 | 371 | 333 of 337 | 43 | 331 |
| 014 (2 pages) | 161 | 111 | 154 | 57 of 58 | 53 | 68 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it. The third reader of page 3 of -014 reported that some public numbers came to mind on common characters of the first lines, mostly in the address.
- **The numbers were not copied blind to the characters**, which stand on them or beside them. Several very cursive characters were recognised partly from the sense.
- On -015 the first three lines, mostly the address, are badly hidden by the ink; the rest is clear. On -014 the pencil is pale and the ink hides many last digits.
- The places include two or three words in Latin letters and, on -014, three paragraph numbers, which have no group.
- Our crop cut the foot of one character on page 3 of -014; the third reader had the whole foot of the page.
- The images are small screen captures. The readers' folders had neutral names. The mark of the archive's site stayed on some images, and the signature on the sheets shows the sender's name.

## Protocol

Known to the writer from the request, before the protocol: items, sender, dates, lengths, and that another pass had named 戰密 on both. He was also told that another pass may have copied part of the sheets; that copy was neither seen nor used. The foot of page 6 of -015 was added before the protocol was hashed. The writer opened the images only to crop them, after hashing and before the measures; he then saw the name on the sheets and the site's one-line notices.

Protocol `1c5a17512655ec91cd93c352eee8e3e1a972dddc152ef0e7ea2aaa6857357416`; addendum 1 (-014 and the joint count) `0934e664cbd2e90272c10f031fc7c1b874c7b31cd8331b2f5052d41c7b65a855`. These are local hashes with no outside timestamp.

Prior mention: at commit 8cf6ad478f0 neither item number occurs in `targets/`, `research/`, `catalogue.json` or `leads.json`. 李濟琛 occurs once, in `research/asia_sinica/hits.jsonl`. The printed literature was not searched. The messages could be understood without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group within each item and part, at least two digits settled, `?` for a digit not settled. `case` = 1 marks the pair counted for its character. Common variant forms are written as one character.
- `replay.py`: recounts the figures. Five of the 42 entries are written in it; the others, the tables number → character, the agreement of the readers and the split of -014 are not recounted.

No table is proposed, so there is no `key.tsv`. The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
