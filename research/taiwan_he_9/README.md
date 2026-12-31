# Four telegrams of 何應欽, 15 November to 22 December 1926 (002-020100-00009-022, -023, -032, -037): the frozen rule of 戰密 passes on two, fails on one, and one stays open

國史館 / Academia Historica, Taipei, volume 002-020100-00009 (series 革命文獻). The catalogue gives 何應欽 as sender and 蔣中正 as addressee. A decoder of the time wrote one Chinese character on or beside each four-digit group, so the sheets hold both the cipher and its plaintext.

**In one line.** Thirty-three rules written earlier for other telegrams were frozen and applied without any adjustment. Only **戰密** fits: it **passes** on -032 (110 of 123 characters; 111 of 124 with a row copied later) and -037 (34 of 36), **fails** on -022 (103 of 136; 105 of 139 with the row copied later; bar 0.85), and on -023 it passes on a first copy by a third of a case (36 of 42) and fails on a second (40 of 49), so -023 is **not settled**.

## The measure

The protocol was hashed before any image was opened. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted first. Each telegram is a separate test.

| item | date (catalogue) | place, words | 戰密 | best shuffle | best other rule | |
|---|---|---|---|---|---|---|
| 022 | 15 Nov 1926 | 漳州, 245 | 103 of 136 (0.757) | 0.029 | 1 of 136 | **failed** |
| 022, with the added row | | | 105 of 139 (0.755) | 0.029 | not run | **failed** |
| 023, first copy | 17 Nov 1926 | 漳州, 105 | 36 of 42 (0.857) | 0.071 | 2 of 42 | passed, by 0.3 of a case |
| 023, second copy | | | 40 of 49 (0.816) | 0.082 | 2 of 49 | **failed** |
| 032 | 25 Nov 1926 | 泉州, 268 | **110 of 123** (0.894) | 0.033 | 1 of 123 | **passed** |
| 032, with the added row | | | **111 of 124** (0.895) | 0.032 | not run | **passed** |
| 037 | 22 Dec 1926 | 福州, 157 | **34 of 36** (0.944) | 0.139 | 0 of 36 | **passed** |

| 戰密, all places of the body | three digits or more | whole groups |
|---|---|---|
| 022, before and after | 162 of 209, 164 of 213 | 72 of 98, 74 of 102 |
| 023, first and second copy | 51 of 60, 59 of 70 | 25 of 30, 32 of 40 |
| 032, before and after | 201 of 224, 208 of 232 | 186 of 207, 193 of 215 |
| 037 | 52 of 56 | 19 of 20 |

- **The added row.** The last row of page 4 of -022 and of -032 was hidden under the banner of the site in the first images. New images show it: 8 groups on -032, 4 on -022. It was copied by new readers and each item was recounted once with 戰密 only, under an addendum hashed before the new images were opened. The places copied earlier were not changed. Both verdicts stay the same. The other rules were not part of the recount; `replay.py`, extended afterwards, gives 0 or 1 agreement for the four it holds.
  - On -032, 7 of the 8 added places agree. The other is 向, 0352 where the rule gives 0342; 向 already had its case. The one new character, 齊, agrees.
  - On -022, 2 of the 4 agree: 工 and 人. 作 is 0864 where the rule gives 0863, and 治 is 4579 where it gives 3579. 治 already missed on page 5 (457?), with the same first digit; its case moves to the added row, which comes first in the text.
- **The second copy of -023** was planned in the protocol for any margin of one case or less. Its addendum allowed one recount and no third copy. Both results stand; neither replaces the other. 41 characters are counted in both copies, and each copy gives 35 of them. The difference comes from the characters that only one copy could settle: 1 of 1 in the first, 5 of 8 in the second.
- **-037 rests on 36 characters** of a message of 157 words: the ink hides most of its digits, and only 21 whole groups are settled.
- **Same number, same character, with no rule.** Tables number → character made from other telegrams in 戰密, tried before the row was added, agree on -032 (38 of 38 places with the table of #5786, 24 of 25 with that of #5761) and on -022 (15 of 16, 13 of 14). On -023 and -037 there are too few common numbers for a verdict. Tables of other codes give no agreement.

**What was planned after a failure.** For -022, without the added row, the body was cut into halves; a program chose one form among 18 on the first half, learned its tables there, and tried them on the second: 24 of 39 new characters (0.615, best shuffle 0.022), **failed**. This is exploratory.

## The rule of 戰密

It is not new: `targets/gemi1927/zhanmi_018` gives it, and #5761 tried it on 002-020100-00010-010, just under the bar. Take the public number *n* of the character and split *n* - 1 into page (two digits), tens and units.

- Page *p* becomes *p* div 9, then *p* mod 9 + 1; below page 9 it becomes 09 - *p*.
- Tens 0 to 9 become 0 7 5 9 3 6 8 1 4 2; units 0 to 9 become 0 9 7 5 3 2 4 6 8 1.

Example: 軍 is 6511, so 6510: page 65 gives 73, tens 1 gives 7, units 0 gives 0: 7370, as on -032.

## The 33 rules

| rules | from |
|---|---|
| 東密 | #5754; also #5763, #5764, #5769 |
| 師密, 戰密, 希密 | #5761; 希密 also #5781 |
| 和密 (page table of 00007-005), 新和密 | #5757 |
| 俊密, 中密 | #5763, #5764 |
| 介密, 滌密, 禧密 (candidates) | #5786 |
| 黨密 (candidate, 52 pages only) | #5785 |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, and the rules of items 00007-002, -006, -009, -010, -019, -023, -039 | earlier in this series |
| 勝密, 傑密, 學密 (candidates) | neighbouring folders, not published yet |
| public code, no change; additive key 花落知多少 | `targets/sunyatsen`; `research/taiwan_0046_009` |

On each of the five counts made before the row was added, every rule but 戰密 gives 0, 1 or 2 agreements. The telegrams of 薛岳 (#5764), 葉楚傖 (#5775) and 朱培德 (#5769) bring no rule of their own.

## What this suggests

- **Fact.** On all four sheets 戰密 is far above every shuffle and every other rule, including on the two where the bar is not safely met.
- **Fact.** The name before 密 was settled as 戰 on -023 and -032. On -037 both readers noted 戰 in the left margin, without a group. On -022 the character was not settled; its group ends in 69, as 戰 (2069) does.
- **Analysis.** The simplest account is one code, 戰密, on the four sheets, unchanged from 15 November to 22 December 1926, about five weeks. The two passes, 25 November and 22 December, support this for the later part of the period. For 15 and 17 November the bar does not allow us to say it.
- **We do not know why -022 falls short.** Of its 49 places that do not fit, 28 differ by one digit, which a slip of the clerk, of the operator or of our copy could explain; 21 differ by two digits or more, against 5 of 232 places on -032. The added row does not explain it: two of its four places miss, by one digit each. The misses run through both halves of the message. Some of the characters may be wrong rather than the digits: on one line the readers were unsure which character goes with which group. A decoder of the time guessing at damaged groups is also possible.
- On -022 our cutting rule left the signature 應 and 欽 inside the body, where they count as two misses though they do not belong to the private code. Without them the count would be 103 of 134 (0.769) before the added row and 105 of 137 (0.766) after it, still under the bar.
- 第 stands three times on -023 as 5715, where the rule gives 5115. The same slip three times, or a different number: we cannot tell. Nothing was corrected.
- Address and signature are in the public code: 23 of 24 and 5 of 6 places with three digits or more.

## How it was copied

Two AI readers (Claude) for each page copied separately, with no rule, no table, no item number and no sender's name. A third, for each page, looked at the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| item | places | same group | same character | whole groups in both copies, identical | seen by the third | whole pairs settled |
|---|---|---|---|---|---|---|
| 022 | 243 | 201 | 236 | 79 of 79 | 47 | 98 |
| 023, first copy | 105 | 69 | 99 | 27 of 27 | 40 | 31 |
| 023, second copy | 105 | 68 | 104 | 33 of 33 | 37 | 42 |
| 032 | 257 | 234 | 254 | 203 of 205 | 26 | 215 |
| 037 | 157 | 118 | 154 | 14 of 14 | 42 | 21 |
| 032, foot of page 4 | 24 | 19 | 24 | 18 of 21 | 5 | 23 |
| 022, foot of page 4 | 20 | 18 | 20 | 18 of 19 | 2 | 19 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.
- **The numbers were not copied blind to the characters**, which stand on them or beside them. Some characters were recognised partly from the sense.
- The two copies of -023 use the same images. They are not independent evidence.
- **The foot of page 4** was copied again in full from the new images: two rows already copied, then the added row. The new readers did not know that a first copy existed, or which row mattered. The two rows serve as a check only. All 32 characters are the same in both copies, and 117 of the 118 digits settled in both. The difference is 頃 on -032: 8206 in the first copy, which is what the rule gives, and 8306 in the new one. The first copy was kept, as planned; with the new value the count would be 110 of 124 (0.887), still a pass.
- On the added row of -032 the mouse pointer touches the character 灰 and the first digit of the next group. That digit and the first digit of the second group were settled by the third reader, who marked both as doubtful.
- The images are small screen captures. The readers' folders had neutral names, but a pale watermark of the account holder stayed on the images, and the signature on the sheets shows part of the sender's name.

## Protocol

Known to the writer from the request, before the protocol: items, sender, dates, places, lengths, and that 戰密 was thought likely. -022 and -037 were announced while the work was being prepared; each has an addendum hashed before its images were opened and before anything was copied or measured. The writer saw all the images, to crop them, with the site's notice beside them (sender and a one-line summary), before the measures. He saw the name 戰 on the sheets while doing so. One run for each telegram. For the added row the writer already knew the first counts, the list of misses and the text on either side; he saw the new images to crop them, but copied and settled nothing by hand. The recount gave a margin of more than one case on both items, so no second copy was made.

Protocol `2df40898065b0ea26127f221b96de94e9c0213176b9d0660311ac7b737457edf`; addendum 1 (-022) `b27cad43292ada1feb093e1e5b4b217081f462cbc93fc3b11bca60dbfbd014ae`; addendum 2 (-037) `da1e189eff692b241501eada8d58dcb94d93c40c457059768cd81ac66af4d21f`; addendum 3 (second copy of -023, written after the first measure) `c76d0eed46927881e78a4aa47894d839c4d08cb50983c19d94b960bcd59bcc21`; addendum 4 (foot of page 4 of -022 and -032, written after those measures) `021ba0681a9eaaf89e9f5feba3504017380b803ab2e2d2f52b0d24515b310730`. These are local hashes with no outside timestamp.

Prior mention: at commit 8cf6ad478f0 none of the four item numbers occurs in `targets/`, `research/`, `catalogue.json` or `leads.json`. 何應欽 occurs in `research/asia_sinica/hits.jsonl` and in a file on Tokyo 1932, about other items. The printed literature was not searched. The messages could be understood without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group within each item, copy and part, at least two digits settled, `?` for a digit not settled. `case` = 1 marks the pair counted for its character. Copy `1b` is the added row; where it has a case for a character that also has one in copy 1, it replaces it in the count after. Common variant forms are written as one character.
- `replay.py`: recounts the figures, before and after the added row. Five of the 33 rules are written in it; the others, the tables number → character and the split of -022 are not recounted.

No table is proposed, so there is no `key.tsv`. The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
