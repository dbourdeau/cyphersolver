# Three Japanese Army telegrams, 1877-1878, in the Army's kana tables (JACAR C09083745600, C09083745700, C08052416600)

Status: **read in part**, 57 of 72 words sure (79.2%). Leads 12326, 12327 and 12328. Contributed by Brice Dudout with Claude agents, 26 December 2026.

| | record | table | words sure | what it says |
|---|---|---|---|---|
| A | C09083745600, Kumamoto to Nozu, 18 Feb 1877 | 1 | 24/27 | the Kuma River area is left aside; the day rests on the garrison; plan to draw the enemy in and catch him in a pincer with the Kokura troops |
| B | C09083745700, Tani to Nozu, 17 Feb 1877 | 9 | 11/13 | a report of a move out by land is not yet certain; all well at Kumamoto for the present |
| C | C08052416600, Watanabe to Ibi, June 1878 | 2 | 22/32 | a visitor, probably the Minister of the Army, comes about the 12th; have quiet and secure lodgings ready |

A and B were sent from Kumamoto in the days before the siege of the castle by the Satsuma army.

## Corrections to the records

- **Dates.** JACAR dates A 11 April and B 17 April 1877. The forms say 18 February and 17 February.
- **Nozu** is the addressee of A and B (box 届), not the sender.
- **川山**, the sender of A (box 出), is unidentified. The telegram left the Kumamoto office. It may be 樺山 (Kabayama, chief of staff of the Kumamoto garrison) taken down by sound; that is a guess.

## System

The 22 kana tables of 1877 (隠語表, JACAR C09084568800): the iroha against its own reverse, moved two places from one table to the next. Satoshi Tomokiyo describes them on Cryptiana (meijiarmy.htm), and `targets/kagoshima1879`, `targets/ogakirice` and `targets/hiroshima1894` use them. Tables 1, 2 and 9 were looked at on the archive images. C names its table in clear (ダイニゴウ). A and B name none.

## Test of the table

`verification/PROTOCOL.md`, the transcription, the script and the corpus were hashed (`verification/FREEZE.sha256`) before any table was applied. The freeze stayed on our machine: it has no outside timestamp. One run:

| | best table | score | next table | best odd shift (never used by the Army) | best of 5,000 random alphabets | family-wise p |
|---|---|---|---|---|---|---|
| A | 1 | -7.09 | -7.97 | -8.12 | -7.50 | 0.0002 |
| B | 9 | -6.67 | -7.84 | -7.74 | -7.08 | 0.0002 |
| C | 2 | -6.76 | -7.81 | -7.91 | -7.05 | 0.0002 |

Each random alphabet was given its best of the same 22 shifts, so p already pays for the choice among 22 tables. The bar, for three telegrams, was 0.0033; 0.0002 is the lowest value 5,000 draws can give.

To run it again, copy the 14 corpus files named in the manifest from commit 8c3eb5033e1 (`targets/`, with `/` written `_`), then `python3 table_test.py CORPUS_DIR ../transcription.txt`. `python3 decode.py transcription.txt` gives `decryption.txt`.

## How the text was read

1. One model copied the signs from the page images. Another copied them from the same images without seeing the first copy. The first copy was settled after seeing the second and enlarging the doubtful signs, and then hashed.
2. The table output is in `decryption.txt`, unedited.
3. The first model divided it into words. Another model, given only the raw kana, the names and the dates, did the same without seeing that reading. The two agree on the sense of all three telegrams and on nearly every word. They differ on 視察 / 出船 in C and on how ヲヒキイレ divides in A.
4. A word counts as sure only if the output gives it without a changed sign. The corrections, all made after the table was known, are listed in the reading files.

No person has checked the signs or the Japanese.

## Transcription doubts

- `ロ` (C, after the header) - read: ロ; checked: image, count; it is rounded and is most likely the separating circle: without it the sheet has the 110 signs it declares.
- `ソ` (C col. 1, signs 7 and 9; col. 8) - read: ソ; checked: image, decode; the sense wants メ, ナ゛ and メ.
- `ヲ` (C col. 2 and col. 6) - read: ヲ, or ヌ; checked: image, decode; same shape twice; ヌ gives 周旋 in col. 6.
- `ユ` (C end of col. 4, end of col. 6, col. 8) - read: ユ; checked: image, decode; the sense wants エ, コ, コ. Unresolved.
- `キ` (C col. 5) - read: キ, or ホ; checked: image, decode, blind copy; ホ gives 取設ケ.
- `サ゛` (C col. 6) - read: サ゛; checked: image, decode; the sense wants タ゛.
- `チ` (C col. 7) - read: チ, written over another sign; checked: image, decode; the sense wants ム.
- `フ゛` (C col. 6) - read: フ゛, faint; checked: image, decode; gives レ, the mark is stray.
- `ム` (C col. 4, sign 2; col. 7) - read: ム; checked: image, decode; clear on the sheet, the sense wants ウ both times.
- `ス゛` (A col. 3) - read: ス with one dot; checked: image, decode; gives イ with a mark.
- `チ` (B col. 1, sign 5) - read: チ, or ケ; checked: image, decode; チ gives リ in 突...ヨリ.
- `ヱ` (A col. 1) - read: ヱ; checked: image, decode; not in the tables, taken as エ, gives ワ in 球磨川.

## Remaining gaps

- C, ten words - blocker: workable; signs listed in reading_c.md. The clear text may be in the neighbouring records.
- A, 鎮台 / 地帯, 十分, 誘キ入レ - blocker: workable; a printed or draft copy would decide.
- B, ヨリ and 突キ - blocker: workable; same.
- A, the sender 川山 - blocker: workable.

## Escalation

- [ ] siblings: C08052416900 (15 June 1878, Watanabe in Osaka) was opened and is about another matter; the records next to A, B and C were not
- [x] clear-pages: none in the three records, one page each
- [x] known-keys: the 1877 Army tables fit all three
- [ ] print: Nagata 1989, the papers of Tani and Kabayama and the National Diet Library not checked
- [n/a] key-rebuild: the tables are complete
- [x] retry: doubtful signs of C enlarged again after the reading

The page images are marked All rights reserved by JACAR and are not included.
