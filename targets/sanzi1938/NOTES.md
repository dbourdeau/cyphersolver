# The 三字密碼 ("three-character code") and its 商數表 (quotient table), Chiang Kai-shek papers, October 1938

Status: explained. A Nationalist code system of 1938, with its instructions, three worked examples and the specimen quotient table, all on the images; the three examples rebuilt mechanically from their cipher side with the document's own table (read with known key, 13 of 13 characters). No real telegram in this system has been found yet. Site page left to the maintainers.

## Source

Academia Historica (國史館), Taipei, Chiang Kai-shek papers (蔣中正總統文物), 特交檔案/分類資料/軍事, file 陸軍後勤（八）,
item **002-080102-00083-004**, 40 images, item date 31 October 1938. Catalogue description: 郭懺電蔣中正電台故障未收到來電
且陳誠羅卓英李及蘭尚無法聯繫，三字密碼說明書，商數表. Viewed on the archive's online viewer with a free member account;
the images carry the archive's licence and are not reproduced here. Every page bears the Defence Ministry
declassification stamp of 10 Nov 2016 (國防部民國105年11月10日 國辦文檔字第1050005267號函註銷密等).

What the 40 images hold (seen on the images, 14 Dec 2026):

| Images | Content |
|---|---|
| P.1 | Guo Chan (郭懺) to Chiang, Nanyue, 31 Oct [1938] (27 10 31): his radio station has not received recent telegrams; Chen Cheng, Luo Zhuoying, Li Jilan not yet in contact. Received-office number 43129. |
| P.2 | Cover: 三字密碼說明書, marked 極密 (most secret). Number 43130. |
| P.3 | 特點 (merits): 一 絕對機密, 二 節省人力物力, 三 迅速敏捷. |
| P.4 | 三字密碼用法說明 (how to use the code), brush. |
| P.5-P.7 | 舉例 (worked examples) 一, 二, 三, pen: encipher (譯發電) and decipher (譯收電) with the long division written out. |
| P.8 | Cover: 商數表, 極密. Number 43130 series. |
| P.9 | 商數表說明 (how to use the quotient table), with the three examples' table references. |
| P.10-P.20 | Quotient table, section 十一位數 (11-digit quotients), pages 1-11. |
| P.21-P.30 | Section 十二位數 (12-digit quotients), pages 1-10. |
| P.31-P.40 | Section 十六位數 (16-digit quotients), pages 1-10. |

Inferred, not on the images: that the instructions and table were sent with Guo Chan's telegram. The catalogue joins
them in one item and the received-office numbers run on (43129, 43130), but P.1 does not mention them. Who compiled
the system is not stated.

## The system (from P.4 and P.9)

1. Write the telegram in the standard telegraph code (明碼), four digits per character, and run the groups together
   as one long number.
2. Divide it by a number agreed between the two parties, 9999 in all the examples ("此數可隨時變化": it can be changed
   at any time). The remainder is the **電晶**, four digits.
3. The quotient is looked up in the **商數表** and replaced by its eight-digit **電鑰**. Each table has eight columns
   (行) and ten rows (列, labelled 1-9, 0). Column 1 holds the part of the quotient above the millions, ten
   consecutive values per table; columns 2-8 hold the digits for the millions down to the units. The 電鑰 is the
   row of the high part followed by the row of each of the seven low digits. Six tables to a page, numbered
   (1)-(3) down the left and (4)-(6) down the right; values run on by ten per table and sixty per page.
4. The telegram sent is: table page, table number, 電晶, 電鑰. Example one: **2 5 7588 34268693** (P.5, "發電時以
   25 7588 34268693", with arrows naming each part).
5. To decipher, find the quotient from page, table and 電鑰, multiply by 9999, add the 電晶, and split into
   four-digit groups.

The table sections are named by the length of the quotient (11, 12 and 16 digits). The images do not say how the
receiver knows which section to use; the examples name it.

## What the filed table is

The filed 商數表 is a specimen, not a working key, and this changes what the system protected (inferred from what
is on the images):

- In every table read closely (P.10, P.11, P.21, P.23 table 4 and P.31 at reading size; P.12 at about 540 px wide, which `transcription.txt` lists with the others) the digits in columns 2-8 run
  0-9 down rows 1-0 in natural order, so the row label is just the digit plus one. Some later tables have columns
  2-8 left blank.
- Column 1 covers only a narrow band around each example: 9380 onwards (11 digits), 21080 onwards (12 digits) and
  234085700 onwards (16 digits), six hundred to seven hundred values per section. A real five-character telegram
  has a nine-digit high part; a table covering all of them would need about a billion rows (some seventeen million pages of six tables).

So as filed, the secret lies in the divisor and in which page and table hold a value. A working table would have
to scramble the digit columns and the order of the high parts, and would still grow with the length of the
message. The proposal looks like a demonstration of the idea rather than a code in service.

## The three examples

`transcription.txt` (what the images show), `key.json` (the system), `decode.py`, `decryption.tsv`, `reading.md`.

| Ex. | Images | Page, table | 電晶 | 電鑰 | Quotient | Plain code | Clear |
|---|---|---|---|---|---|---|---|
| 1 | P.5, P.9, P.11 | 11-digit, page 2, table 5 | 7588 | 34268693 | 94823157582 | 0948 1367 5267 0006 | 國家至上 |
| 2 | P.6, P.9, P.23 | 12-digit, page 3, table 4 | 6836 | 52036999 | 212341925888 | 2123 2069 1696 0948 | 抗戰建國 |
| 3 | P.7, P.9, P.31 | 16-digit, page 1, table 5 | 5019 | 52770198 | 2340857441669087 | 2340 6233 5592 4920 5932 | 擁護蔣總裁 |

The high parts 9482, 21234 and 234085744 stand in row 3 of table 5 on page 2, row 5 of table 4 on page 3 and row 5
of table 5 on page 1 of their sections, as the 電鑰 say (seen on P.11, P.23 and P.31). The clear texts are slogans of
1938 (general history, not from the item): 抗戰建國 was the programme adopted by the Kuomintang's Extraordinary National Congress in spring 1938, which
also made Chiang the party's 總裁.

## Measurement (frozen 14 Dec 2026)

The plan, the transcription and the key were frozen before `decode.py` was written: `frozen/PREREG.md` (SHA-256 of
`transcription.txt` and `key.json` at its foot), `frozen/PREREG.sha256`, and an RFC 3161 token from DigiCert's
time-stamping service (`frozen/PREREG.md.tsq`, `frozen/PREREG.md.tsr`, granted 14 Dec 2026 16:54:30 GMT; FreeTSA
answered HTTP 500 twice, so DigiCert's public service was used; only the hash was sent).

Before the freeze the agent had checked the document's own long divisions with a calculator line while reading the
images. That checks the clerk's sums, not the replay.

Run once (`verification/run_2026-12-14.txt`):

- **Real key: 3 of 3 quotients and 13 of 13 characters**, the pass mark.
- **Controls as frozen: failed the bound.** The bound was "best control at most 1 of 13". The best of 1,000
  shuffled tables gave 5 of 13 and the best wrong divisor (9000-9998) gave 2 of 13.

Why the controls score (`verification/controls_informative.py`, run after the frozen run, not pre-registered):
the page and table digits fix the high part of the quotient to within ten values, and that alone fixes the leading
characters. Example 3's 擁 is reproduced by all 1,000 shuffled tables and its 護 by 867; example 1's 國 by 909;
example 2's 抗 by 784. No shuffled table and no wrong divisor reproduces a whole example (0 of 3,000 and 0 of
2,997). The frozen bound was set without first checking what a control scores; that is our error and it is kept as
a failed control, not re-scored.

What the result shows: the transcribed numbers, the instructions and the filed table agree with each other, and the
document's examples come back from their cipher side alone. It is not a decipherment of an unknown text: the clear
texts are written on the same pages.

`docs/_replay.py sanzi1938`: 13 of 13 units exact, reproduces.

## Transcription doubts

- none: every number used was read at reading size on P.5-P.7, P.9, P.11, P.23 and P.31, and each one is
  cross-checked by the document's own arithmetic (division and multiplication written out for each example) and by
  the table pages. The grouping "25,758 83426 8693" on P.5 is read as 2 | 5 | 7588 | 34268693 from the arrows and
  labels under it.

## Remaining gaps

- No telegram enciphered in this system has been found (blocker: no-key-material). The 31 Oct 1938 file and the
  Chiang papers of 1938-39 are where to look.
- Whether the system was adopted, and by whom it was compiled, is not stated (blocker: no-key-material).
- Pages P.12-P.20, P.22, P.24-P.30 and P.32-P.40 were seen at low size only and are not transcribed (workable).

## Escalation

- Siblings: Academia Historica holds other 1930s method documents (002-080200-00357-004, 1933, Wang Qinquan's three
  wartime systems; 008-011001-00018-020, 1939 training text; 002-080200-00050-030, 1931, Feng Yuxiang's code). Seen
  on 14 Dec 2026; none mentions 三字密碼 or a quotient table.
- Print and online: a web search for 三字密碼 商數表 郭懺 found nothing. The DB repository's
  `research/asia_sinica/hits.jsonl` (harvest of 28 Oct 2026) carries the union-catalogue record of this item among its
  raw hits; it was not taken further there.

## Credits

The system, its examples and its table are the work of an unnamed compiler of 1938; the item is filed with Guo
Chan's telegram to Chiang Kai-shek. Academia Historica holds and digitised it. Found, transcribed and replayed by
Andrew Beling with AI agents (Claude Opus 5.5), 14 Dec 2026; no person has checked the transcription yet.
