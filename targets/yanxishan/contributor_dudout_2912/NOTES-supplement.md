# yanxishan supplement: tables for three more private codes, and negative tests

Contributor: Brice Dudout (with Claude agents), 29 December 2026. Keys only, partial. **No unsolved telegram is read here**, and nothing else in `targets/yanxishan` is changed.

Yan Xishan papers, Academia Historica (Taipei), 116-010108-... All codes below are private four-digit codes. The pairs come from telegram forms where the plaintext is written over the code groups.

## What is added

| Code | Correspondence | Documents | Distinct groups |
|---|---|---|---|
| 心密 | Wu Peifu to Yan Xishan, April to October 1924 | 0462-013, -025, -032, -036, -038, -041, -049 | 244 |
| 昌密 | Wu Peifu to Yan Xishan, 28 March 1924 | 0462-012 | 81 |
| 通密 (1926) | to Yan Xishan, from Qiao Dingnian (5 July 1926) and Ma Jizhen (14 November 1926) | 0621-005 (file copy 0127-005), 0622-007 (file copy 0127-063) | 116: 87 net, 29 doubtful |

- `frozen/tests-2912/frozen/`: the 心密 and 昌密 tables, as used in the tests. Only groups with four legible digits are listed.
- `frozen/sheets/`: the eight transcriptions behind them. `?` marks a doubtful digit.
- `frozen/tongmi-1926/`: the two transcriptions and the merged 通密 table. `status` is `doubtful` when the transcriber doubted a digit or a character.
- `frozen/tests-2912/`: criterion, program, targets and results of the tests, copied byte for byte.
- `check_supplement.py`: rebuilds the 通密 table and recounts the figures below.

The two 1926 telegrams share four groups, each with the same character: 3251 日, 4400 一, 5418 電, 6506 縣. This supports one code book for both.

The sheets, criterion and results are in French.

## Tests: all fail
Targets: three intercepted telegrams of 31 October and 1 November 1924 with no plaintext. 0478-077 (code 通密) and 0478-078 (code 巡密) are from Wu Peifu to third parties. 0478-062 (code 真密) is from Zhang Xiyuan to Wu Peifu.

Bar: coverage of at least 0.85, at least 0.30 above the best of 200 random tables of the same size, and a plausible sentence.

| Table | 0478-077 (41 groups) | 0478-078 (86) | 0478-062 (20) |
|---|---|---|---|
| 心密, 244 groups | 3 = 0.073 (best random 0.122) | 2 = 0.023 (0.093) | 0 (0.150) |
| 昌密, 81 groups | 0 (0.073) | 1 = 0.012 (0.047) | 1 = 0.050 (0.050) |
| 通密 1926, 116 groups | 0 | 1 = 0.012 | 0 |

- The three hits of 心密 on 0478-077 are 7420 面, 3827 兄 and 3167 可. They are within chance and give no sentence.
- The 通密 1926 row has no random tables. Chance alone gives about 0.48 hits on 0478-077. With the 87 net groups only, the three counts are the same.

### What the failures mean
**The 0.85 bar could not have been reached even with the right code book.** The tables are too small. As a check made after the tests, we covered each 心密 telegram with the table of the six others: 89 of 301 net groups (0.296), from 0.214 to 0.600 per telegram. The useful comparison is therefore 0.073 against about 0.3.

This speaks against 心密 for 0478-077 and 0478-078, but does not exclude it: the addressees and subjects differ, and the seven 心密 telegrams share set phrases. For 昌密 (one telegram) and 通密 1926 (two) the evidence is weaker. We found no sign that any of the three targets uses one of these books, including the 通密 of 1926, which has the same name as the code of 0478-077.

One document agrees with this. In 0479-090 Yan Xishan answers that he does not have the code of telegrams 東四 and 東五, the numbers written on 0478-077 and 0478-078. The catalogue dates it 1 December 1924; 1 November is possible.

## Limits
- **One pass by one model, not checked by a person.** The digits were read from screen captures, often under the ink of the plaintext.
- The tables contain probable misreadings. In 心密, 19 characters have two groups, several one digit apart (務 3032/3033, 特 4878/4879, 是 2657/2757). They are kept as read.
- 心密 has three groups with two readings: 8468 自/至, 2358 扺/抵, 6564 乞/祈. Four characters are doubtful: 1666, 4646, 7714, 8230.
- 昌密 counts 81 groups with legible digits, but 6297 has no character, and 8114 重 and one of two readings of 3256 同 are doubtful.
- 0462-036 is weak: 25 of 87 private groups are legible in full. Its catalogue date (13 October 1924) does not fit its closing word 梗, which stands for the 23rd.
- 0462-038 is dated 13 October 1924 in the catalogue; a note on the form gives 15 September.
- 通密 1926: 完 (8321, 8725), 運 (1138, 1178) and 恩 (3517, 3576) have two groups each, so a digit may be wrong. 8894 兩, 3689 幕 and 8514 因 were each also read once, doubtfully, as 入, 擬 and 回.
- **The tests were not blind.** For 通密 1926 the common groups were counted before the criterion was written. For 心密 the transcriber had already reported the three common groups with 0478-077.
- **The program was corrected on the same day.** The first run gave 0 for every random table, by mistake. The criterion and the coverages did not change.
- The three targets were also transcribed by a model. The 0478-062 groups used here differ from `criterion-frozen/CIBLE-0478-062-groupes.txt` in four places (9573/9533, 7448/7458, 4337/4333, 5578/5378). The number of hits is the same with either version.

## Hashes
- `SHA256SUMS-avant-mesure.txt` was made before the first run, `SHA256SUMS-apres-correction.txt` after the correction. Both are unchanged.
- In the first list two lines do not match the files here, as expected: `mesure.py` (the first version was not kept) and `CRITERION-tables-1924.md` (a section on the correction was added). The criterion without that section, ending in one newline, still gives the first hash, fb0d65e5...
- The result files were not in those lists. `frozen/MANIFEST.sha256` records every file under `frozen/` as published.

## Replay
```
python3 -X utf8 -I -B check_supplement.py
cd frozen/tests-2912
python3 -X utf8 -I -B mesure.py frozen/v195-taiwan-table-xinmi.tsv frozen/cibles.txt 20261229
python3 -X utf8 -I -B mesure.py frozen/v195-taiwan-table-changmi.tsv frozen/cibles.txt 20261229
```
The last two outputs together are exactly `RESULTAT-tables-1924.txt`.

## Earlier work
On 29 December 2026 we searched `catalogue.json`, `research/leads.json`, `targets/` and `unsolved.htm` for the ten documents, the two file copies and the names 心密, 昌密 and 通密: no mention. No open pull request matched. The existing `yanxishan` folder (PR #4800) covers other codes (今密, 平密, 備密) and the first test on 0478-062. **DECODE was not consulted for this supplement**, nor was the printed literature.

## Not here
No image is included; they were viewed on the Academia Historica site for private use. The file names of captures in the sheets are kept as written.

Credit: Academia Historica (documents and file copies). Transcriptions and tests by Brice Dudout with Claude agents.
