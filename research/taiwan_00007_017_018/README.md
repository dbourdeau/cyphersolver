# Three telegrams to Chiang Kai-shek, 1926-1927 (002-090101-00007-017, -018, -019): two in the public telegraph code, one in a renumbered form of it

國史館 / Academia Historica, Taipei, volume 002-090101-00007 (蔣中正總統文物). On each form somebody wrote a character in ink over every four-digit group, so the sheets carry both the groups and their plaintext.

**In one line.** Items 017 and 018 are in the public Chinese telegraph code, without any key. Item 019 is not: its groups follow the public code with the pages and the digits renumbered. A rule learned on the earlier half of the body gave **43 of 49** groups of characters not seen before (0.878; best of 200 shuffles 0.042; bar 0.85).

| item | catalogue: sender, date | places on the forms | what the groups are |
|---|---|---|---|
| 017 | 王柏英, 28 February 1927 (form: Hankow) | 291 | public code |
| 018 | 彭漢章, no date in the catalogue (form: 2/9, no year); two telegrams | 233 | public code, both telegrams |
| 019 | 彭漢章, 8 January 1927 | 266 | renumbered public code |

So the same sender's name stands on a telegram in public code and on one in a private form.

## The planned tests

Bar for every one: at least 0.85, and at least the best of 200 shuffled tables + 0.30; under 12 places, no verdict. The number of places was written down before each measure, and each was run once. The key was chosen on the learning side only (017 and 019: earlier half of the body; 018: the earlier telegram).

| test, on the part held out | 017 | 018 (control) | 019 |
|---|---|---|---|
| additive key, digit by digit without carry, period 1 to 12 | period 1, key 0000: **103 of 116** (0.888; shuffles 0.060), passed | period 1, key 0000: **79 of 92** (0.859; shuffles 0.043), passed | 2 of 117 (0.017), **failed** |
| same complete group, same character | 2 of 2, no verdict | none, no verdict | **12 of 12** (shuffles 0.083), passed |
| same character, same visible digits | 44 of 47 (0.936), passed | 25 of 26 (0.962), passed | 42 of 44 (0.955), passed |
| renumbering rule, characters not seen before | 16 of 19 (0.842), failed | 7 of 8, no verdict | **43 of 49** (0.878; shuffles 0.042), **passed** |

- A key of 0000 **is** the public code: there is no key and no private book in 017 and 018, and the other lines of those two columns add nothing to that.
- 018 passes by very little (0.859 for a bar of 0.85).
- Public code without key, all settled places of the body: 017 208 of 232, 018 148 of 169, 019 **0 of 234**. The addresses before 鑒 fit the public code too: 19 of 23, 13 of 13, 3 of 5.

**Many digits are hidden under the ink.** Only 14 groups of 017, 11 of 018 and 115 of 019 have all four digits settled. A place is used when at least two digits and the character are settled, and it agrees when every settled digit agrees. This is easier to satisfy by chance than a whole group, which is why the shuffles hide the same digits. On whole groups only, over the body: 017 10 of 11, 018 10 of 10 in public code.

## The rule of item 019

Take the public number minus one, and split it into page (two digits), tens and units.

| | |
|---|---|
| page 00, 01, 02, ... | 98, 97, 96, 95, 93, 92, 91, 90, 89, 88, 87, 86, 85, 83, ... : going down, leaving out the numbers that end in 4 |
| tens 0 1 2 3 4 5 6 7 8 9 | 0 5 6 4 7 3 8 2 9 1 |
| units | the same line |

Example: 南 is 0589 in the public code; 0588 gives page 05, 8, 8, written 92, 9, 9: **9299**, as on the sheet.

What was tested and what was not:

- **Tested on the held-out half:** that the group is made of a page number, a tens digit and a units digit, each replaced through its own table, and that the tables learned on the earlier half hold (43 of 49). In 019, places whose page had not been seen could not be foretold and are not among the 49.
- **Seen afterwards, on the whole body, so not a test:** the regular form of the tables, given above. With it, 202 of 234 places agree (94 of 114 whole groups; best of 200 shuffles of the characters: 7). 58 of the 59 pages met agree at least once; the other, page 37, was met once and does not. For units 5 the sheet is weak: 3 is read twice, 5 twice, 6 once; we give 3 because the tens have it.
- **Hypothesis:** pages never met (30 of the 89 the formula covers) follow the same line. Public numbers above 8900 are outside the formula, and we do not know how they were written.

Applied to 017 and 018 the rule gives 1 and 2 places: chance. The eight private rules known from other 1927 telegrams (革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密) give 0 to 3 places of 234 on 019. The code name in the address of 019 seems to be 章密; the groups there are mostly hidden, and we do not rely on it.

Other items of the same volume, studied separately, show the same kind of system with other tables. We have not found this table in them.

## Places that do not agree

Nothing was corrected; the misses are in the pairs. In 019, 11 of the 20 whole groups that miss differ from the formula by the last digit alone, the digit most often under the ink. We suppose copying errors, ours or the clerk's, and have not checked them one by one. In 017 and 018 the misses are scattered; we saw no run of groups that would point to an enciphered passage.

## What was known before the protocol

- The writer had opened one capture of 017 and one of 018, and had recognised public numbers in them (司 0674, 軍 6511). The result for these two items was expected. None of the held-out half of 017 or of the later telegram of 018 had been seen.
- Nothing of 019 had been opened. We had been told that it was probably not in public code.
- The rule for partly hidden groups was added after the copies came back, when the readers had reported how many digits were hidden, and before the copies were opened or compared. A planned transfer from 019 to 018 was dropped at the same moment, because 018 had turned out to be in public code.
- Protocol, amendments, programs and copies were hashed at each step (protocol `13a23f7519e65e144e029d3932be2c8d96df6af66848550c710e4c9e1c0e8186`, second amendment `32ec87d8184fe3e35309ca6e63b29d2b804b25e0ae998f0975210eac19092f14`). These are local hashes with no outside timestamp.

## How it was copied

Two AI readers (Claude) copied each item separately, with no table, no rule and no sight of the other copy; a third read the open places again without being told the values. A digit or a character is settled by two readings out of three.

| | 017 | 018 | 019 |
|---|---|---|---|
| digits read by both | 617 | 460 | 798 |
| of these, the same | 614 | 456 | 787 |
| same character entry | 278 of 291 | 214 of 233 | 256 of 266 |
| places read a third time | 102 | 87 | 69 |

- The character is written on its number, so the copying of the numbers was **not blind to the characters**.
- The readers are one model family and may know parts of the public code. They were told not to use it, and left hidden digits open; still, this could favour the public code in 017 and 018. It could not produce the rule of 019.
- **No person has checked the copies.** Some characters were recognised partly from the sense of the sentence.
- The bottom line of one page of 018 and of 019 is cut on the captures; a few places are missing or partial.

## Earlier work

Items 017, 018 and 019 and the names 王柏英 and 彭漢章 do not appear in `targets/`, `research/`, `catalogue.json` or `leads.json` on 31 December 2026. We have not searched the printed literature. The messages could be read without this work, since the clerk wrote the characters down; what is added is the nature of the code and, for 019, its rule. The running text is not given here.

## Files

- `pairs_017.tsv`, `pairs_018.tsv`, `pairs_019.tsv`: group, character, public numbers, part, number of places; sorted by group; `?` for a hidden digit. Common variant forms are written as one character. Places on the form are not given.
- `key_019.tsv`: the tables of 019, with the number of places that agree and disagree; 0 and 0 means not met.
- `replay.py`: recounts the figures from the pairs. Since the order is not published, the held-out test of the rule is recounted over all places of new characters: 47 of 55.
- The public tables are `targets/sunyatsen/tw.csv` and `cn.csv`, a modern edition.
