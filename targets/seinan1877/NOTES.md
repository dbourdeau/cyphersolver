# Three Army telegrams of the Satsuma war, March-April 1877, in Army kana tables nos. 18, 5 and 9 (JACAR C09081642500, C09082601100, C09082601200)

Status: **read in part**, 170 of 178 enciphered words sure (95.5%). Not in the catalogue; all three are assessed in `research/sweep_2026-12-12_jacar_kana`. Contributed by Brice Dudout with Claude agents, 26 December 2026.

| record | table | words sure | what it says |
|---|---|---|---|
| C09081642500, three written pages | 18 | 137/142 | an unnamed officer has sounded Ōkubo about the anxiety of Sanjō and Kido: no sign of unrest, but great worry that Kumamoto cannot be reached; the castle has rice |
| C09082601100, partly in clear | 5 | 19/21 | form a second brigade, strike the rebels from behind, send it to Nagasaki; the landing place will be decided here |
| C09082601200 | 9 | 14/15 | about 800 dead and wounded up to yesterday |

## What was known before

- **The tables for the first two sheets were already named.** The sweep of 12 December 2026 (Dan Bourdeau, `research/sweep_2026-12-12_jacar_kana`) applied table 18 to the opening of C09081642500, saw Sanjō, Kido and Ōkubo in it and set it aside as readable; it applied table 5 to C09082601100 and called the opening coherent. It gives no text of either. What is added here is the transcription, the test on the whole and the reading.
- **C09082601200 carries its plain text.** The sweep held it for separation of the lines. Thin columns are the cipher, bold columns the text, sign beside sign. The reading is the clerk's; ours is the separation, the check and the kanji.

## Dates

None of the sheets is dated. The volumes are: 電信其他原稿 大阪三橋楼, 13 March to 4 April 1877 (C09081642500), and 発翰 of the corps headquarters (軍団本営), 3 March to 1 April 1877 (the other two). The first telegram speaks of the siege of Kumamoto as going on. No sender or addressee has been read.

## System

The 22 kana tables of 1877 (隠語表, JACAR C09084568800): the iroha against its own reverse, moved two places from one table to the next. Satoshi Tomokiyo describes them on Cryptiana (meijiarmy.htm); `targets/kagoshima1879`, `targets/ogakirice` and `targets/hiroshima1894` use them. The small circles on the first two sheets separate words or phrases. On C09082601100 large circles mark where cipher and clear change over.

## Test of the tables

`verification/PROTOCOL.md`, the transcriptions, the scripts and the corpus were hashed (`verification/FREEZE.sha256`, on our machine, no outside timestamp) before we applied any table. One run, all 22 tables on each sheet:

| | best table | score | next table | best odd shift (never used by the Army) | best of 5,000 random alphabets | p |
|---|---|---|---|---|---|---|
| C09081642500, pages 2-3 (primary) | 18 | -4.93 | -7.56 | -7.15 | -6.07 | 0.0002 |
| C09081642500, page 1 | 18 | -5.27 | -7.42 | -7.38 | -6.36 | 0.0002 |
| C09082601100, enciphered runs | 5 | -5.79 | -7.83 | -7.93 | -6.89 | 0.0002 |
| C09082601200, blind copy (primary) | 9 | 35 of 37 signs | 1 | 1 | 11 | 0.0002 |
| C09082601200, first copy | 9 | 37 of 37 signs | 0 | 0 | 11 | 0.0002 |

Each random alphabet was given its best of the same 22 shifts, so p pays for the choice among tables. The bar, for three sheets, was 0.0033; 0.0002 is the lowest value 5,000 draws can give. In each case the best table is the one whose number is on the sheet. All 48 voicing marks on the first two sheets fall on kana that can carry one. On C09082601200 one position and the last column were left out before the run (see `no9_pairs.txt`).

To run it again, take the 14 corpus files named in the manifest from commit 8c3eb5033e1 (`targets/`, with `/` written `_`), then `python3 table_test.py CORPUS_DIR ../transcription.txt` and `python3 pair_test.py ../no9_pairs.txt`. `python3 decode.py transcription.txt no9_pairs.txt` gives `decryption.txt`. In the manifest, `transcription/` and `scripts/` are the folders of the working copy.

## How the text was read

One model copied the signs from the page images. Another copied them blind (`verification/blind_copy.txt`). The table output is in `decryption.txt`, unedited; the kana lines in the reading files are that output, divided into words. A third model, given only the raw kana, the table numbers and the kind of volume, reached the same sense for all three. A word that needs a changed or added kana is not counted as sure. No person has checked the signs or the Japanese.

## Transcription doubts

- `テ` (C09081642500 p. 2 col. 2) - read: テ, or ヲ; checked: image, blind copy, decode; the blind copy had ヲ first; ヲ gives 内務卿.
- `ナ` (p. 2 col. 4) - read: ナ, written over another sign; checked: image, decode; gives カ in 下官.
- `レ゛` (p. 2 col. 4) - read: レ゛; checked: image, decode; gives ゾ in 想像.
- `ツ` (p. 1 col. 9) - read: ツ; checked: image, decode; gives タ in 只ダ.
- `フ` (C09082601100 col. 4) - read: フ after a blot; ノ is possible; checked: image, decode, the JACAR record (which has ノ).
- `ウア` (C09082601200 col. 3) - read: two strokes run together where the plain text has one kana; checked: image, count; the table wants ノ.

## Remaining gaps

- C09081642500: 処, 県官, 十五日, 内務卿, 取リ敢エズ - blocker: workable; signs in reading_18.md. The heading in cursive is unread.
- C09082601100: 別働隊, マデ, and one blotted verb in the clear part - blocker: workable; a printed copy would decide.
- C09082601200: 貴官 - blocker: workable.

## Escalation

- [ ] siblings: the neighbouring records of the two volumes were not opened
- [x] clear-pages: C09082601200 carries its plain text; C09082601100 is partly in clear
- [x] known-keys: tables 18, 5 and 9, as marked on the sheets
- [ ] print: Nagata 1989, the Kido diary, the Ōkubo papers, the National Diet Library and DECODE not checked
- [n/a] key-rebuild: the tables are complete
- [x] retry: the doubtful signs were looked at again after the test

The page images are marked All rights reserved by JACAR and are not included.
