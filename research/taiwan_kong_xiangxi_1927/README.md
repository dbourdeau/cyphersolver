# Two telegram drafts to Kong Xiangxi (孔祥熙), June 1927, codes 安密 and 祥密: not deciphered, simple hypotheses tested

國史館 / Academia Historica, Taipei. **Nothing is read here.** This note gives the groups and says what was tried, so that nobody has to try it again.

| Shelfmark | Date | Address | Code named on the sheet | Groups | Struck out |
|---|---|---|---|---|---|
| 002-010100-00009-011 | 5 June 1927 | 孔部長, 393 route Ferguson (福開森路), Shanghai | 安密 | 33 | 1 |
| 002-010100-00009-031 | 18 June 1927 | the same | 祥密 | 26 | 1 |

The catalogue gives Chiang Kai-shek (蔣中正) as the sender; both sheets end with 中正. The forms are those of the headquarters of the National Revolutionary Army. On 011 the day word 歌, the usual one for the 5th, follows the closing and agrees with the date. The address is in clear; the body is only four-digit groups, with no plaintext on the sheet. The images carry a watermark and are not included.

## Transcription

`groups.txt` has the groups in reading order. Three AI readers (Claude) copied the digits without seeing each other's copy, a table or the purpose. **The three copies give the same digits for all 59 groups.** Of the 57 groups not struck out, all three readers call 52 sure (30 of 32 on 011, 22 of 25 on 031). The others:

- 011, 4969: last digit 9, but 1, 4 or 7 possible; 5843: second digit 8, but 6 or 5 possible, first digit 5 or 8.
- 031, 4495: first digit 4 or 8; 4233: third digit 3 or 5, fourth 3 or 5; 6308: second digit 3, 9 or 8.

The same model family made the three copies, so they can share an error. The likely one is the 8 of this hand: it is open at the top and looks like a 6 or a 5. No person has checked the digits.

Repeated groups: 3484 and 0620 twice on 011; 8626 three times and 7697 twice on 031. The two sheets have no group in common.

## What was tested

The criterion and the program were hashed before the copies were compared and before any decoding (local hashes, no outside timestamp; criterion, in French, `9e671c4ef3d45793c0e720308eb5d9d0168ffad69af89779a44c048ffed47717`). The program was corrected once before the run, for a loading error. Four families, each sheet alone:

- **F0**: the public telegraph code as it stands, and the 24 orders of the four digits;
- **F1**: a constant added to the group modulo 10000 (all 10,000 constants);
- **F2**: a constant added digit by digit without carry (all 10,000);
- **F3**: eight codes known as rules from other telegrams: 革密, 新革密, 戰密, 相密 (`targets/gemi1927`), 平密 of 1926 (`targets/pingmi1926`), and three rules from our own files, not in this repository at commit 316dda9fc2d, 帷密 and 集密 (1927) and 參密 (1917). All eight are in `test_rules.py`.

Score: mean log-likelihood of pairs of neighbouring characters, from six late Qing texts unrelated to the telegrams. The family's best member counts. Controls: 200 times, the digits of each place go through a random permutation and the whole family is tried again. Bar: better than all 200, z of at least 5, and at least 85 % of the groups giving a character seen 100 times or more in the texts. A blind judge would then have read the result.

| | 011: controls as good (of 200) | z | usable groups | 031: controls as good (of 200) | z | usable groups |
|---|---|---|---|---|---|---|
| F0 | 28 | 1.16 | 0.375 | 152 | -0.67 | 0.320 |
| F1 | 119 | -0.38 | 0.469 | 153 | -0.75 | 0.480 |
| F2 | 32 | 0.94 | 0.531 | 10 | 1.76 | 0.520 |
| F3 | 171 | -1.08 | 0.281 | 3 | 2.62 | 0.360 |

**No family passes on either sheet**, so no judge was asked and no decoded text is given. The best value, 新革密 on 031 (z = 2.62), is under all three bars.

**Could the test have found it?** The clear text of another telegram of July 1927 was enciphered with a member of each family and cut into pieces of the same length. The whole bar is passed by 5 of 6 pieces of 32 groups and 7 of 8 pieces of 25, for each family, with z between 10.8 and 26.0; the two pieces that fail miss only the 85 % of usable groups. For F1 and F2 this trial used 60 controls, not 200.

**Counted afterwards, no bar.** With one wrong digit in 6 groups, the score still beats the best control for every piece of 32 groups in all four families; for pieces of 25 it does so for all pieces in F0 and F3, 10 of 12 in F1 and 8 of 12 in F2. Reading every 8 as a 6 changes nothing. Reading every 8 as a 5 puts F0 on 011 above its best control (-13.286 against -13.567); that is one of 16 such looks, with controls not redone for the changed digits, and we do not count it.

## What this does and does not say

- 安密 and 祥密 are, on these sheets, neither the public code nor the public code with a constant added, nor one of the eight known rules, unless many digits are misread.
- It does not exclude the **family** of those rules (pages, rows and columns renumbered) with other digits. That is the most natural guess for 1927 and was not tested: with 32 and 25 groups and no plaintext we did not try to recover a table.
- A codebook with its own order is not excluded either.

## Neighbours, and what would help

- 00009-012 is a note in clear to the same person on the same day. Our search notes, made on the archive's viewer, describe another text. We had no copy of it and made no comparison. 00009-030 is in clear, on another matter. 00009-010 and 00009-032 were not opened.
- A clear copy, a reply quoting either telegram, or a second telegram in 安密 or 祥密 with its plaintext would be the way in.
- `research/asia_sinica` lists a request of October 1927 for 仁密 and 安密 code books (03-46-012-01-029, foreign ministry). The name is the same; nothing shows that the book is.

Prior work: on 31 December 2026 this repository had no mention of the two shelfmarks or of a code 祥密 (the characters occur only in 馮玉祥密電), and 安密 only in that list. Nothing outside the repository was searched.

## Files

- `groups.txt`: the groups.
- `test_rules.py`: the test. It needs six texts that are not in the repository: from github.com/garychowcmu/daizhigev20, commit 4a6d6f2088825f132521d848c2ea86cf9c9a7620, 皇朝经世文三编, 四编, 新编, 新编续集, 刘铭传抚台前后档案 and 台案汇录丁集, saved in that order as `c1.txt` to `c6.txt`. The public tables are `targets/sunyatsen/tw.csv` and `cn.csv`, a modern edition.
