# Eight telegrams to Chiang Kai-shek, January to July 1927 (002-090101-00007): seven in renumbered forms of the public telegraph code, one in the public code itself

國史館 / Academia Historica, Taipei, volume 002-090101-00007 (蔣中正總統文物). On each form somebody wrote a character beside every four-digit group, so the sheets carry both the groups and their plaintext. Here are the pairs, the tests made on them, and the rules they suggest.

**In one line.** The additive key we were looking for is **not** there (item 005: 19 of 79 groups, test failed). Another rule is: in 005 the last two digits of the public number are kept and the first two are replaced through a table, which foretold **28 of 30** groups of characters not seen before. The other private items look like the same family with other tables, and among these eight items no table passes from one correspondent to another. (Later work in this series: the table of 007 and 008 is the code 東密, which also fits telegrams of other senders; see `research/taiwan_00002_wangjun` and `research/taiwan_xue_yue`.)

| item | catalogue: sender, date | code name in the address | places on the forms | pairs settled in the body |
|---|---|---|---|---|
| 005 | 陳儀 and 周鳳岐, 5 January | 和密 | 192 | 157 |
| 007 | 王俊, 4 January | not read | 334 | 150 |
| 008 | 王俊, see note | 東密 (partly hidden) | 169 | 67 |
| 002 | 陳幹, 13 June | 明密 | 188 | 127 |
| 006 | 石德純, 13 June | none found | 172 | 132 |
| 009 | 王金韜, 21 June | group 0712, character not settled | 130 | 38 |
| 010 | 王天培, 27 June | 培密 | 109 | 70 |
| 013 | 王天培, 13 July | none found | 243 | 47 |

1378 is the public number of 密, so its presence in two addresses says nothing about a common code. In 005 both readers copied 1398 there.

Note on 008: the catalogue is reported to date it 1923; our register takes 5 January 1927 from the form. This was not checked again here.

## The planned tests

Bar for every one: at least 0.85, and at least the best of 200 shuffled tables + 0.30; under 15 places, no verdict. Rules were chosen on the earlier half of each body.

**Item 005.**

| | agree | best shuffle | |
|---|---|---|---|
| **main test**: additive key, digit by digit without carry, period 1 to 12 (1 chosen), second half | 19 of 79 (0.241) | 0.013 | **failed** |
| second test: page table, last two digits public; only characters absent from the earlier half | **28 of 30** (0.933) | 0 | **passed** |

In the second test 23 more characters could not be foretold, since their page had not been seen.

**The other items, same procedure, second half of each.** The additive key fails on all six other private items (0 to 2 groups). For the renumbering rule:

| item | agree | |
|---|---|---|
| 002 | 13 of 20 | failed |
| 006 | 28 of 36 | failed |
| 007 | 21 of 28 | failed |
| 008, 009, 010 | 2 of 7, 1 of 2, 5 of 9 | too few places |
| 013, public code without key | 17 of 19 | passed |

**Does a table apply to another item?** Eight transfers were announced, one run each.

| learned on | tried on | agree | |
|---|---|---|---|
| 005 | **002** | **0 of 76** | failed |
| 005 | 006 | 0 of 82 | failed |
| 005 | 007 | 0 of 78 | failed |
| 002 | 006 | 0 of 67 | failed |
| 002 | 009 | 0 of 22 | failed |
| 002 | 010 | 0 of 53 | failed |
| 013 | 010 | 0 of 65 | failed |
| 007 | 008 | 30 of 46 (best shuffle 0.065) | failed (0.652) |

**Same group, same character** (no verdict attached). Among pairs of places with the same group, the character is the same in 54 of 54 (005), 43 of 45 (002), 28 of 28 (006), 79 of 79 (007), 16 of 16 (008), 8 of 9 (009), 5 of 5 (010), 6 of 7 (013). Shuffled: about 0.01 on average.

**Public code without key**, whole body: 013 gives 42 of 47; the others 0 to 3 groups. Item 013 is coded, not enciphered, as far as its settled groups show.

## The rules, written after the measures (exploratory)

Take the public number *n*. Split it into page (two digits), tens and units. Each part is renumbered. `key.tsv` gives the pages actually met, with the number of times seen.

| item | number used | page *p* becomes | tens 0-9 become | units 0-9 become | order | whole groups that fit |
|---|---|---|---|---|---|---|
| 005 | n | table in `key.tsv`: runs going down or up by one | unchanged | unchanged | page, tens, units | see second test |
| 002 | n - 1 | 66 + p below 10, then 75 - p (modulo 100) | 9358614027 | 8635190472 | page, **units, tens** | 111 of 127 |
| 006 | n - 1 | p + 31 to page 38, p + 51 to 48, p - 39 to 69, p + 11 after | 7650198423 | 3248910567 | page, tens, units | 116 of 132 |
| 007, 008 | n - 1 | by tens of pages, up and down in turn, from 41, 40, 21, 60, 61, 80, 81, 99 | 0975324681 | 6853914027 | page, tens, units | 130 of 150; 48 of 67 |
| 010 | n - 1 | 54 - p to page 45, then 144 - p | 4706253198 | 3519287460 | page, tens, units | 59 of 70 |
| 009 | n - 1 | table in `key.tsv`, thin | 4950821637 | 8059421637 | page, tens, units | not counted: too few |

Example, item 002: 軍 is 6511, so n - 1 = 6510, page 65, tens 1, units 0; 75 - 65 = 10, units 0 gives 8, tens 1 gives 3: 1083, as on the sheet.

- These rows were fitted on the same groups they are counted on. They describe; they do not prove. A formula says something about pages never met on the sheets, and that part is untested.
- It is the family already found in this repository for the August 1927 telegrams (`targets/gemi1927/`). None of the eight rules known from there fits any of these items.
- **007 and 008** have one sender and, if the date above is right, are a day apart. The planned transfer failed its bar, but 25 of 25 places of 008 whose group also stands in 007 carry the same character, and the rule written from 007 leaves 26 of 121 places of 008 unexplained (three-digit groups included), 22 of them by one digit. Our reading: the same table, with 008 badly legible. This is an opinion formed after the test.
- **和密 and 明密** share the family only: other page tables, other digit order, no common group with a common character (0 of 3).
- **010 and 013** have one sender but not one code: 培密 in June, public code in July.

## Another 和密

Item 015 of the same volume (王世英, 19 March 1927) also names its code 和密; it is studied separately (`research/taiwan_00007_wang/`, if merged). It is **not** the table of 005. The 20 characters met in both all have groups that cannot agree: 不 is 9208 in 005 and 4069 in 015; 軍 is 2611 and 9??7; 之 is 9237 and 4043; 可 is 8568 and 3564. The page table of 005 is right for 0 of 23 places of 015. So one name does not mean one table; whether it was a new edition or another correspondent's book is not known.

The 和密 of the gunboat Zhongshan (1938, `targets/zhongshan/`) and of N06 (1916, `targets/numeric1916/`) are other items. Nothing here links them.

## What was known before the protocol

The writer had opened two of the captures (upper part of 005 and of 002) and had seen by eye, on five characters of 005 (不中軍行民), that the last two digits were the public ones. So the failure of the additive key and the success of the page table were expected. Those five characters are left out of the second test. The remaining captures were not opened by the writer before the measures.

The protocol and programs were hashed before any copying (`96108c19ece09c4351d41a8097933a21ed6cca5e77ffcd1df9f190ce32326e94`). The items other than 005 and 002 arrived during the work; each was put in an addendum hashed before its captures were opened (006 and 007 with the protocol; 008, 009, 010, 013 in `6e7f4b0ace1d6ce766ae0833113848f7dbd43ee1dc07ee298944525fa02f7f44`). These are local hashes with no outside timestamp.

A last addendum, hashed before any calculation, allowed a second count with groups that have one hidden digit, never in place of the planned one. It changes no verdict: 32 of 35 for 005, 12 of 20 for 002, 28 of 35 for 006, 24 of 36 for 007, 54 of 76 from 007 to 008. `replay.py` does not recount it.

## How it was copied

Two AI readers (Claude) copied each item separately, with no table, no rule and no sight of the other copy. A third read again the places in doubt without being told the values. A group or a character is kept if two of three agree on all of it. Nothing was corrected from a rule.

| item | places | same group, two readers | same character |
|---|---|---|---|
| 005 | 192 | 175 | 179 |
| 002 | 188 | 177 | 153 |
| 006 | 172 | 154 | 146 |
| 007 | 334 | 274 | 311 |
| 008 | 169 | 130 | 164 |
| 009 | 130 | 67 | 107 |
| 010 | 109 | 94 | 98 |
| 013 | 243 | 179 | 239 |

These counts include places where both wrote the same partly hidden group.

- **No person has checked the copies.** The readers are one model family and can share an error.
- The character covers the last digit of many groups, which is why only 47 of 216 body places of 013 are used.
- The numbers were not copied blind to the characters. Many cursive characters were recognised partly from the sense of the sentence.
- For 009, one reader said that for some unclear groups he had looked at another place with the same character, so its consistency count is worth little. For 013, one reader merged two diverging versions of his copy, putting `?` where they differed.
- Several forms are cut at the right edge of our captures (005, 002 and 007 above all).

## Prior art

No mention of these shelfmarks, senders or code names for these items was found in `targets/`, `research/`, `catalogue.json` or `leads.json` of this repository. The literature on Nationalist ciphers was not searched. The messages were readable without this work, since the plaintext stands on the sheets; what is added is the pairs and the rules. No running text is given here.

## Files

- `pairs_<item>.tsv`: settled pairs sorted by group, with the public numbers of the character (the one used for learning comes earliest), the part of the message, and whether it is the earliest place of that character in the body. Misses are kept. Places not settled are left out.
- `key.tsv`: tables fitted on the whole of each item (exploratory).
- `replay.py`: recounts the figures. The public tables behind `public_numbers` are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
