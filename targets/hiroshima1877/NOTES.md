# Hiroshima to the Ministry of the Army, 16 December 1877, in Army kana table no. 1 (JACAR C09084923400)

Status: **read in part**, 7 of the 9 enciphered words sure. Lead 12329. Contributed by Brice Dudout with Claude agents, 26 December 2026.

Major Kawamura (河村少佐), at Hiroshima, asks Captain Hiraga (平賀大尉) of the Hiroshima garrison staff, then at the Ministry of the Army, how to word the endorsement on the merit records of captains who were not wounded and did nothing exceptional.

## The sheet

One telegram form, frame 0963, with three kinds of writing:

- a clear header, タイイチゴウ (No. 1), closed by a circle;
- 23 enciphered kana, closed by a second circle, **with their decryption written beside them in small kana**, sign by sign, by a hand of the time;
- 46 kana in clear.

So the plain text of the enciphered part was already on the sheet. What is added here is the transcription, the check of the table against that gloss, and the reading of the whole.

The form gives 79 characters (字数七十九字). Our copy has 75 kana, plus 6 voicing marks and 2 circles; we have not found which count gives 79.

## System

Table no. 1 of the 22 kana tables of 1877 (隠語表, JACAR C09084568800), described by Satoshi Tomokiyo on Cryptiana (meijiarmy.htm) and used in `targets/kagoshima1879`, `targets/ogakirice` and `targets/hiroshima1894`. Only the first words are enciphered; the question itself is in clear.

## Test of the table against the gloss

`verification/PROTOCOL.md`, the transcription and the script were hashed (`verification/FREEZE.sha256`, made on our machine, no outside timestamp) before any table was applied by program. The gloss had been read by then, as the protocol says. One run, positions out of 23 where the table output equals the small kana:

| copy of the gloss | table 1 | best other table | best odd shift | best of 5,000 random alphabets | p |
|---|---|---|---|---|---|
| blind, by a second model (primary) | 18 | 1 | 1 | 9 | 0.0002 |
| first copy | 22 | 0 | 1 | 10 | 0.0002 |

Each random alphabet was given its best of the 22 shifts. The bar was 0.01. The five misses of the blind copy are on small kana which that copy itself marks as uncertain, except position 17, where both copies have リ and the table gives ク.

To run it again: `python3 -I -B verification/gloss_test.py transcription.txt`. `python3 -I -B decode.py transcription.txt` gives `decryption.txt`. In the manifest, `transcription/` and `scripts/` are the folders of the working copy.

## How the text was read

One model copied the signs and the gloss; a second copied both without being told of tables or meaning. A third model, given only the kana, the date and the ranks and posts of the two men, divided the text into the same words. No person has checked the signs or the Japanese.

## Transcription doubts

- `ツ` (cipher, sign 17) - read: ツ; the blind copy has ワ, with ツ as an alternative; checked: image, decode; ツ gives ク in 勲功.
- `リ` (gloss, sign 17) - read: リ, or ク; checked: image, blind copy; the table gives ク.

## Remaining gaps

- 負傷 - blocker: workable; the kana are certain, the word is chosen from context.
- 勲功 - blocker: workable; one small kana of the gloss is unclear.
- What the records were for is not stated. The reply, if kept, may be in the same volume (陸軍省-西南戦役第３旅団-M10-11-403).

## Escalation

- [ ] siblings: the records next to this one in the volume were not opened. Three other Army kana telegrams of 1877 were looked at: C09081642500 (marked 十八, four pages), C09082601100 (No. 5, partly in clear) and C09082601200 (No. 9, with a gloss). None is read here; `research/sweep_2026-12-12_jacar_kana` tested the openings of the first two.
- [x] clear-pages: the gloss and the clear part are on the sheet
- [x] known-keys: table 1, as the header says
- [ ] print: Nagata 1989, the National Diet Library and DECODE not checked
- [n/a] key-rebuild: the tables are complete
- [x] retry: the doubtful sign was looked at again after the test

The page image is marked All rights reserved by JACAR and is not included.
