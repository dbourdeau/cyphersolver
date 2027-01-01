# Three telegrams of 楊樹莊, June 1927 (002-090101-00007-033, -034, -035): one private code, 京密, which renumbers the public telegraph code

國史館 / Academia Historica, Taipei. The catalogue gives 楊樹莊 (navy, Foochow) as sender and 蔣中正 as addressee: 12-13, 25-27 and 29-30 June 1927. A character is written on each four-digit group, so the sheets carry both the cipher and its plaintext.

**In one line.** The address and signature are in the public Chinese telegraph code; the bodies are not. The three bodies use the same table: **18 of 19** places of -033 agree with the table taken from -034, and **29 of 32** places of -035 agree with the table taken from the other two. No repeating additive key fits (0 groups).

## The measures

Bar set beforehand: at least 0.85, and at least the best of 200 shuffles of the characters + 0.30, with at least 12 places to judge. Each measure was run once.

| | learned on | measured on | agree | best shuffle | |
|---|---|---|---|---|---|
| **1a. same number, same character** | -034 | -033 | **18 of 19** (0.947) | 0.263 | passed |
| **1b. additive key, period 1 to 12** | -034 | -033 | **0 of 64** | 0.031 | failed |
| **2a. same number, same character** | -034 and -033 | -035 | **29 of 32** (0.906) | 0.219 | passed |
| **2b. additive key, period 1 to 12** | -034 and -033 | -035 | **0 of 105** | 0.038 | failed |

Overlap, reported before each measure: 13 distinct numbers are common to -034 (87) and -033 (50), and 24 to the other two together (124) and -035 (93).

Secondary measures, also fixed beforehand:

- Same character, same number, counting groups with one hidden digit: 21 of 26 on -033 (0.808, **failed**), 36 of 37 on -035 (0.973, passed).
- A simpler renumbering, with one table each for page, tens and units, on characters not met before: 7 of 23 and 9 of 51. **Failed.** It lacked the parity of the page, see below.

Public code without a key, groups with at most one hidden digit:

| | address | body | signature |
|---|---|---|---|
| -033 | 7 of 8 | 1 of 75 | 4 of 5 |
| -034 | 3 of 4 | 0 of 112 | 5 of 5 |
| -035 | 7 of 8 | 0 of 113 | 4 of 5 |

## The rule, found after the measures

Exploratory: it was worked out with the pairs of all three telegrams in view. Take the public number minus 1, and split it into page (the hundreds), tens and units.

- **Page**: pages 00 to 08 become 19, 29 ... 99; pages 09 to 17 become 10, 20 ... 90; from page 18 on, eight pages at a time, 18, 17 ... 11, then 28 ... 21, and so on.
- **Tens and units**: each digit is replaced by a table, one for even pages and one for odd pages.

| digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| tens, even page | 1 | 9 | 2 | 0 | 6 | 8 | 5 | 3 | 4 | 7 |
| tens, odd page | 8 | 7 | 5 | 1 | 2 | 4 | 3 | 0 | 6 | 9 |
| units, even page | 3 | 6 | 9 | 2 | 5 | 8 | 0 | 1 | 4 | 7 |
| units, odd page | 1 | 3 | 7 | 2 | 5 | 8 | 4 | 6 | 0 | 9 |

Example: 軍 is 6511 in the public code. 6510 is page 65, tens 1, units 0; this gives 61, 7, 1: the group 6171.

With tens and units learned on -034 and -033 only, the rule gives 58 of the 65 characters of -035 that do not occur in those two (best of 200 shuffles: 1), and 100 of the 113 body places of -035. It gives 161 of 187 on -034 and -033. This is not a held-out test, since the form of the rule was chosen with -035 in view.

65 of the 90 pages are supported by at least one pair; the 25 others come from the formula alone. `key.tsv` lists them all.

## The other telegrams

- **-027 and -028** (楊慶貞, April 1927) are the subject of `research/taiwan_00007_027`, prepared separately, where the same rule passed its own measure on new characters. Its files were opened only after measure 2 and after the tables above had been worked out. The two rules give the same group for all 9000 numbers. Of 26 body numbers common to both sets of pairs, 24 carry the same character; the others are 4266 (徑 there, 經 here) and 5067 (寒 there, 察 here). The rule gives 經 and 察.
- **-031** (code named 迭密) is another code: no body number in common with these three. **-032** (named 中密) was not examined here.

## The name of the code

In the address the name stands before 密 (1378). Its number is 0079 on -033 and on -035, the public number of 京. On -034 the number is partly hidden: two readers saw 607?, the arbiter 007?. The character beside it is cursive, and was copied 卒 (-033), 章 (-034) and 京 (-035). We take it for 京 on the three sheets; for -034 this rests on the shared table more than on the image.

## Groups that do not fit

Nothing was corrected. In the measures:

- **4179**: 總 on -034, 德 on -033. The rule gives 總.
- **1980**: 事 on -033 and -035, and also 久 on -033, for which the rule gives 1908. Two digits exchanged would explain it; this one slip in the table counts for two of the three misses of measure 2.
- **6171**: 軍 everywhere except once on -035, where 調 is written on it. That place is in a passage marked with a loop, probably a transposition; the copies keep the order on the sheet. 6362, the number of 赴 by the rule, has 軍 on it in the same passage.

The rule leaves 26 misses on -034 and -033 and 13 on -035. Many differ by one digit, often the last, which the character tends to cover. We cannot tell a slip of the clerk from an error of copying.

## How it was copied

For each telegram, two AI readers (Claude) copied the sheet separately, without a table or a rule and without sight of the other copy; a third settled the disagreements and the doubtful digits without being told the values. A digit or a character counts as settled when two readings give it.

| | places | same group | same character | sent to the third reader | settled in full |
|---|---|---|---|---|---|
| -033 | 90 | 78 | 86 | 26 | 73 |
| -034 | 128 | 109 | 124 | 42 | 99 |
| -035 | 128 | 120 | 126 | 11 | 123 |

- The character stands on its number, so the copying of the numbers was **not blind to the characters**.
- The screens given to the first two readers also showed the catalogue summary of the item, which can have helped with names and unclear characters. It was cropped out for the third reader.
- No person has checked the copies. The readers are one model family and can share an error, and may know parts of the public code; they were told not to use it.

## What was known before

The protocol was hashed before the images were opened (`26732646ddf7db5c40b0f41afbe5d30c1b53e560900ba3175f082a518de13d84`), and an addendum for -035 before any copying (`f3cbc8a37d04cc7f4d87488b3d60e18facd1970578db87615c48f5e4e6649426`). These are local hashes with no outside timestamp. Before the addendum we had been told that -035 was probably in the code of -027 and -028, with 電 = 7397 and 軍 = 6171. Those two characters are left out of measure 2 (six places, five of which agree).

We found no earlier mention of 00007-033, 00007-034 or 楊樹莊 in `targets/`, `research/`, `catalogue.json` or `leads.json`. We have not searched the literature.

## Files

- `pairs.tsv`: the pairs, sorted by group; `?` for a digit or a character not settled. Variant forms of a character are written in one form.
- `key.tsv`: the tables of the rule.
- `replay.py`: recounts the figures that do not need the places on the forms. The public numbers in `pairs.tsv` come from `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

The running text is not given. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
