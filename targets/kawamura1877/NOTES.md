# Kawamura's kana-and-figure code, Kagoshima, March 1877 (JACAR C09082622500; checked on C09081891200)

Status: in progress. **Read in part**, 25/32 enciphered words sure (78.1%); two steps of the escalation (siblings, print) are open. Lead 12325. Contributed by Brice Dudout with Claude agents, 26 December 2026.

One message in two versions, from Kawamura (川村参軍) at Kagoshima: to Iwakura in Tokyo (frames 0301-0303) and to Sanjō at the Western capital, Kyoto (0304-0306). Some prefectural officials have been arrested and new ones take their place; the rebels are not back yet, but seem to be returning; more troops are needed. The Sanjō version also asks for Iwamura.

## System

A kana followed by a Japanese figure 1-9.

- **Labels タレソツネナラムウノ: one syllable each.** The 90 cells run on in one order. From レ5: アイウエオ to ワヰウヱヲ (50 cells), then ダ, ガ, ザ, バ, パ rows and ン (26), ending at ノ8. So ナ5 = イ, ラ9 = ヲ, ム9 = ゲ, ノ8 = ン. The 13 cells タ1-レ4 and the cell ノ9 are not known.
- **Labels イ to ヨ: whole words.** Five are known because the other version has them in clear: ニ1 鹿児島, ハ1 県官, ヘ9 昨日, ト1 今日, ヌ5 捕縛. Three are not: ロ5, ヨ3 and the group written 七九.
- Kana without a figure are plain text.

`key.tsv` has the whole grid and says which cells have been seen (33 of 76); the others follow from the order alone.

## How it was found

- An earlier attempt of ours (October 2026) read these groups with the Navy's code book of March 1876 (JACAR C11081193900, described by Satoshi Tomokiyo) and failed. The Army's 22 kana tables of 1877 do not apply either: they have no figures.
- On frame 0306, and at the end of 0305, small kana of the time stand beside the groups. They give イ, ヲ, キ, ト, ウ, ケ, ハ, シ, ユ, ビ, ン, ゾ, ヘ. Put in label order they fall into the アイウエオ sequence. The rest of the grid follows, and the plain words of the Iwakura version agree with it (処置, ダイガイ, 拠ルカ).
- So the last frame of the Sanjō version was partly deciphered at the time. We know of no clear copy of the whole.

## Test on another telegram

C09081891200, Kawamura to Torio, 12 March 1877, was named as the test before it was opened in this work. An agent of ours had opened it in October 2026 and set it aside as another system; the model that found the grid had seen only that note, which quotes three groups without their values. Its record also holds a clear copy (訳文, frame 0525). The rule, the protocol and the scripts were hashed first (`verification/FREEZE-1.sha256`, on our machine, no outside timestamp), and another model copied the sheet without being given the rule.

| | result |
|---|---|
| Registered test: language score of the decoded text | **missed its bar.** Rank 7 of 90 rotations (rank 1 was required), p = 0.0134 against 5,000 permutations (0.01 was required) |
| Registered secondary check: agreement with the clear copy | 13 of 13 groups, 9 different cells, 6 of them not seen in C09082622500 |
| After the fact: same agreement for controls | best other rotation 4 of 13; best of 5,000 permutations 7 of 13 |

The score was too weak a test for 13 groups among 31 plain kana. We rest the key on the clear copy, not on the score. The small kana on the coded sheet, copied blind, agree on 12 of 13; the thirteenth was copied ハ where the clear copy has 撞ク.

The grid turns that sheet into ヒゴカイヨリヘイヲアゲハイブヲツクコトハイカガマワスベキヘイスウアルベキヤシキウキキタシ: would it be possible to land troops from the sea off Higo and strike the enemy's back; are there troops to send? Its text was already known from the clear copy, and it is not counted here.

To run it again: take the 14 corpus files named in `FREEZE-1.sha256` from commit 8c3eb5033e1 (`targets/`, with `/` written `_`), then `python3 grid_test.py CORPUS_DIR heldout.txt` and `python3 gloss_check.py heldout.txt` in `verification/`. `python3 verification/grid.py transcription.txt` gives `decryption.txt`, whose last section is the test sheet.

## Date

The two versions carry no date. The volume (発翰 of the corps headquarters) runs from 3 March to 1 April 1877.

## How the text was read

One model copied both versions from the images; another copied the Sanjō version blind (`verification/blind_C09082622500_sanjo.txt`). A third, given only the raw output, reached the same text and sense, and is the reason 大害 is not counted as sure. No person has checked the signs or the Japanese.

## Transcription doubts

- `七` (0305 col. 5, before 九) - read: 七, a clear figure; チ is possible; checked: image, blind copy; no value either way.
- `ツ二` (0305 col. 10) - read: 二, written over, perhaps 三; checked: image, blind copy, other version; the other version has チ, which is ツ三.
- `ツ二` (0302 col. 10 and 0306 col. 3) - read: 二 in both; checked: image, blind copy; the sense wants ツ三 (当地).
- small kana beside ム一 and ム九 (0306) - read: デ and ス or ケ, both faint; the grid gives ダ and ゲ; checked: image, other version; ダイガイ and ゲンレイ in clear there support the grid.
- `ニ一`, `ハ一` (0304) - read: kana ニ and ハ; the figures 二 and 八 look alike; checked: image; the blind copy has 八 for ハ.
- `フ` (0304 col. 5) - read: フ; the blind copy has ワ; checked: other version (イマフヂ).
- `ン` (0301, 0303) - read: ン, written almost like ニ; checked: other version.

## Remaining gaps

- ロ5, ヨ3, 七九 - blocker: no-key-material. The word pages of this code have not been found.
- 当地, 大害 - blocker: workable; a printed or clear copy would decide.

## Escalation

- [ ] siblings: other telegrams of Kawamura or the corps headquarters in this code not searched for beyond our JACAR notes
- [x] clear-pages: C09081891200 has a clear copy; none known for C09082622500
- [x] known-keys: Navy code book of 1876, tried in October 2026, does not fit; the Taiwan Office tables of 1874 in `targets/taiwanoffice1874` give other words
- [ ] print: Nagata 1989, the papers of Iwakura, Sanjō and Kawamura, the National Diet Library and DECODE not checked. On Cryptiana, meiji.htm, meijijapan2.htm and meijiarmy.htm were consulted through a reading tool that found part of the text garbled; no such code was reported
- [ ] key-rebuild: grid rebuilt except タ1-レ4 and ノ9; word pages open
- [x] retry: doubtful signs looked at again at 300 dpi

The page images are marked All rights reserved by JACAR and are not included.
