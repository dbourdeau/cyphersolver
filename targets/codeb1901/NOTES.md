# Chinese legations' secret code B, 1901: 13 telegrams to the minister in Berlin (PAAA RZ 201/18443-18444)

Status: **read in part**. 2,235 of 2,310 groups (96.8%). Twelve telegrams are read (95% or more); the telegram of image 160 is read in part, 41 of 46 groups.
Solved by Andrew Sabo with Claude agents (issue #3885, 25-26 December 2026), from George Lasry's transcriptions, his description of the code and his first 56 values. Brice Dudout made a second key as a check (PR #4045). George Lasry approved the publication on 26 December 2026.

## The code

Four figures for one character, sent run together in groups of five. The code is the public Chinese telegraph code with rare characters left out and the blocks of the radicals moved to other places. Inside a block the order stays. There is no further encipherment. This was found and described by George Lasry: [Chinese secret code B](https://www.ww1ciphers.com/code/chinese-secret-code-b).

`key.tsv` has 593 values. 414 were set from the sense and the order of the code and are also met by the print, 11 from the sense and the order alone, 168 by the print. 55 of the last were first published by George Lasry.

## The telegrams

| Image | Received | From | Groups | Without the print | Only with it | Slips | Open | Read |
|---|---|---|---|---|---|---|---|---|
| [18443, 117](https://www.ww1ciphers.com/message/paaa-rz201-18443-img117) | 16 February 1901 | Sheng Hsüan-huai, Shanghai, sent on by Yang Ju, St Petersburg | 328 | 307 | 16 | 5 | 0 | 98.5% |
| [18443, 160](https://www.ww1ciphers.com/message/paaa-rz201-18443-img160) | 11 March 1901 | Sheng Hsüan-huai, Shanghai | 46 | 39 | 2 | 0 | 5 | 89.1% |
| [18443, 162](https://www.ww1ciphers.com/message/paaa-rz201-18443-img162) | 11 March 1901 | Yang Ju, St Petersburg | 32 | 26 | 6 | 0 | 0 | 100.0% |
| [18443, 164](https://www.ww1ciphers.com/message/paaa-rz201-18443-img164) | 14 March 1901 | Liu K'un-i, Nanking | 25 | 20 | 5 | 0 | 0 | 100.0% |
| [18443, 171](https://www.ww1ciphers.com/message/paaa-rz201-18443-img171) | 25 March 1901 | Liu K'un-i and Chang Chih-tung, sent on by Lo Feng-luh, London | 431 | 378 | 39 | 8 | 6 | 96.8% |
| [18444, 7](https://www.ww1ciphers.com/message/paaa-rz201-18444-img007) | 14 April 1901 | Chang Chih-tung, Wuchang | 142 | 139 | 0 | 2 | 1 | 97.9% |
| [18444, 10](https://www.ww1ciphers.com/message/paaa-rz201-18444-img010) | 14 April 1901 | Chang Chih-tung, Wuchang | 133 | 116 | 11 | 4 | 2 | 95.5% |
| [18444, 20](https://www.ww1ciphers.com/message/paaa-rz201-18444-img020) | 29 April 1901 | Chang Chih-tung, Wuchang | 481 | 443 | 23 | 9 | 6 | 96.9% |
| [18444, 35](https://www.ww1ciphers.com/message/paaa-rz201-18444-img035) | 7 May 1901 | Chang Chih-tung, Wuchang | 475 | 432 | 20 | 18 | 5 | 95.2% |
| [18444, 50](https://www.ww1ciphers.com/message/paaa-rz201-18444-img050) | 9 May 1901 | Chang Chih-tung, Wuchang | 80 | 72 | 7 | 0 | 1 | 98.8% |
| [18444, 52](https://www.ww1ciphers.com/message/paaa-rz201-18444-img052) | 16 May 1901 | Chang Chih-tung, sent on by the legation in Paris | 63 | 60 | 2 | 1 | 0 | 98.4% |
| [18444, 66](https://www.ww1ciphers.com/messages/chinese-secret-code-b/x-chinese-legation-berlin-1900-1901) | 29 May 1901 | Sheng Hsüan-huai, Shanghai | 17 | 16 | 1 | 0 | 0 | 100.0% |
| [18444, 68](https://www.ww1ciphers.com/message/paaa-rz201-18444-img068) | 30 May 1901 | Liu K'un-i, sent on by the legation in Paris | 57 | 52 | 3 | 1 | 1 | 96.5% |
| **All** | | | **2,310** | **2,100** | **135** | **48** | **27** | **96.8%** |

`reading.md` marks the 135 groups that are read only with the printed text, and the 48 slips. `classes.txt` has the class of every group. `python decode.py --counts` gives the table.

## The contents were already known

- Lü Hai-huan (呂海寰), who received the telegrams, printed 12 of them in 庚子海外紀事, juan 2 ([Internet Archive 02082053.cn](https://archive.org/details/02082053.cn)). The telegram of image 160 is not there.
- A German translation of the telegram of 29 April was made in 1901 (RZ 201/18453, images 42-44). George Lasry's page gives a summary; its six amounts agree with the reading.

So the new results are the code, the reading of the telegrams as they were sent, and image 160.

## How it was solved

1. 25 December: 483 values from the sense, the order of the blocks and the legations' code A, with George Lasry's 56 values as fixed points. This gave 2,111 of 2,310 groups (91.4%).
2. After that Andrew Sabo found the printed texts. They confirmed the values, gave new ones and showed the slips on the wire.
3. One of the 56 values was corrected: 7034 is 銀, not 款.
4. The last three groups of image 117 were cut again. One figure is missing on the wire. With 9 supplied, the end reads 徑, 儒, 儉: the 25th; Yang Ju, the 28th. The first of these groups counts as a slip.

## The second key

`research/codeb1901_second_key/` (Brice Dudout, with Claude agents) has 315 values made from the book and two telegrams. A key made from the April telegram alone was tried once on the May telegram: 153 of 159 occurrences of new values fall on their character, and the best of 200 shuffled keys gets 28. 283 of the 315 values are the same as here, 21 are slips on the wire, and 11 differ or have no value here. In those 11 places the key here is kept. Both keys use the same book, so the second key is not evidence from an independent text.

One correction to the text of the book in issue #3885: on page 97, third column, the first character is 欵 (款), not 數. The telegram itself has 數, so no value changes.

## Doubts

- 每年認還二千萬兩 (image 35): the wire has 十 for 千. The end of the telegram has 二千萬兩, and so does the print.
- 日帥費 (image 68): the print has 日增費. 帥 is the output of the key. The translation takes the words as army costs.
- 百有額支 (image 35): the print has 本有額支.
- 只 / 止 and similar: where the editor of the book changed a word, the reading keeps the telegram.
- 5433 (image 160): 答 or a similar word is expected (英詰俄，如何□). 6593 (image 160) stands just before 豐 in the key, where 豈 is expected (各國豈能). 0325 (image 68) may be 兄 (望兩兄). These three proposals come from issue #3885. They are not in the key and not counted.
- 0350 (image 50): one group stands where the print has two characters, 知取.

## Not checked

- The groups were not compared with the images of the archive.
- The text of the book was compared with the page images only by AI agents.
- No person who reads Chinese has checked the reading or the translation.

The transcriptions are not copied here. Each telegram is linked above.

## Transcription doubts

- end of image 117 (last three groups) - read: 徑, 儒, 儉; checked: decode (image not seen by the project); one figure is missing in the transcription, and 9 was supplied.
- the 48 slips and 27 open groups - read: as in `slips.tsv` and `reading.md`; checked: decode, printed text (images not seen by the project); whether a slip stands on the form or in the transcription is not known.

## Remaining gaps

- image 160, five groups (6593, 2876, 6698, 2943, 5433) - blocker: no-key-material; each number occurs only here, and the telegram is not in the printed book
- the other 22 open groups, in seven telegrams - blocker: open-codes; the print has another character or none, and the number does not fit the block of that character
- 48 slips on the wire - blocker: open-codes; the sense is known from the print, but the groups as sent give another character or none

## Escalation

- [x] siblings - the 13 telegrams were read together; the three other telegrams of the legation on ww1ciphers.com (18442 image 204; 18443 images 74 and 102) are in code A and are not part of this key
- [x] clear-pages - the printed book has 12 of the 13 telegrams; none of the open groups of image 160 can be taken from it
- [x] known-keys - the public telegraph code and code A give the order inside the blocks; used for the values
- [x] print - 庚子海外紀事, juan 2, compared telegram by telegram; the collected works of Chang Chih-tung were not reached as full text
- [x] key-rebuild - 593 values; a second key made separately agrees on 283 of 315
- [x] retry - every open group was tried again with the print; image 160 with the order of the blocks, which gives proposals only

## Credit

- **George Lasry**, [The WWI Cipher Repository](https://www.ww1ciphers.com/): the transcriptions, the description of the code and the first 56 values. [All 13 telegrams on the site](https://www.ww1ciphers.com/messages/chinese-secret-code-b/x-chinese-legation-berlin-1900-1901).
- **Andrew Sabo** (Sydney), with Claude agents, issue #3885: the key, the reading, and the find that the book prints the telegrams. Text CC BY 4.0, code MIT.
- **Brice Dudout**, with Claude agents, PR #4045: the second key, the test on a telegram that was not used for the key, and the correction on page 97.
- Archive: Politisches Archiv des Auswärtigen Amts, Berlin.
