# Chinese legations' secret code B, 1901: 13 telegrams to the minister in Berlin (PAAA RZ 201/18443-18444)

Status: **read in part**. 2,237 of 2,310 groups (96.8%). Twelve telegrams are read (95% or more); the telegram of image 68 is read in part, 54 of 57 groups (94.7%).
Solved by Andrew Sabo with Claude agents (issue #3885, 25-26 December 2026), from George Lasry's transcriptions, his description of the code and his first 56 values. Brice Dudout made a second key as a check (PR #4045). George Lasry approved the publication on 26 December 2026.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The code

Four figures for one character, sent run together in groups of five. The code is the public Chinese telegraph code with rare characters left out and the blocks of the radicals moved to other places. Inside a block the order stays. There is no further encipherment. This was found and described by George Lasry: [Chinese secret code B](https://www.ww1ciphers.com/code/chinese-secret-code-b).

`key.tsv` has 596 values. 414 were set from the sense and the order of the code and are also met by the print, 11 from the sense and the order alone, 171 by the print. 55 of the last were first published by George Lasry.

## The telegrams

| Image | Received | From | Groups | Without the print | Only with it | Slips | Open | Read |
|---|---|---|---|---|---|---|---|---|
| [18443, 117](https://www.ww1ciphers.com/message/paaa-rz201-18443-img117) | 16 February 1901 | Sheng Hsüan-huai, Shanghai, sent on by Yang Ju, St Petersburg | 328 | 307 | 16 | 5 | 0 | 98.5% |
| [18443, 160](https://www.ww1ciphers.com/message/paaa-rz201-18443-img160) | 11 March 1901 | Sheng Hsüan-huai, Shanghai | 46 | 39 | 5 | 2 | 0 | 95.7% |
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
| [18444, 68](https://www.ww1ciphers.com/message/paaa-rz201-18444-img068) | 30 May 1901 | Liu K'un-i, sent on by the legation in Paris | 57 | 51 | 3 | 2 | 1 | 94.7% |
| **All** | | | **2,310** | **2,099** | **138** | **51** | **22** | **96.8%** |

`reading.md` marks the 138 groups that are read only with a printed text, and the 51 slips. `classes.txt` has the class of every group. `python decode.py --counts` gives the table.

## From proposal to bond

The annual sum of 20 million taels discussed on 7 May (18444, image 35) was a financing proposal.
For Sheng's report received on 29 May (image 66), compare the [bond enclosed with Conger's dispatch no. 776,
FRUS 1901, pp. 129–130](https://history.state.gov/historicaldocuments/frus1901/d93).
The bond itself dates the imperial edict accepting a principal of **450 million Haikwan taels** to **29 May**.
It cites Article VI of the protocol signed on 7 September and specifies 4 per cent annual interest
and repayment over 39 years. Conger reported on 14 October that the bond had been delivered the day before.
The later schedule should be distinguished from the May proposals.

## The contents were already known

- Lü Hai-huan (呂海寰), who received the telegrams, printed 12 of them in 庚子海外紀事, juan 2 ([Internet Archive 02082053.cn](https://archive.org/details/02082053.cn)). The telegram of image 160 is not there.
- A German translation of the telegram of 29 April was made in 1901 (RZ 201/18453, images 42-44). George Lasry's page gives a summary; its six amounts agree with the reading.

- The telegram of image 160 is in print too, as reported by Seitaro Nakagawa on 27 December 2026 ([Zenodo](https://doi.org/10.5281/zenodo.25669366), CC BY 4.0): 義和團運動 (盛宣懷檔案資料選輯 7, Shanghai 2001), p. 545, no. 1650. Nakagawa posted the printed text in issue #3885 on the same day: 效电已分转俄使。而李相云，满洲事各国岂能揽越？催订甚急，能否由全权商各使未可必。英诘俄，如何答？请探奏。宣。号。 It has 46 characters, one for each group; only one differs from the key (而, where the wire has 向). We have not opened the photograph of the page. We said before that this text was new; that was wrong.

So the new results are the code and the reading of the telegrams as they were sent.

## A third key, and where the order of the code may come from

Seitaro Nakagawa published a key of 653 numbers made from printed texts of all 13 telegrams ([Zenodo](https://doi.org/10.5281/zenodo.25669366), 27 December 2026). It does not claim to be the first reading. Compared by script (review of 27 December): 590 numbers are also in `key.tsv`, and 568 have the same character. The other 22: 11 are left open there, 5 are variant characters (卽/即, 减/減, 旣/既, 疊/迭, 鈔/抄), 6 differ. The 63 numbers that are only there occur once or twice each; `key.tsv` leaves such groups open or counts them as slips on the wire. Later on the same day Nakagawa withdrew three numbers and twenty slips and took over 止 for 2021, 尚 for 1555 and 盛 for 4371, as here (corrected key of 632 numbers in issue #3885, not opened here). This key also uses the printed texts, so it is not a separate source.

For image 160 the key of Nakagawa has a character for each of the five open groups: 6593 豈, 2876 攬, 6698 越, 2943 急, 5433 答. 豈 and 答 are the two that issue #3885 had proposed from the order of the code. 攬 does not stand in the usual order (2876 comes before 攤 2882; 攙, as in 攙越, would fit), and 急 already has the number 2954. The printed text has these five characters. 豈, 越 and 答 are now in the key, as read only with the print. 攬 and 急 are not: their numbers do not fit the order, so they are listed as slips and not counted.

**A hypothesis on the source.** Nakagawa proposes that the order of the characters was taken from the official secret code book with the mark 宙 (in use from 1900). Reasons given: Xia Weiqi (社會科學輯刊 2009, no. 4, p. 116, n. 4) quotes its first six entries, 0001 一, 0002 七, 0003 丁, 0004 下, 0005 上, 0006 丈, and `key.tsv` has the first five of them (0006 does not occur); the dates agree; drafts of Sheng of 1901 carry the mark 宙. The first group of image 117 is 1125 宙, before 盛電, which may be the same mark. Nakagawa calls this strongly suggested, not proved. The sources were not opened here.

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
- 日帥費 (image 68): the print has 日增費. 帥 is the output of the key. It is now listed as a slip, and the translation follows the print (corrected by Andrew Sabo, 27 December 2026).
- 百有額支 (image 35): the print has 本有額支. 百 is still counted as read; if it is a slip, image 35 stands at 451 of 475 (94.9%).
- 只 / 止 and similar: where the editor of the book changed a word, the reading keeps the telegram.
- 2876 (image 160): the print has 攬越. 攙越 has the same sense and would fit the order of the code.
- 0325 (image 68) may be 兄 (望兩兄), a proposal of issue #3885. It is not in the key and not counted.
- 0350 (image 50): one group stands where the print has two characters, 知取.

## Not checked

- The groups were not compared with the images of the archive.
- The text of the book was compared with the page images only by AI agents.
- No person who reads Chinese has checked the reading or the translation.

The transcriptions are not copied here. Each telegram is linked above.

## Transcription doubts

- end of image 117 (last three groups) - read: 徑, 儒, 儉; checked: decode (image not seen by the project); one figure is missing in the transcription, and 9 was supplied.
- the 51 slips and 22 open groups - read: as in `slips.tsv` and `reading.md`; checked: decode, printed text (images not seen by the project); whether a slip stands on the form or in the transcription is not known.

## Remaining gaps

- 22 open groups, in seven telegrams - blocker: open-codes; the print has another character or none, and the number does not fit the block of that character. One of them is the filler 0000 at the end of image 35
- 51 slips on the wire - blocker: open-codes; the sense is known from the print, but the groups as sent give another character or none

## Escalation

- [x] siblings - the 13 telegrams were read together; the three other telegrams of the legation on ww1ciphers.com (18442 image 204; 18443 images 74 and 102) are in code A and are not part of this key
- [x] clear-pages - the printed book has 12 of the 13 telegrams; image 160 is in a print of 2001, posted by Seitaro Nakagawa on 27 December 2026
- [x] known-keys - the public telegraph code and code A give the order inside the blocks; used for the values
- [x] print - 庚子海外紀事, juan 2, compared telegram by telegram; the collected works of Chang Chih-tung were not reached as full text
- [x] key-rebuild - 596 values; a second key made separately agrees on 283 of 315
- [x] retry - every open group was tried again with the print; image 160 with the order of the blocks and then with the print of 2001

## Credit

- **George Lasry**, [The WWI Cipher Repository](https://www.ww1ciphers.com/): the transcriptions, the description of the code and the first 56 values. [All 13 telegrams on the site](https://www.ww1ciphers.com/messages/chinese-secret-code-b/x-chinese-legation-berlin-1900-1901).
- **Andrew Sabo** (Sydney), with Claude agents, issue #3885: the key, the reading, the find that the book prints the telegrams, and a review of the translation. Text CC BY 4.0, code MIT.
- **Brice Dudout**, with Claude agents, PR #4045: the second key, the test on a telegram that was not used for the key, and the correction on page 97.
- **Seitaro Nakagawa** (中川晴太郎): the print of image 160 and its text, a third key, and the hypothesis on the code book 宙 ([Zenodo](https://doi.org/10.5281/zenodo.25669366), CC BY 4.0; issue #3885, 27 December 2026).
- Archive: Politisches Archiv des Auswärtigen Amts, Berlin.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- PAAA RZ 201/18444, image 66, May 29, 1901 (received in Berlin) — paaa-rz201-18444-img066: https://www.ww1ciphers.com/m/11002 (Code groups read: ww1ciphers 18, Cyphersolver same, total 21). Credit asked: George Lasry, prior partial reading (11 of 21 groups), 22-23 Dec 2026; Andrew Sabo, key and reading, 25 Dec 2026; Brice Dudout, verification

## Verification of George Lasry's readings (30 December 2026)

Image 66, his only telegram in the list: his 18 code groups against our 17 (`lasry_verification.tsv`,
`lasry_verification.md`). Seventeen agree group for group. The 18th, 06[?]5 = 共, is only in his transcription, with one
figure unread; it is not counted (if the figure is 3, key.tsv has 0635 共). Ours before / his claim / verified:
17 / 18 / 0. Nothing changes: fraction_read stays 0.9684.
