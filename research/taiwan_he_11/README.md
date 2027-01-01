# Three telegrams of 何應欽, 25 November to 7 December 1926 (002-020100-00011-006, -007, -009): the frozen rule of 戰密 passes on one and misses the bar on two

國史館 / Academia Historica, Taipei, volume 002-020100-00011 (series 革命文獻). The catalogue gives 何應欽 as sender and 蔣中正 as addressee. A decoder of the time wrote one Chinese character on or beside each four-digit group, so the sheets hold both the cipher and its plaintext.

**In one line.** Forty-two entries (rules, candidate rules and one additive key) written earlier for other telegrams were frozen and applied without any adjustment. Only **戰密** comes near. On -006 it **passes** on two separate copies (79 of 91 characters, then 80 of 92), each time by one character. On -007 (88 of 118, 0.746) and on -009 (39 of 58, 0.672) it is far above chance but under the bar of 0.85: **failed**.

## The measure

The protocol was hashed before any image was opened. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted first. Each telegram is a separate test; no joint count was planned and none was made.

| item | date (catalogue) | words announced on the form | 戰密 | best shuffle | best other rule | |
|---|---|---|---|---|---|---|
| 006, first copy | 25 Nov 1926 | 220 | **79 of 91** (0.868) | 0.044 | 0 of 91 | **passed**, one character above the lowest passing score |
| 006, second copy | | | **80 of 92** (0.870) | 0.054 | 0 of 92 | **passed**, by the same margin |
| 007 | 4 Dec 1926 | 240 (middle digit unsure) | 88 of 118 (0.746) | 0.042 | 4 of 118 | **failed** |
| 009 | 7 Dec 1926 | 96 | 39 of 58 (0.672) | 0.052 | 1 of 58 | **failed** |

| 戰密, all places of the body | three digits or more | whole groups |
|---|---|---|
| 006, first and second copy | 151 of 175, 152 of 175 | 117 of 137, 122 of 137 |
| 007 | 146 of 189 | 98 of 130 |
| 009 | 47 of 67 | 26 of 40 |

- **The second copy of -006.** The protocol asked for one when the count is within one case of the bar. By its formula the margin was 1.65 cases, so none was due; by the lowest passing score (78) it was one. The stricter reading was taken, in an addendum hashed before the second copy, with one recount and no third copy. 90 characters are counted in both copies; 78 agree in the first and 79 in the second. The two copies use the same images and are not independent evidence.
- **Same number, same character, with no rule.** Tables number → character made from other telegrams in 戰密 agree at 34 of 39 places of -006 (#5786), 14 of 14 (#5797) and 14 of 14 (#5761); on -007 at 17 of 18, 8 of 8 and 18 of 18; on -009 at 10 of 11 (#5786). Some of these counts are too small for a verdict, and one has a high best shuffle (0.857).
- **What was planned after a failure.** For -007 and -009 the body was cut into halves; a program chose one form among 18 on the first half, learned its tables there, and tried them on the new characters of the second: 15 of 24 and 8 of 12, both **failed**. This is exploratory.

## The rule of 戰密

It is not new: `targets/gemi1927/zhanmi_018` gives it, and #5761, #5797 and #5800 tried it on other telegrams. Take the public number *n* of the character and split *n* - 1 into page (two digits), tens and units.

- Page *p* becomes *p* div 9, then *p* mod 9 + 1; below page 9 it becomes 09 - *p*.
- Tens 0 to 9 become 0 7 5 9 3 6 8 1 4 2; units 0 to 9 become 0 9 7 5 3 2 4 6 8 1.

Example: 軍 is 6511, so 6510: page 65 gives 73, tens 1 gives 7, units 0 gives 0: 7370, as on -006.

## The 42 entries

| rules | from |
|---|---|
| 東密 | #5754; also #5763, #5764, #5769 |
| 師密, 戰密, 希密 | #5761; 希密 also #5781 |
| 和密 (page table of 00007-005, and with the pages added later), 新和密 | #5757 |
| 俊密, 中密 | #5763, #5764 |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, and the rules of items 00007-002, -006, -009, -010, -019, -020, -023, -039 | earlier in this series |
| public code, no change | `targets/sunyatsen` |
| candidates and exploratory tables: 介密, 滌密, 禧密 (#5786); 學密, two states (#5787); 黨密, 52 pages (#5785); 勝密, two states; 傑密; 會密; 新演密; 須密; two more from a neighbouring folder, not published yet | |
| additive key 花落知多少 | `research/taiwan_0046_009` |

The telegrams of 薛岳 (#5764), 葉楚傖 (#5775), 朱培德 (#5769) and 唐生智 (#5791) bring no rule of their own.

## Why -007 and -009 miss, seen after the measures

- **Mostly one digit.** Of the 43 places of -007 that do not fit, 28 differ by one digit; of the 20 of -009, 16 do. On -006 it is 16 of 24.
- **2 for 3.** At 9 of the 28 places of -007 the copy has 2 where the rule gives 3. The readers had warned, before any measure, that 2 and 3 are hard to tell apart in this hand. The two readers gave the same value for 729 of the 748 digits both saw on -007 and for 281 of 282 on -009. Agreement between them does not exclude a shared misreading.
- Even if all nine were misreadings, -007 would stay under the bar (155 of 189 places). Nothing was corrected and nothing was recounted.
- *Hypothesis.* Slips of the clerk or of the operator, and misreadings of ours on small and pale images, could explain the single digits. Places that differ by three or four digits (6 on -007, 1 on -009, 6 on -006) are of another kind: wrong characters, or groups the decoder guessed.
- On -006 the numbers 7065 and 6055 stand at four places, for 淵 three times and 耕 once, in what looks like a personal name. The rule gives neither number for any public character. We do not know why.

## What this suggests

- **Fact.** The name of the code was copied as 戰 and 密, just before the body, on all three sheets. The digits settled there are 2?69 and 1??8 on -006, 2??9 and 1??8 on -009, and only the first digit of 密 on -007. They are those of the public numbers 2069 and 1378 wherever they can be seen. Neither the name nor its number entered the measure.
- **Analysis.** The simplest account is one code, 戰密, on the three sheets, as on 00009-032 of the same day as -006 (#5800). The bar supports this for -006. For -007 and -009 it does not allow us to say it.
- With #5797 and #5800, 戰密 now passes on some telegrams of 何應欽 and misses the bar on others, each time far above chance.

## Same day, same place: -006 and 00009-032

Both are dated 25 November 1926 from 泉州 in the catalogue. They were compared only after the measures, and never counted together. **They are two different messages.** One reports talks with an envoy of the navy, the other troop movements. The two bodies share no run of more than two characters. The longest common subsequence is 20 characters for bodies of 187 and 226 places; between -006 and three other telegrams of #5800 it is 9 to 16. 17 whole numbers stand on both sheets, each time with the same character.

-007 has 17 whole numbers in common with 00009-032 (16 with the same character), and -009 has 10 (9).

## How it was copied

Two AI readers (Claude) for each page copied separately, with no rule, no table, no item number, no sender and no code name. A third, for each page, looked at the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| item | places aligned | same group | same character | whole groups in both copies, identical | seen by the third |
|---|---|---|---|---|---|
| 006, first copy | 221 | 195 | 217 | 132 of 134 | 29 |
| 006, second copy | 221 | 183 | 217 | 131 of 131 | 39 |
| 007 | 237 | 167 | 234 | 114 of 118 | 71 |
| 009 | 100 | 66 | 88 | 35 of 35 | 38 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it. Two of the third readers said that a public number came to mind on a few places of the address, which is outside the body.
- **The numbers were not copied blind to the characters**, which stand on them or beside them. Some characters were recognised partly from the sense.
- One reader of -007, page 3, compared the shape of some digits between places with the same character. Those groups were marked doubtful.
- The alignment of the two copies made one place too many on -007 and three on -009, all of them left empty.
- On page 4 of -007 the right edge of the sheet is at the edge of our capture, and the last characters of some lines are cut. On -009 a blackened character shifts four characters of one line; they were paired in order.
- The images are small screen captures. The readers got crops without the notice of the site, in folders with neutral names (`copie-lot-s8`, `-m6`, `-e9`, `-d6`). A pale watermark, part of the seal of the archive and the mouse pointer stayed on them. The signature shows part of the sender's name.
- On -009 the form shows a date that both readers took as 10/11; the signature has 虞, the 7th, which agrees with the catalogue.

## Protocol

Known to the writer from the request, before the protocol: items, sender, dates, places, about 220 words for -006, and that 戰密 was thought likely. -007 and -009 were announced while -006 was being copied; each has an addendum hashed before its images were opened and before -006 was measured. The writer saw reduced images to crop them, with the site's notice beside those of -006 (sender and a one-line summary), and caught sight of some pairs, 軍 near 7370 among them. The images of -007 and -009 were first seen after the measure of -006. The writer did no copying and settled nothing by hand. One run for each telegram, and one recount for the second copy of -006.

Protocol `cf2d70587e8436bf64ad530a99c2f5d64721d3638040f85250645f8ca1b37b7c`; addendum 1 (-007) `32613fe2a07cdc7dde89983515955fbce83b9911a8f703dc3e6ca680768fafe2`; addendum 2 (-009) `9a6ab0dad66b0b1b361b63e75fa5cd5f51b653ac69120f0e531615124400d796`; addendum 3 (second copy of -006, written after its first measure) `f97154bcb78a0206ad106b96eeb29782d6b1c1a6e0e36b3bfc3b119db373d3eb`. These are local hashes with no outside timestamp.

Prior mention: at commit 8cf6ad478f0 none of the three item numbers occurs in `targets/`, `research/`, `catalogue.json` or `leads.json`, nor in the commits of the pull requests cited here. 何應欽 occurs in `research/asia_sinica/hits.jsonl` and in a file on Tokyo 1932, about other items. The printed literature was not searched. The messages could be understood without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group within each item, copy and part, at least two digits settled, `?` for a digit not settled. `case` = 1 marks the pair counted for its character. Common variant forms are written as one character.
- `replay.py`: recounts the figures. Five of the 42 entries are written in it; the others, the tables number → character, the halves and the comparison with 00009-032 are not recounted.

No table is proposed, so there is no `key.tsv`. The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
