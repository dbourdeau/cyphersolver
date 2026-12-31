# Three telegrams of September 1926, 程潛 and 魯滌平 (002-020100-00008-014, -017, -047): no frozen rule fits; a candidate rule for 新軍密

國史館 / Academia Historica, Taipei, volume 002-020100-00008 (series 革命文獻). The senders and dates are those of the catalogue, as given to us. On each form a decoder of the time wrote a Chinese character on most four-digit groups, so the sheets hold both the cipher and its plaintext.

**In one line.** Thirty-eight rules and one additive key, written for other telegrams and applied without adjustment, **all fail** on the three sheets. A rule written on item 047 alone was then tried on item 017, which names the same code: **59 of 69** new characters on a first copy, exactly the minimum needed, and **60 of 71** on a second copy, **one short**. By the rule fixed beforehand it is **not confirmed**. It is given as a candidate for 新軍密.

| item | sender, date | name of the code on the sheet | cases | best frozen rule | best shuffle for it | |
|---|---|---|---|---|---|---|
| 014 | 程潛, 通城, 2 September | ?軍密: 2??? with a sign not settled, 6??? 軍, 1??8 密 | 35 | 俊密, 4 (0.114) | 0.057 | **failed** |
| 017 | 程潛, 3 September | **新軍密**: 2450 新, 6511 軍, 1378 密 | 83 | 俊密, 10 (0.120) | 0.024 | **failed** |
| 047 | 魯滌平, 19 September | 新軍, then 13?? with a sign not settled | 109 | 俊密, 5 (0.046) | 0.009 | **failed** |

The names were taken from the address before any measure of a learned rule. They are never inferred from a count.

## The frozen rules

A case is one character, at its first place in the body with at least three digits settled. It agrees when every settled digit is the one the rule gives. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. Each item was measured alone, once. No result is within one case of the bar.

- **Rules already proposed or published:** the public code; 東密 (#5754, #5763, #5764); 師密 (#5754, #5761); 戰密, 希密 (#5761, #5781); 和密, 俊密 (#5763), 中密, 傑密 (#5793), 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密; the rules of items 00007-019, -020, -023, -039, -002, -006, -009, -010; the additive key 花落知多少.
- **Candidates, tried apart:** 介密, 滌密, 禧密 (#5786); 學密 in two forms (#5787); 黨密 (#5785); 勝密 (#5794); 新和密; 和密 with more pages; and three other candidate rules of this project, for 會密, 新演密 and 須密. The last two appeared during the work: they were added after the readers had opened the images, before any value was seen by the writer.
- Every rule not named in the table gives 2 characters at most.
- Tables number → character from other telegrams were tried beside them. None reaches 12 common numbers with a sheet.

**Stability in time.** 程潛 used 東密 in January and March 1927 (#5786: 73 of 100 and 50 of 64, both under the bar). In September 1926 東密 gives **0 of 35 and 0 of 83**. *Analysis*: he had another code four months earlier. This says nothing against the rule of 東密.

## The candidate rule for 新軍密

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

| part | written |
|---|---|
| page | p + 51 up to 48; p - 48 from 49 on |
| tens 0 to 9 | 0 8 6 4 2 9 7 5 3 1 |
| units 0 to 9 | 2 4 1 8 6 3 9 5 7 0 |

Example: 部 is 6752, so 6751: page 67 gives 19, tens 5 gives 9, units 1 gives 4: 1994, as on 047.

It was written by hand from the pairs of 047 only and hashed before it was counted on any other sheet (`dd5ef63e0708f1867cb36e8adb9f16ca247d066ef2f74a544b34411fc703dca2`). The table of tens is that of 平密 and 俊密; that of units is not in the rules listed above.

| measured on | planned? | characters absent from 047 | best shuffle | | all characters |
|---|---|---|---|---|---|
| 017, first copy | written down before the count, after addendum 1 | **59 of 69** (0.855) | 0.029 | passes at the minimum | 72 of 83 (0.867) |
| 017, second copy | addendum 4 | **60 of 71** (0.845) | 0.042 | **fails by one** | 75 of 86 (0.872) |
| 014 | outside the plan: its code name is not settled | 20 of 25 (0.800) | 0.080 | fails | 28 of 35 (0.800) |

**Conclusion fixed before the second copy:** passed only if both copies pass on the new characters. They do not. **The rule passed on the first copy and is not confirmed by the second.**

The planned measure used tables learned by program on 047, with no formula, so they are silent on unseen pages: 36 of 48 new characters of 017 (0.750, best shuffle 0.035), **failed**; 38 of 49 on the second copy, **failed**.

Also planned, learning on one half of an item and measuring new characters of the other half: 27 of 30 on 047 (0.900, best shuffle 0.059), above the bar by one case; 5 of 6 on 017 and 2 of 5 on 014, too few for a verdict. The tables of 047 on 014, outside the plan: 17 of 20, exactly the minimum. These two results stand within one case of the bar and were not copied again: **no firm verdict**.

## What this suggests (analysis)

- **017 and 047 share one code.** The names agree, and the rule written on one gives about 85 of 100 new characters on the other, against 4 for the best shuffle.
- **014 probably uses it too**: 28 of 35 characters. Its first sign is not settled, so we do not write the name as a fact.
- **新軍密 was held by several commanders.** Two senders appear here.
- **A third sender, seen afterwards.** Item 002-020100-00002-011 of 李濟琛 (23 August 1926) is described in #5794 as 軍密, a code that no rule there fits. Its published pairs also have 2450 新 in the address, just before 65?? 軍 and 1378 密. Without any change, the candidate rule agrees with **23 of its 26** cases (best shuffle 0.192); 17 of 20 among characters absent from 047. Both are exactly the minimum. This was found by trying the rule on 174 lists of pairs: it is **not a planned test**.

## Why it misses, seen after the measures. Nothing was corrected.

- **On 047 itself the rule fits 113 of 149 places only.** For several misses the group belongs to a character of similar shape: 6568, copied three times with 當, is the group of 尚; 2019, copied with 銳, that of 銑; 5252, with 未, that of 來; 6695, with 冊, that of 州. *Hypothesis*: our copy misread some characters.
- 20 of these 36 misses, 9 of 14 on 017 (first copy) and 3 of 7 on 014 are one digit away.
- On 017, six new characters miss in both copies: 帛, 約, 中, 武, 並, 第. Nine places contradict each other between the two copies: 574? / 514? (之), 077? 達 / 蓬, 538? / 588? (俱), 52?? / 54?? (全), 513? 八 / 人, 5749 / 5149 (之), 817? 紅 / 江, 038? 賊 / 職, 57?? / 514? (之). 142 of 172 places are identical, hidden digits included.

A further telegram named 新軍密, or a better image of these three, would be the real test. The rule is frozen here for that purpose. (Maintainers' note, 31 December 2026: the same rule was written separately from 00008-011 in `research/taiwan_zhu_peide` and from 00003-013 in `research/taiwan_li_zongren_3`. The rule of this folder gives 89 of 104 and 67 of 84 on those two sheets.)

## How it was copied

For each copy two AI readers (Claude) worked separately, with no table, rule, item number, sender or date; a third read the places in dispute, in doubt or with a hidden digit, without being told the values. A digit or a character is settled by two readings out of three. Twelve readers in all.

| | places | same group | same character | digits seen by both that agree | read a third time |
|---|---|---|---|---|---|
| 014 | 101 | 67 | 98 | 248 of 253 | 79 |
| 017, first copy | 172 | 133 | 167 | 478 of 480 | 140 |
| 017, second copy | 172 | 134 | 166 | 491 of 498 | 145 |
| 047 | 191 | 144 | 167 | 579 of 588 | 98 |

- **No person has checked the copies.** The readers are one model family and can share an error.
- **The brush covers many digits**, most often the last. Only 22 groups of 101 are whole on 014, 32 of 172 on 017. The images are small.
- The characters stand on the numbers, so the numbers were not copied blind to the characters. The sense helped with some cursive characters.
- One reader of 047 compared the shape of doubtful digits with other places, once under the same character (悉). The third reader of 047 says two of its places are not fully independent.
- The last row of page 4 of 047 and the foot of page 2 of 017 are cut in our captures.
- On 047 the program found no settled 密 and started the body after 鑒, so 新 and 軍 of the code name were counted in it. This gives the one agreement of the public code.
- The images were cropped so that neither the catalogue summary nor the shelfmark shows. A pencilled item number and our own pale watermark remain on the sheets. No refusal by a safety check was reported.

## Protocol

Known beforehand, from the request: item numbers, senders, dates, lengths, and a doubtful sight of 新軍密 on 017 and 047 by someone else; the readers were not told. Files hashed in this order:

- protocol, before the images of 014 were opened: `bebf9fc0a7f29e0cbe4e33fa4a777b3f34f8bfb25e35aa51d835e714c2ef24fb`;
- addendum 1 (017 and 047; 047, the longest, learns), before their images were opened: `7ed1a68deecdb37648184afb5dea9982e7fdfa41e04543fcd4e9e8679eebd22b`;
- addendum 2 (rules that appeared meanwhile), after the readers had opened the images and before any measure: `74c444b46c4cc7b950c633ab202a3e26d8201249997e2caad847d5e754470a77`;
- note 3, before any learning: `8279e555b3db4f84cd5e947c8bc31fa9ffb06893f26079446b65aa7c2e1dc6da`. It takes 新軍 as enough to treat 047 and 017 as one code, though 密 is not settled on 047, and it adds the formula written by hand, which addendum 1 had not foreseen;
- addendum 4 (second copy of 017): `cbd0a0fedac531ef951bc9c5d3dff476d91965caf020da37a7d2a91bc5b830a2`.

The writer never opened the images. Before the learning he saw the first and last places of each copy, to take the code names, and noticed similar numbers for 部 and 敵 on 017 and 047. These are local hashes with no outside timestamp.

Prior mention: at commit 8cf6ad478f0 the item numbers and the names 程潛, 魯滌平 and 新軍密 were not found in `targets/`, `research/`, `catalogue.json` or `leads.json`. The printed literature was not searched. The messages can be followed without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: settled pairs with at least two digits, sorted by group, `?` for a digit not settled, misses kept. `case` = 1 marks the place where a character counts; `new` = 1 a case absent from 047. Common variant forms are written as one character. The order on the forms is not given.
- `key.tsv`: the candidate rule, line by line, with the places that agree or differ on each item (first copies). `foretold` marks the 51 pages that 047 does not support; 18 of them agree on 017 or 014. All of it is **exploratory**.
- `replay.py`: recounts the figures of the candidate rule and of seven frozen rules. The other rules, the tables learned by program and the lists of other items are not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. No image is included. `research/README.md` is generated and was not rebuilt here. The archive asks whoever quotes to name the source: 國史館 / Academia Historica, Taipei.

Prepared with Claude agents, for Brice Dudout.
