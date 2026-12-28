# Seven Japanese Army telegrams, 1877-1878, in the Army's kana tables nos. 1, 2, 5, 9 and 18 (JACAR)

Status: in progress. 240 of 259 enciphered words sure (92.7%; 234 before the second look of 27 December 2026). Leads 12326, 12327, 12328 and 12329; the other three were assessed in `research/sweep_2026-12-12_jacar_kana`. Contributed by Brice Dudout with Claude agents, 26 December 2026 (PRs #4162, #4164, #4169).

To do before a write-up: open the neighbouring records and check the printed literature (see Escalation).

The 22 tables are one published key: one alphabet in 22 shifts. So the three submissions stand in one folder. The files of the first three telegrams are here, those of the spring 1877 sheets in `seinan/`, those of the Hiroshima telegram in `hiroshima/`.

| | record | table | words sure | what it says |
|---|---|---|---|---|
| A | C09083745600, Kumamoto to Nozu, 18 Feb 1877 | 1 | 24/27 | the Kuma River area is left aside; the day rests on the garrison; plan to draw the enemy in and catch him in a pincer with the Kokura troops |
| B | C09083745700, Tani to Nozu, 17 Feb 1877 | 9 | 11/13 | a report of a move out by land is not yet certain; all well at Kumamoto for the present |
| C | C08052416600, Watanabe to Ibi, June 1878 | 2 | 23/32 | a visitor, probably the Minister of the Army, comes about the 12th; have quiet and secure lodgings ready |
| D | C09081642500, three written pages, spring 1877 | 18 | 140/142 | an unnamed officer has sounded Ōkubo about the anxiety of Sanjō and Kido: no sign of unrest, but great worry that Kumamoto cannot be reached; the castle has rice |
| E | C09082601100, partly in clear, spring 1877 | 5 | 19/21 | form a second brigade, strike the rebels from behind, send it to Nagasaki; the landing place will be decided here |
| F | C09082601200, Shizuma (Nankan) to Torio, 6 Mar 1877 | 9 | 15/15 | about 800 dead and wounded up to yesterday |
| G | C09084923400, Kawamura (Hiroshima) to Hiraga, 16 Dec 1877 | 1 | 8/9 | how to word the endorsement on the merit records of captains who were not wounded and did nothing exceptional |

## What was known before

- **The tables for the first two sheets were already named.** The sweep of 12 December 2026 (Dan Bourdeau, `research/sweep_2026-12-12_jacar_kana`) applied table 18 to the opening of C09081642500, saw Sanjō, Kido and Ōkubo in it and set it aside as readable; it applied table 5 to C09082601100 and called the opening coherent. It gives no text of either. What is added here is the transcription, the test on the whole and the reading.
- **C09082601200 carries its plain text.** The sweep held it for separation of the lines. Thin columns are the cipher, bold columns the text, sign beside sign. The reading is the clerk's; ours is the separation, the check and the kanji.
- **G carries its decryption too**: small kana beside each of its 23 enciphered signs, written at the time. The rest of the form is in clear.

## Dates and corrections to the records

- **Dates.** JACAR dates A 11 April and B 17 April 1877. The forms say 18 February and 17 February.
- **Nozu** is the addressee of A and B (box 届), not the sender.
- **川山**, the sender of A (box 出), is unidentified. The telegram left the Kumamoto office. It may be 樺山 (Kabayama, chief of staff of the Kumamoto garrison) taken down by sound; that is a guess.
- **F** is dated and its two officers are named by a plain copy of the time (C09081763800, C09081881300; found 27 Dec 2026): Lt-Col. 静間 at Nankan to Lt-Gen. 鳥尾, 6 March 1877.
- **D and E** are not dated, nor is the sheet of F. The volumes are: 電信其他原稿 大阪三橋楼, 13 March to 4 April 1877 (C09081642500), and 発翰 of the corps headquarters (軍団本営), 3 March to 1 April 1877 (the other two). D speaks of the siege of Kumamoto as going on. No sender or addressee of D and E has been read.

## System

The 22 kana tables of 1877 (隠語表, JACAR C09084568800): the iroha against its own reverse, moved two places from one table to the next (table n = shift 8 - 2n, mod 44). Satoshi Tomokiyo describes them on Cryptiana (meijiarmy.htm). `targets/kagoshima1879`, `targets/ogakirice` and `targets/hiroshima1894` use the same tables. Tables 1, 2 and 9 were looked at on the archive images. A and B name no table; the others do.

## Test of the table: A, B, C

`verification/PROTOCOL.md`, the transcription, the script and the corpus were hashed (`verification/FREEZE.sha256`) before any table was applied. The freeze stayed on our machine: it has no outside timestamp. One run:

| | best table | score | next table | best odd shift (never used by the Army) | best of 5,000 random alphabets | family-wise p |
|---|---|---|---|---|---|---|
| A | 1 | -7.09 | -7.97 | -8.12 | -7.50 | 0.0002 |
| B | 9 | -6.67 | -7.84 | -7.74 | -7.08 | 0.0002 |
| C | 2 | -6.76 | -7.81 | -7.91 | -7.05 | 0.0002 |

Each random alphabet was given its best of the same 22 shifts, so p already pays for the choice among 22 tables. The bar, for three telegrams, was 0.0033; 0.0002 is the lowest value 5,000 draws can give.

To run it again, copy the 14 corpus files named in the manifest from commit 8c3eb5033e1 (`targets/`, with `/` written `_`), then `python3 table_test.py CORPUS_DIR ../transcription.txt`. `python3 decode.py transcription.txt` gives `decryption.txt`.

## Test of the tables: D, E, F (`seinan/`)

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

## Test of the table against the gloss: G (`hiroshima/`)

`verification/PROTOCOL.md`, the transcription and the script were hashed (`verification/FREEZE.sha256`, made on our machine, no outside timestamp) before any table was applied by program. The gloss had been read by then, as the protocol says. One run, positions out of 23 where the table output equals the small kana:

| copy of the gloss | table 1 | best other table | best odd shift | best of 5,000 random alphabets | p |
|---|---|---|---|---|---|
| blind, by a second model (primary) | 18 | 1 | 1 | 9 | 0.0002 |
| first copy | 22 | 0 | 1 | 10 | 0.0002 |

Each random alphabet was given its best of the 22 shifts. The bar was 0.01. The five misses of the blind copy are on small kana which that copy itself marks as uncertain, except position 17, where both copies have リ and the table gives ク.

To run it again: `python3 -I -B verification/gloss_test.py transcription.txt`. `python3 -I -B decode.py transcription.txt` gives `decryption.txt`. In the manifest, `transcription/` and `scripts/` are the folders of the working copy.

The form gives 79 characters (字数七十九字). Our copy has 75 kana, plus 6 voicing marks and 2 circles; we have not found which count gives 79.

## How the texts were read

A, B, C:

1. One model copied the signs from the page images. Another copied them from the same images without seeing the first copy. The first copy was settled after seeing the second and enlarging the doubtful signs, and then hashed.
2. The table output is in `decryption.txt`, unedited.
3. The first model divided it into words. Another model, given only the raw kana, the names and the dates, did the same without seeing that reading. The two agree on the sense of all three telegrams and on nearly every word. They differ on 視察 / 出船 in C and on how ヲヒキイレ divides in A.
4. A word counts as sure only if the output gives it without a changed sign. The corrections, all made after the table was known, are listed in the reading files.

No person has checked the signs or the Japanese.

D, E, F: One model copied the signs from the page images. Another copied them blind (`verification/blind_copy.txt`). The table output is in `decryption.txt`, unedited; the kana lines in the reading files are that output, divided into words. A third model, given only the raw kana, the table numbers and the kind of volume, reached the same sense for all three. A word that needs a changed or added kana is not counted as sure. No person has checked the signs or the Japanese.

G: One model copied the signs and the gloss; a second copied both without being told of tables or meaning. A third model, given only the kana, the date and the ranks and posts of the two men, divided the text into the same words. No person has checked the signs or the Japanese.

## Second look, 27 December 2026 (`second_look_2026-12-27/`)

The 25 words not counted were taken up again. The criterion was written and hashed on our machine before any page image was opened in this round (no outside timestamp). 240 of 259 are now sure, not the 95% we hoped for.

- **Signs.** 20 doubtful places were cut out and mixed with 71 control signs, 91 boxes without text or names. Three separate AI readers read them. Controls right: 66 to 71 of 71 (one reader fell under the 85% bar on D and was left out there). Settled for the word: 内務卿, 十五日 (D), 場所 (C), 勲功 (G). Settled against it: 処, 別働隊, 取設ケ, 御周旋, アレタシ, 随行, 命ゼラレタリ, 陸軍卿, マデ. The transcriptions are hashed and stay as they were: the corrected signs are C col. 4 last sign エ and D p. 2 col. 2 ヲ; also C col. 2 and col. 6 ヌ.
- **Words chosen from the sense.** Three readers got the raw kana of A, B, D (page 1) and G without our reading. 県官 (D) was given by all three with no other word; 突キ, 十分, 誘キ入レ and 負傷 were not. シユツセム (C) was put to three new readers under an added rule: not counted.
- **Plain copies of the time.** This route was added after the count stood at 239, and after the copy of F had turned up; the rule was then hashed. It gives 貴官 (F). 45 searches of the JACAR catalogue found no plain copy of the other six; most asked for three or four words at once, so a badly transcribed record can have been missed.
- **Limits.** The readers are AI models, two of the three of the same family as the first copyist. 場所, 内務卿 and 勲功 rest on readers who agreed but marked themselves unsure. No person has looked.
- **One wrong sign seen on the sheet** (処, 別働隊, ヨリ, 閑静, 下官): the README's one-digit rule was written for number codes, so these are not counted. Whether it should reach kana is for the maintainers; it would give 245.

## Transcription doubts

- `ロ` (C, after the header) - read: ロ; checked: image, count; it is rounded and is most likely the separating circle: without it the sheet has the 110 signs it declares.
- `ソ` (C col. 1, signs 7 and 9; col. 8) - read: ソ; checked: image, decode; the sense wants メ, ナ゛ and メ.
- `ヲ` (C col. 2 and col. 6) - read: ヌ since 27 Dec 2026 (ヲ before); checked: image, decode, blind readers; gives 出船 in col. 2, 周旋 in col. 6.
- `ユ` (C end of col. 4) - read: エ since 27 Dec 2026; checked: image, blind readers (2 of 3), JACAR record; gives ヨ in 場所.
- `ユ` (C end of col. 6, col. 8) - read: ユ; checked: image, decode, blind readers; the sense wants コ twice. Unresolved.
- `キ` (C col. 5) - read: キ, or ホ; checked: image, decode, blind copy; ホ gives 取設ケ.
- `サ゛` (C col. 6) - read: サ゛; checked: image, decode; the sense wants タ゛.
- `チ` (C col. 7) - read: チ, written over another sign; checked: image, decode; the sense wants ム.
- `フ゛` (C col. 6) - read: フ゛, faint; checked: image, decode; gives レ, the mark is stray.
- `ム` (C col. 4, sign 2; col. 7) - read: ム; checked: image, decode; clear on the sheet, the sense wants ウ both times.
- `ス゛` (A col. 3) - read: ス with one dot; checked: image, decode; gives イ with a mark.
- `チ` (B col. 1, sign 5) - read: チ, or ケ; checked: image, decode; チ gives リ in 突...ヨリ.
- `ヱ` (A col. 1) - read: ヱ; checked: image, decode; not in the tables, taken as エ, gives ワ in 球磨川.
- `テ` (C09081642500 p. 2 col. 2) - read: ヲ since 27 Dec 2026 (テ before); checked: image, blind copy, blind readers, decode; gives 内務卿.
- `ナ` (p. 2 col. 4) - read: ナ, written over another sign; checked: image, decode; gives カ in 下官.
- `レ゛` (p. 2 col. 4) - read: レ゛; checked: image, decode; gives ゾ in 想像.
- `ツ` (p. 1 col. 9) - read: ツ; checked: image, decode; gives タ in 只ダ.
- `フ` (C09082601100 col. 4) - read: フ after a blot; ノ is possible; checked: image, decode, the JACAR record (which has ノ).
- `ウア` (C09082601200 col. 3) - read: two strokes run together where the plain text has one kana; checked: image, count; the table wants ノ.
- `ツ` (G, cipher, sign 17) - read: ツ; the blind copy has ワ, with ツ as an alternative; checked: image, decode; ツ gives ク in 勲功.
- `リ` (G, gloss, sign 17) - read: リ, or ク; checked: image, blind copy; the table gives ク.

## Remaining gaps

- C, nine words - blocker: workable; signs listed in reading_c.md. The four records next to it hold no clear text of it (catalogue, 27 Dec 2026).
- A, 鎮台 / 地帯, 十分, 誘キ入レ - blocker: workable; a printed or draft copy would decide.
- B, ヨリ and 突キ - blocker: workable; same.
- A, the sender 川山 - blocker: workable.
- C09081642500: 処, 取リ敢エズ - blocker: workable; signs in reading_18.md. The heading in cursive is unread.
- C09082601100: 別働隊, マデ, and one blotted verb in the clear part - blocker: workable; a printed copy would decide.
- G, 負傷 - blocker: workable; the kana are certain, the word is chosen from context.
- G, what the records were for is not stated - blocker: workable; the reply, if kept, may be in the same volume (陸軍省-西南戦役第３旅団-M10-11-403).

## Escalation

- [ ] siblings: C08052416900 (15 June 1878, Watanabe in Osaka) was opened and is about another matter; C08052416800 and C09081763800 opened on 27 Dec 2026 (see above); 12 neighbours read in the catalogue only
- [x] clear-pages: F and G carry their plain text; E and G are partly in clear; none in A, B, C, D
- [x] known-keys: the 1877 Army tables fit all seven
- [ ] print: Nagata 1989, the papers of Tani and Kabayama, the Kido diary, the Ōkubo papers, the National Diet Library and DECODE not checked
- [n/a] key-rebuild: the tables are complete
- [x] retry: the doubtful signs were looked at again after the tests

The page images are marked All rights reserved by JACAR and are not included.
