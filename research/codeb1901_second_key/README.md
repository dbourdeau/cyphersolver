# Chinese secret code B, 1901: a second key from two printed telegrams

**Issue [#3885](https://github.com/dbourdeau/cyphersolver/issues/3885) came first.** On 25 December 2026 Andrew Sabo (lessoteric) posted there a key and a partial reading of all 13 telegrams in this code, then a check against the printed texts. His key v4 has 593 values. We made ours later the same day, from the same book, and found the issue only when preparing this folder. Our key covers two telegrams and adds no new reading. It is offered as a check of his.

**The two telegrams.** Chang Chih-tung (張之洞) to Lü Hai-huan (呂海寰), Chinese minister in Berlin, received 29 April and 7 May 1901 (PAAA RZ 201/18444, images 20 and 35).

## Credit
- **George Lasry**, [The WWI Cipher Repository](https://www.ww1ciphers.com/code/chinese-secret-code-b): the transcriptions, the description of the system and 56 values. All 56 served as fixed points in our alignment. Neither they nor his transcriptions are copied here.
  His page of the May telegram: [PAAA RZ 201/18444, image 35](https://www.ww1ciphers.com/message/paaa-rz201-18444-img035).
- **Andrew Sabo** (GitHub lessoteric): first solution, issue #3885.
- **Brice Dudout**: this second key, prepared with Claude agents.
- **lessoteric**, issue #3885: the first key and reading, the discovery that the book prints these telegrams, and the correction of one of the 56 values, 7034, from 款 to 銀. We reached the same correction from the print: 8 places out of 8.

**The contents were already known.** A German translation of the April telegram was made in 1901 (RZ 201/18453, images 42-44), and the minister printed both telegrams in his own book.

## The printed text
呂海寰, 庚子海外紀事, juan 2 ([Internet Archive 02082053.cn](https://archive.org/details/02082053.cn)), PDF pages 95-97 and 103-105. The heading of the second telegram is at the foot of page 102.

- [print_1901-04-29.txt](print_1901-04-29.txt), 479 characters
- [print_1901-05-07.txt](print_1901-05-07.txt), 474 characters

One AI agent transcribed the pages and another compared every column with the page image. That gave **one correction**: page 95, last character of the telegram's sixth column, 盡, not 蓋.

Our text and the one in #3885 agree on 952 of 953 characters, variant forms aside. The exception is on page 97, first character of the third column. The page has 欵, a form of 款; #3885 has 數. The telegram itself does say 數 there (group 1940), so the book differs from the wire at that place. This removes one agreement from the count in #3885 and changes no value.

## The test
We wrote down the method and the pass mark, and hashed them, before aligning anything. The key was taken from the April telegram alone, then tried once on the May telegram, counting only values that are not George Lasry's.

| | New values | Occurrences in the May telegram | On their character | Best of 200 shuffled keys |
|---|---|---|---|---|
| **The test, run once** | 209 | 159 | **153 (96%)** | 28 |
| Rerun after two repairs | 209 | 222 | 218 (98%) | 35 |

The first repair is the correction 盡. The second is a fault of ours: we had dropped a single figure 6 from the May telegram, so every group from the 337th on was cut one figure out. We noticed it when comparing with #3885, then found the figure in George Lasry's transcription. The rerun is a description, not a second test.

What the test shows: values fixed on one telegram hold on another. What it does not show: that the two printed texts are free of the editor's changes, since both come from the same book. The hashes were kept locally and not published beforehand.

## The values
[key_values.tsv](key_values.tsv) has 315 values from the two telegrams together, without George Lasry's.

| Class | Rule | Values | Same in key v4 | Wire slip in #3885 | Other |
|---|---|---|---|---|---|
| sure | seen twice or more, always the same character, in the order of the 1871 telegraph table | 109 | 109 | 0 | 0 |
| probable | only one of those two conditions | 147 | 136 | 10 | 1 |
| doubtful | neither | 59 | 38 | 11 | 10 |
| **All** | | **315** | **283** | **21** | **11** |

- **Wire slip** means that #3885 lists the group as an error for another number. The character fits the place, but the group is not a value of the code.
- **The 11 others.** For 2021 and 5476 the book has another word than the telegram (只 for 止, 顧 for 篤), so **key v4 is right and we are not**. Group 1033 is a slip for 1603 在 in our telegram; v4 gives it 姑 from another. The other eight are single sightings, not in v4: 0725, 1655, 2621, 2767, 2867, 3101, 4606, 7401. We would not use them.
- The classes were set by rule and were not changed after the comparison.

With George Lasry's values and our sure and probable ones, 451 of 481 groups are covered in the April telegram and 434 of 474 in the May one. This is coverage by a key made from the same texts, not a reading rate.

## Rerun
`python3 second_key.py units.json site_values.tsv`. The script says where to get the two files. It prints 210 new values instead of 209, 316 instead of 315, and a best shuffled key of 32 instead of 35: one April group is cut differently in the published file (4124; we had 4012, 百, by adding a missing zero).

## Not done
- No person who reads Chinese has checked the text or the values.
- We have not seen the images of the telegrams, only George Lasry's transcriptions.
- The other eleven telegrams were not tried with this key; #3885 reads them.
