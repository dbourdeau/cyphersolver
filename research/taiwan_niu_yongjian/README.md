# Two telegrams of 1926 that name 會密 (002-020100-00003-007 of 鈕永建, -003 of 劉驥): the frozen table of #5795 passes on a first copy, 77 of 89, is not confirmed by a second, 63 of 82, and fails on the other sheet, 12 of 20

國史館 / Academia Historica, Taipei, volume 002-020100-00003 (series 革命文獻). Senders, addressee (蔣中正) and dates are those of the catalogue, as given to us. A decoder of the time wrote a Chinese character on almost every four-digit group, so the sheets hold both the cipher and its plaintext.

**In one line.** The exploratory table of 會密 made from two telegrams of 黃紹竑 (#5795) was frozen and applied, without any change, to two telegrams of other senders that also name 會密. On 00003-007 it reaches the bar on a first blind copy, by one case, and misses it on a second. By the rule fixed beforehand it is **not confirmed**. On the visible page of 00003-003 it **fails**. It stays far above chance each time (best shuffle 0.200 or less), and the 43 other rules give 2 agreements at most.

| item | sender, date (catalogue) | cases | agree | best shuffle | |
|---|---|---|---|---|---|
| 00003-007, first copy | 鈕永建, 8 Aug 1926 | 89 | **77** (0.865) | 0.056 | reaches the bar, 76 needed |
| 00003-007, second copy | the same sheets | 82 | **63** (0.768) | 0.049 | **missed**, 70 needed |
| 00003-003, page 3 only | 劉驥, 24 Dec 1926 | 20 | **12** (0.600) | 0.200 | **failed**, 17 needed |

The table was made from telegrams of 31 January and 12 March 1927 (00002-048 and -054), so both items here are earlier, 00003-007 by almost six months.

## The measure

The protocol was hashed before any image of 00003-007 was opened, with 會密 named beforehand as the main test. A case is one character, at its first place in the body with three digits or more settled, for which the rule gives a group. It agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The cases were counted before the agreements. One run for each copy. The two items are two separate tests.

**Why a second copy.** The protocol asked for one at a margin of one case or less. 77 is one above the minimum. The program did not flag it, because 76 would still pass; we took the stricter reading before the second copy was made, and fixed the conclusion then: passed only if both copies pass. No third copy.

**The 44 rules**, all applied as they are, all reported:

| rules | 007, first copy | 007, second copy | 003 |
|---|---|---|---|
| **會密** (exploratory, #5795) | **77 of 89** | **63 of 82** | **12 of 20** |
| public code, no change | 0 of 92 | 0 of 85 | 0 of 20 |
| 東密 (#5754, #5763, #5764, #5769); 師密, 戰密, 希密 (#5761, #5781) | 0 | 0 | 0 |
| 和密 with 52 and with 57 pages, 新和密 (#5757); 俊密 (#5763); 中密 (#5764) | 0 | 0 | 0 |
| 京密 | 0 of 92 | 1 of 85 | 0 of 20 |
| rule of item 00007-009 | 1 of 48 | 1 of 45 | 0 |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 達密; rules of 00007-002, -006, -010, -019, -020, -023, -039 | 0 | 0 | 0 |
| candidates: 介密, 滌密, 禧密 (#5786), 學密 in two forms (#5787), 傑密 (#5793), 勝密 in two forms (#5794), 新演密, 須密 (#5796), 黨密 (#5785) | 0 | 0 | 0 |
| four candidate rules from the same project (A, B, C, D in `replay.py`; B is the rule of 新軍密, #5810, #5813, #5814) | 0, 0, 1, 1 of 92 | 0, 0, 0, 2 of 85 | 0 |
| additive key 花落知多少 (`research/taiwan_0046_009`) | 0 | 0 | 0 |

Every line but the first failed. The telegrams of 葉楚傖 (#5775), 唐生智 (#5791) and 何應欽 (#5797, #5800) bring no rule of their own.

**Descriptive counts for 會密**, announced beforehand, without a verdict:

| | 007, first | 007, second | 003 |
|---|---|---|---|
| all places, three digits or more | 104 of 121 | 91 of 116 | 13 of 21 |
| whole groups only | 37 of 44 | 27 of 29 | 5 of 9 |
| characters absent from the two telegrams of 黃紹竑 | 46 of 54 | 38 of 49 | 6 of 9 |
| last two digits alone | 51 of 59 | 39 of 52 | 7 of 13 |
| whole numbers shared with those two telegrams, same character | 8 of 9 | 9 of 9 | 2 of 2 |

## The name of the code

**Fact.** On both sheets 會密 is written out after 鈞鑒, 會 in its short form 会. All the readers copied it, and the writer saw it on the images after the measures. On 00003-007 the numbers under it are 258? and 1378; the public code has 會 2585 and 密 1378. On 00003-003 the numbers are almost hidden (???5, then nothing settled). The name was noted before each measure and is not inferred from it.

**Fact.** On 00003-007 the four groups before 蔣總司令 carry no character: 2232 6623 5887 3602. They are left open.

## What this suggests

- **Fact.** The table foretells 63 to 77 characters of 00003-007, some 60% of them absent from the telegrams it was made from; the best shuffle gives 5.
- **Analysis.** 會密 on these four telegrams is probably one code, held by at least three senders between August 1926 and March 1927. The measure does not establish it: the bar set in advance is not met by both copies.
- **Fact, seen after the measures.** The two copies of 00003-007 have 70 cases in common. 59 agree in both, 2 in the first only (百, 方), 1 in the second only (多), 8 in neither (孫, 租, 共, 取, 西, 湘, 失, 陳). The fall comes mostly from places where a third digit was settled in one copy and not in the other: 16 of 19 cases that only the first copy has agree, 3 of 12 that only the second has.
- **Fact.** Over all places, 13 of 17 misses in the first copy and 19 of 25 in the second differ from the table by one digit.
- **Hypothesis.** Misread digits under the ink explain much of this. The eight constant misses may be slips of the time, or errors of the table. Nothing was corrected, and no new table is proposed.
- **00003-003 decides little.** One page of four was captured, its last row is cut, and only 23 of its 93 places have three digits or more. The verdict is still "failed".

Added together after the event, 007 (first copy) and 003 give 89 of 109, 007 (second copy) and 003 give 75 of 102. This is descriptive only.

A better image of either item, or another telegram that names 會密, would be the real test.

## How it was copied

For each page and each copy two AI readers (Claude) worked separately, with no rule, table, item number, sender or code name; a third read the places where they differed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`. Twenty-seven readers in all, none employed twice.

| | places | same group, `?` included | same character | digits seen by both, equal | places with three digits or more settled |
|---|---|---|---|---|---|
| 007, first copy | 337 | 223 | 320 | 741 of 761 | 151 |
| 007, second copy | 337 | 234 | 314 | 709 of 722 | 141 |
| 003 | 93 | 32 | 89 | 98 of 110 | 23 |

- Between the two settled copies of 007, 742 of 757 digits and 309 of 314 characters agree.
- **No person has checked the copies.** The readers are one model family and can share an error. Both copies use the same small screen captures: a digit hidden in one is hidden in the other.
- **The character stands on its number, so the numbers were not copied blind to the characters.** The ink hides mostly the second and third digits on pages 5 to 7, the fourth on page 4.
- The sense helped with some cursive characters. A few readers compared a doubtful place with another of the same page. One reader of 003 says the public number of 司 came to mind; the doubtful digit was left open.
- The second copy was made in a subfolder of the first one's folder. The readers were told to open nothing else and report that they did not; this was not checked otherwise.
- The images were cropped without the notice of the site and the printed shelfmark. Pale watermarks and a pencilled item number remain on some. The signature stands on the last page of 007.

**What the sheets show.** 007: 廣州 / Canton as the office of origin and 8/8 in the head; the signature is copied 鈕永建. 337 groups were counted on pages 4 to 7. 003: 漢口 as the office of origin, 南昌 in the address; the sender's name is not on the captured page and the date is too pale to settle.

## Protocol

Known beforehand, from the request: items, senders, dates, and a colleague's sight of 會密 on both. Local hashes, no outside timestamp, in this order:

- protocol, before any image was opened: `5e94c983c8e0cf1274a77d225537a0b27367af0c1216346f08765cbbfa3ad997`;
- addendum 1 (second copy of 007), after its first measure: `bb939819c3ac3f397cff27a011e2042a0a07f797f6f6d2693409d5a1278bfca8`;
- addendum 2 (00003-003), before its images were opened, after the first measure of 007 and before its second count: `ad4c0289e4c675eac18d897abf320858102cf5dd4aa49ba76ef006de74444fdd`. It expected 15 to 60 cases and set no verdict under 12.

The writer opened no image before the last measure. Learning on one half of a sheet was planned only if no rule reached the bar: not done on 007, and not on 003, where a half has fewer than 12 cases.

Prior mention: at commit 8cf6ad478f0, and in the other telegrams of this series, neither item number was found in `targets/`, `research/` or the JSON files. 鈕永建 occurs there in two unrelated translations (`targets/ctcplain1913`, `targets/sunyatsen/y1916`), 劉驥 nowhere. 會密 as a code name occurs in #5795; an archive notice of 1925 on a 會密電碼 of the Sino-Soviet conference (`research/asia_sinica`) is probably another matter. The printed literature was not searched. The messages can be followed without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: settled pairs with at least two digits, sorted by group within each part, `?` for a digit not settled, misses kept. `case` = 1 marks the place where a character counts. Common variant forms are written as one character. The order on the forms is not given.
- `replay.py`: recounts the figures of 會密 and of nine other rules. The remaining rules, the lists of other telegrams and the comparison of the readers are not recounted.

No table is proposed, so there is no `key.tsv`; the one tested is in `research/taiwan_huang_shaohong/key.tsv` (#5795). The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. No image is included. `research/README.md` is generated and was not rebuilt here. The archive asks whoever quotes to name the source: 國史館 / Academia Historica, Taipei.

Prepared with Claude agents, for Brice Dudout.
