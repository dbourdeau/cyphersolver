# Eight 1927 telegrams to Chiang Kai-shek (002-090101-00007): copied again, and tried against twenty rules already written

國史館 / Academia Historica, Taipei, volume 002-090101-00007. This continues `research/taiwan_00007_1927/` (#5700). Seven of its eight items were copied again from scratch, with new captures that show the right edges and headings whole. Every renumbering rule written so far for telegrams of these years was then applied, without any adjustment.

**In one line.** No table passes from one item to another, except between 007 and 008, where it looks shared but misses the bar (71 of 93 characters, 0.763). The seven private items all look like the public telegraph code with pages, tens and units renumbered, each with its own table except 007 and 008, whose rule was later confirmed as that of 東密 on other telegrams (`research/taiwan_00002_wangjun`). A rule learned on half of the item passed for 002 and 005 only. Item 013 is in the public code itself.

| item | catalogue: sender, date | code name in the address | rules written elsewhere | rule learned on its earlier half, new characters of the later half | conclusion |
|---|---|---|---|---|---|
| 002 | 陳幹, 13 June | 明密 | none: at most 0 of 92 | **16 of 18** (0.889), passed | renumbered, own table |
| 005 | 陳儀 and 周鳳岐, 5 January | 和密 | none: at most 1 of 126 | **35 of 38** (0.921), passed | renumbered pages, last two digits public |
| 006 | 石德純, 13 June | none found | none: at most 1 of 103 | 27 of 32 (0.844), **failed** | same kind likely, not shown |
| 007 | 王俊, 4 January | none found | none: at most 1 of 157 | 32 of 42 (0.762), **failed** | same kind likely, not shown |
| 008 | 王俊, 5 January, see note | 東密 | rule of 007: 71 of 93 (0.763), **failed** | 12 of 19 (0.632), **failed** | probably the table of 007 |
| 009 | 王金韜, 21 June | group 0712, character not settled | none: at most 1 of 71 | 11 of 15 (0.733), **failed** | same kind likely, not shown |
| 010 | 王天培, 27 June | 培密 | none: at most 1 of 66 | 6 of 10, too few | no verdict |
| 013 | 王天培, 13 July | none found | **public code: 104 of 122** (0.852), passed | not needed | public code |

Bar for every test: at least 0.85, and at least the best of 200 shuffles + 0.30; under 12 characters, no verdict. The best shuffle was at most 0.133 for the rules learned here, and 0.043 for 007 on 008.

Note on 008: the catalogue is reported to date it 1923; our register takes 5 January 1927 from the form. The name 東密 is written over groups read 263? and 13??, which fit the public numbers 2639 1378. The project coordinator had told us this reading beforehand; it was used for the name only, and not told to the copyists. We looked at the image after the measure and see the same.

## What was tried

A place is evaluable when its character and at least three digits of its group are settled. It agrees when every visible digit is the one foretold. A character counts once.

**1. Twenty rules, untouched** (`rules.py`): the public code; the eight rules 革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密; those written for items 019, 023, 027 (京密), 031 (達密) and 039 of the same volume; and the six written in #5700 for 002, 005, 006, 007, 009 and 010. Apart from the rule of 007 on 008 and the public code on 013, none explains more than one character of an item it was not written for. That is the level of the shuffles.

**2. Each item's own rule from #5700, at the places that could not be used before.** This would have been the best test, since those rules had never seen these places. The new captures gave too few of them:

| 002 | 005 | 006 | 007 | 008 | 009 | 010 | 013 (public code) |
|---|---|---|---|---|---|---|---|
| 7 of 8 | 2 of 2 | 2 of 4 | 4 of 7 | 3 of 5 | 4 of 7 | not copied again | **12 of 13**, passed |

No verdict except for 013.

**3. A rule learned on the earlier half of the item**, run where nothing had passed in 1 and 2. The form was chosen on that half among ten: page alone, or page, tens and units in either order; on the public number *n* or *n* - 1; with or without separate tables for odd and even pages. The choice fell on the same form as in #5700 for 002, 005, 006, 007, 009 and 010. For 008 it is now that of 007. Tables depending on the parity of the page, as in 027 and 031, were never chosen.

This is a repetition and not a fresh test: #5700 had already used both halves of the same sheets. It differs by the new copy, by counting groups with one hidden digit, and by the number of cases required (12, against 15).

**On the whole item**, the rules of #5700 fit 80 of 92 characters (002), 113 of 128 (005), 87 of 103 (006), 130 of 157 (007), 51 of 62 (009) and 55 of 66 (010). They were fitted on these same sheets, so this describes and proves nothing.

## 007 and 008: one table?

Planned:

| | agree | best shuffle | |
|---|---|---|---|
| rule of 007 on 008 | 71 of 93 (0.763) | 0.043 | failed |
| characters met in both, same number | 41 of 53 (0.774) | 0.057 | failed |
| tables learned on the new copy of 007 alone, characters of 008 not in 007 | 22 of 34 (0.647) | 0.030 | failed |

Seen afterwards: when a complete group stands in both, the character is the same at 27 of 27 places of 008. Of the 22 characters of 008 that miss the rule, 20 miss by a single digit.

**Our reading:** the same table, with 008 copied less well. It is an opinion, formed after the test; the test itself failed three times. The rule of 007 had been written with 008 in view too, so the top line of the table is not independent. The name 東密 stands only on 008; no code name was found on 007.

## 005: the same family?

Yes, in the sense that the page is replaced through a table while tens and units go through a table that changes nothing. Item 023 does the same, but with other pages: its rule gives 1 character of 126 in 005. The page table of 005 runs up and down by one with some numbers left out; we have no formula. Filling the gaps between two known pages could be tried on one character only (it failed), so nothing can be said about it.

## Why several items stay under the bar

Item 013 can serve as a gauge, because its code is known. There, 104 of 122 characters agree, 11 miss by one digit and 7 by more. The private items show a similar mixture:

| off by | 002 | 005 | 006 | 007 | 008 | 009 | 010 | 013 |
|---|---|---|---|---|---|---|---|---|
| nothing | 80 | 113 | 87 | 130 | 71 | 51 | 55 | 104 |
| one digit | 4 | 11 | 9 | 17 | 20 | 9 | 9 | 11 |
| more | 8 | 4 | 7 | 10 | 2 | 2 | 2 | 7 |

So copying errors, ours or the clerk's, may be enough to keep a right rule near 0.85. This is an analysis made afterwards, and it changes no verdict.

## How it was copied

For each item two AI readers (Claude) copied separately, with all the captures and with no table, no rule, no hypothesis and no sight of another copy. A third read again every place in dispute or with a hidden digit; it was given the settled characters on either side as landmarks, not the values. A digit or a character is settled by two readings out of three. Item 007 was split between two teams. Item 010 had no new capture and keeps its copy from #5700.

| | places | same group | same character | digits seen by both that agree | read a third time | character and three digits settled: #5700, now |
|---|---|---|---|---|---|---|
| 002 | 186 | 159 | 148 | 695 of 706 | 72 | 155, 157 |
| 005 | 191 | 180 | 176 | 734 of 740 | 28 | 182, 186 |
| 006 | 170 | 151 | 150 | 614 of 618 | 57 | 149, 144 |
| 007 | 329 | 251 | 322 | 1007 of 1022 | 201 | 270, 272 |
| 008 | 169 | 131 | 166 | 523 of 532 | 97 | 133, 136 |
| 009 | 130 | 77 | 114 | 382 of 392 | 87 | 102, 106 |
| 013 | 245 | 165 | 238 | 709 of 728 | 177 | 188, 193 |

The new captures therefore added little: what stops the copying is the ink over the digits, and pencil too pale to read, more than the cut edges. Struck groups are left out.

- **No person has checked the copies.** The readers are one model family and can share an error. They may know parts of the public code; they were told not to use it.
- The characters stand on the numbers, so the numbers were not copied blind to the characters.
- The catalogue summary was visible at the edge of the captures. Several readers say they saw it and did not rely on it.
- One reader of 013 and the third reader of 002 say they compared some shapes with other places of the same sheet. The third reader of 007 noticed such repeats and tried to set them aside.
- Not every place was read in all the captures that show it.
- The last line of page 4 of 007 is partly hidden by the banner of the site, in the new captures too.

## What was known before

The writer had read #5700 and the notes on items 014 to 039, so the rules, the public code of 013 and the likely link between 007 and 008 were known. He had opened no image, old or new, before the measure. The protocol, the instructions, the rules and the programs were hashed before that (protocol `6626c2dffbfcdd1dd01e26d8de0824b935ce98bf28c28d45eaa28be1fbccd71c`, manifest `42e156853f5293e5bc6e3fa737d0e9c965453406f90aaa8c59cd39b190e0d241`); the copies were hashed before they were compared, and the number of cases was written out before any agreement. The measure was run once. These are local hashes with no outside timestamp.

## Prior art

On 31 December 2026 these shelfmarks and senders were not found in `targets/`, `research/`, `catalogue.json` or `leads.json` of the main branch. The literature was not searched. The messages were readable without this work, since the plaintext stands on the sheets. No running text is given.

## Files

- `pairs.tsv`: settled pairs, sorted by item and group; `?` for a hidden digit; misses kept. `half` is the half of the body, `first_place` marks the place where a character counts, `new_place` the places not usable in #5700 (`first` for the one that counts in test 2). `body_not_measured` has fewer than three digits. Places on the forms are not given.
- `rules.py`: the twenty rules. `tables_5700.tsv`: the page tables of 005 and 009, from #5700.
- `replay.py`: recounts the figures, shuffles included, except the table of the copying.

The public numbers come from `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here. The archive asks whoever quotes to name the source: 國史館 / Academia Historica, Taipei.

Prepared with Claude agents, for Brice Dudout.
