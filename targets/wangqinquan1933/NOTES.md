# Wang Qinquan's "three new cipher-telegram methods for wartime", proposed to Chiang Kai-shek, 30 November 1933

Status: explained. A colonel's proposal gives three ways to encipher the standard telegraph code without a code book, with keys and ten worked examples. The written keys reproduce 8 of the 10 examples exactly and 38 of 40 digits. The other two differ in one digit each, apparently slips in the proposal. No telegram in these systems is in the item. Site page left to the maintainers.

## Source

Academia Historica (國史館), Taipei, Chiang Kai-shek papers (蔣中正總統文物), 特交檔案/一般資料, file 一般資料—專件（三）,
item **002-080200-00357-004**, 40 images, dated 6 Dec 1933 in the catalogue. Catalogue description:
王琴泉呈蔣中正綏靖華北收復失地之意見書與創練鄉團綏靖地方利用退伍軍官勾勒精壯之意見書及適於戰時使用之三種新密電碼. Viewed on
the archive's online viewer with a free member account. The images carry the archive's licence and are not
reproduced here.

On the images (14 Dec 2026):
- P.1 is the cover, 陸軍步兵上校王琴泉, and P.2 a personal record (42, from 河北肥鄉, a graduate of the 陸軍部陸軍速成學堂
  infantry course).
- P.3 onward holds his proposal on pacifying North China and recovering lost territory. P.30 is inside his second
  proposal, on village militia. P.5-P.29 and P.31-P.34 were not opened.
- **P.35-P.40: 最簡便最確實最適於戰時用之三種密電新法**, to the Commander-in-Chief (中華民國陸海空軍總司令蔣). It is signed and
  sealed by Wang Qinquan, then of 北平德內三不老胡同二十六號, and dated 中華民國二十二年十一月三十日.

## The proposal (P.35-P.40)

- **Preface (P.35-P.36).** No code book to carry or lose. A day's notebook holds several hundred telegrams. Each key
  serves one telegram, so the enemy cannot match codes. Wang once ran a cipher office in the field. He saw books
  lost in retreats and telegrams too slow to decode, and he had earlier built a 密電儀 (cipher instrument) with a
  wheel, later a flat board. Now he proposes three paper methods.
- **1. 百格法 (hundred-grid, P.37-P.38).**
  - A 10 x 10 grid holds 00-99 in order. The key is a pair of label rows written on the left and top edges: 軍密 has
    left 2357918406 and top 4321567098.
  - A pair of plain digits is found in the grid and replaced by its left label, then its top label.
  - 前密, 後密, 中密 and 端密 apply this to the front, back, middle or end digits; 全密 to front and back. One telegram
    can use two keys (軍機密: front by 軍密, back by 機密).
  - A slide rule (尋字尺) is proposed to speed the lookup.
- **2. 單碼代替法 (digit substitution, P.39).** The 統密 table 1234567890 -> 4356908127.
- **3. 單碼加減法 (digit add/subtract, P.39-P.40).**
  - The keys are 捷密 +2500, 報密 -0570, 連密 +5040 and 來密 -0709, applied digit by digit without carry or borrow.
  - There are also changing keys by character count, e.g. 捷密 +2500 for the first 20 characters, +0340 for the next
    30, -5700 for 20, -4020 for 50.
- **Closing (P.40).** All three need one translation into plain code and then one more step. They spare the field
  the burden of code books.

## Replay

`transcription.txt` (keys and examples as written), `key.json`, `decode.py`, `decryption.tsv`, `reading.md`.

| Ex. | Key | Plain | Cipher on image | Replay | |
|---|---|---|---|---|---|
| G1 | 軍前密 | 0015 | 2415 | 2415 | exact |
| G2 | 軍後密 | 0015 | 0036 | 0036 | exact |
| G3 | 軍中密 | 0015 | 0235 | 0235 | exact |
| G4 | 軍端密 | 0015 | 2016 | 2016 | exact |
| G5 | 軍全密 | 0015 | 2436 | 2436 | exact |
| S1 | 統密 | 0352 | 7543 | 7593 | third digit differs (5 -> 9 in the table, 4 on the image) |
| A1 | 捷密 +2500 | 3825 | 5325 | 5325 | exact |
| A2 | 報密 -0570 | 5234 | 5964 | 5764 | second digit differs (2 - 5 = 7; the image has 9, which -0370 would give) |
| A3 | 連密 +5040 | 5060 | 0000 | 0000 | exact |
| A4 | 來密 -0709 | 3810 | 3111 | 3111 | exact |

"0015" is a sample plain code: 軍 here is the key's name (軍密), not the character 軍 (6511 in the standard code).

## Measurement (frozen 14 Dec 2026)

Plants and controls were run first (`decode.py --pre`, kept in `verification/pre_freeze_2026-12-14.txt`):
- Plants: 3,000 of 3,000 round trips.
- Controls: 1,000 random keys. 953 give 0 of 10 examples exact, and the best gives 3 of 10.

The frozen plan (`frozen/PREREG.md`, SHA-256 of `transcription.txt` and `decode.py`) carries an RFC 3161 token from
DigiCert (14 Dec 2026 17:18:20 GMT; only the hash was sent). It set the pass mark at 8 of 10 examples exact and above
the best control. It also stated beforehand that S1 and A2 looked inconsistent on the images.

Result (`verification/run_2026-12-14.txt`): **8 of 10 examples exact, 38 of 40 digits: pass.** S1 and A2 each differ
in one digit.

`docs/_replay.py wangqinquan1933` reports 10 of 10 units exact. That checker compares letters only, so it cannot see
differences between digit strings. `decode.py` is the measure for this target.

## Transcription doubts

- S1 result: read 7543 (P.39). The third figure is a clear 4. The table row 4356908127 is clear, and its fifth figure
  is 9.
- A2 key: read -0570 (P.39). The second figure could be a 3 in this hand, and -0370 would give the written 5964. A2
  result: read 5964 (P.40).
- 來密 key: read -0709. An earlier rough reading had -0909; at reading size it is -0709, which gives the written
  3111.

## Remaining gaps

- No telegram in these systems is in the item, and whether any office adopted them is not known
  (blocker: no-key-material).
- P.5-P.29 and P.31-P.34 (the two other proposals) were not opened. They do not concern ciphers by the catalogue
  title.

## Escalation

- Siblings at Academia Historica seen 14 Dec 2026: sanzi1938 (1938), the 1939 training text (zhongxun1939) and the
  1931 Feng Yuxiang method (fengyuxiang1931). The 1939 text teaches digit add/subtract and digit-substitution tables
  of the same family.
- Print and online: a web search found nothing on Wang Qinquan's methods.

## Credits

The proposal, keys and examples are Wang Qinquan's (王琴泉, infantry colonel), 30 Nov 1933. Academia Historica holds and
digitised the item. Andrew Beling with AI agents (Claude Opus 5.5) found it, transcribed the keys and examples and
replayed them on 14 Dec 2026. No person has checked the transcription yet.
