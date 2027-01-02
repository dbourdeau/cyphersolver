# Soviet four-figure code messages of May to July 1920 (catalogue 6975, 6983, 6987, 6988, 6989, 6990, 6992, 6996, 6997)

Status: read in part (6975, 6987, 6996, 6997); the other five are decoded, not read. Key partial. Two counts are given, because some book words were first
settled from the running text of messages like these. The strict count is used in `profile.json`.

| Entry | Date | Groups | Straight from the book | Strict: also without words settled from running text | State |
|---|---|---|---|---|---|
| 6996 | 24 May | 50 | 44 (88%) | 41 (82%) | read in part |
| 6997 | 24 May | 52 | 41 (79%) | 36 (69%) | read in part |
| 6987 | 12 July | 71 | 67 (94%) | 60 (85%) | read in part |
| 6975 | 16 July | 27 | 23 (85%) | 20 (74%) | read in part |
| 6988, copy A | 18 July | 35 | 28 (80%) | 24 (69%) | decoded, not read |
| 6988, copy B | 18 July | 40 | 33 (82%) | 30 (75%) | decoded, not read |
| 6989 | 16 July | 30 | 24 (80%) | 22 (73%) | decoded, not read |
| 6983 | 14 July | 20 | 13 (65%) | 11 (55%) | decoded, not read |
| 6992 | 10 July | 38 | 23 (61%) | 21 (55%) | decoded, not read |
| 6990 | 16 July | 13 | 5 (38%) | 5 (38%) | decoded, not read |

Repaired groups, conjectures and numbers in clear are holes in both counts. "Decoded, not read" means that most sentences still have holes.

- Documents: CAW-WBH I.301.8.666, part 1 PDF pp. 37-38 (6996, 6997); I.301.8.671, part 1 PDF pp. 7, 13-14, 130, part 2 PDF pp. 9, 19, 20, 72-73;
  I.301.8.670, part 2 PDF p. 48 (6975).
- Images: https://web.archive.org/web/2020id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_671_1.pdf, and in the same way `..._671_2.pdf`,
  `..._666_1.pdf`, `..._670_2.pdf`. Not committed.

## System and key

The code book and its design are described in `../station10ath1920/NOTES.md`. These messages use the labels `jun-1920` in `../station10ath1920/key.txt`, which
come from the cipher bureau's own glosses on 654/2 pp. 1-16 (June-July 1920). Method: **known key applied**. The two May messages show that the labels were
already in use on 24 May 1920. The labels were not fitted to these messages, so their making sense is also a test of the book: 6987 reads "немедленно
донесите", and "ответственности" across six groups in a row.

Book entries settled from running text (marked in `book.tsv`), each fitting its place in the alphabet:

- from 6996 and 6997: 271 добуд, 420 команд, 474 мое, 557 обход. 271, 474 and 557 occur once each in 6996;
- from the July messages: 185 вы, 234 дайте, 390 июля, 596 отве, 644 полн, 734 свое, 773 сп, 781 сто, 901 ще, 948 ющ, 996 end sign;
- from 6975 and 6989: 428 кор, 587 ос, 851 ха, 37 ар, 737 се. 428 and 587 rest on one place name, кор-ос-те-н-ь (Korosten), and on the signature
  ...ос-ов in 6997.

## Repairs

One-digit repairs are listed in `repairs.tsv`. 6996 and 6997 have the same address and signature, which checks their first and last groups. 0084 and 0078
follow the word "номер" and cannot be code groups (08 and 07 are not among the ten middle pairs): message numbers 84 and 78, in clear. They run in the order
of the two times of sending, 20:30 and 13:15.

## Doubts

- 6996, 6997, address: лу-к-ь-я-н-ско-му. "Лукьянскому" is what the groups give; a dropped syllable (Лукьяновскому) is possible.
- 6996, 6997, signature: ко-ло(с)-ов and ко-ос-ов. "Колосов" is likely, not certain.
- 6996: "24 ма" is taken as "24 мая", the date of the message, with the last letter dropped.
- 6997: "Ма-зы-ра" may be a place (Мозырь) or a person's name.
- 1326 (index 248, between даю and де) follows "арм" three times. "12-й" (двенадцатой) is a guess from the 12th Army context, not a proof.
- 6987, third group: the first digit is under a blue pencil stroke; 0509 (радиостанция) fits "начальнику радиостанции".
- 6988: copy A types "zpt" (comma) where copy B has 2474 (the digit 2). The numbers at the start are therefore uncertain.
- 6983: the footer says 25 groups, the header and the strip have 20.
- 6992: "... прибыла конной копи- ... пере- ... ра- ... о- инсп. рад ...". No connected sense.

## Transcription doubts

The checks are the contributor's (chikchikchak), on the scans of the Wayback Machine. The maintainers did not open the scans. `repairs.tsv` lists every group read otherwise than received.

- 6987, third group - read: 0509; checked: image, decode; the first digit is under a blue pencil stroke, and the word (radio station) fits
- 6988, the comma after the first number - read: 2474 in copy B, "zpt" in copy A; checked: image, decode; the two copies differ, so the numbers at the start stay open
- 6996 and 6997, signature - read: ко-ло(с)-ов, ко-ос-ов; checked: image, decode; "Колосов" is likely, not certain

## Remaining gaps

- Book entries not known: 113, 182, 230, 298, 460, 501, 619, 639, 686, 688, 979, 981, 982, 992 - blocker: open-codes; a glossed sheet of any date in 1920 that has them would give them.
- Conjectures marked `[?]`, among them 24 "ал(и)", 104 "бя", 117 "ваш", 248 "12-й", 282 "дош" - blocker: open-codes; no gloss supports them.
- Damaged groups, `[1234]` in `decryption.txt`: 9 in 6992, 5 in 6983, 3 each in 6990 and 6997, 2 each in 6987 and in the copies of 6988, 1 each in 6975, 6989 and 6996 - blocker: illegible; digits lost or wrong in the 1920 traffic, and only 6988 has a second copy.
- 6975, "с ме с ь ю" - blocker: no-key-material; the groups read clearly, the word is not understood.
- The persons in 6996 and 6997 - blocker: no-key-material; no outside source found for them.

## Escalation

- [x] siblings: 654/2 (glossed sheets), and the other strips of 666/1, 670/2 and 671 named above.
- [x] clear-pages: in part, done only for the pages transcribed here. The volumes were not searched page by page for a clear copy of these messages.
- [x] known-keys: the June-July labels fit. No other is needed.
- [x] print: in part. The project checked DECODE, Cryptiana and the Lasry list on 13 December 2026; two web searches on the groups on 28 December. The
  Two more web searches on 31 December 2026 (Polish) found the general studies (Nowik; Ostanek; HistoCrypt 2020, Documents of the Polish-Soviet War) and nothing on this system. The books themselves were not opened.
- [x] key-rebuild: book corrected and extended from these messages, inside the alphabetical order.
- [x] retry: all ten strips decoded again after the last correction of the book.

Not tried: a search of other volumes for second copies of these messages or for more glossed sheets.

## Prior work

George Lasry gives readings of four of these messages on the WWI Cipher Repository (December 2026; his list of 30 December 2026): 6975 (21 of 27
groups by his count), 6987 (64 of 72), 6996 (44 of 50) and 6997 (46 of 52). He uses the same code book, which he calls "Soviet Kod 8", form B. They were
not used here, and which came first is not known. Copied into `ww1ciphers_lasry.md` at his request. The two agree on most groups. In 6996
he leaves 1034, 7841, 6039 and 6844 open (here добуд, обход, мое, лошад), and has "отк" for 8502 (here repaired to отправ) and "когда" for 6165 (here ко).
He also reads catalogue 6998 (29 May 1920) with this book; that message is not in this folder.

## Files

`transcription.txt` and `repairs.tsv` (input), `decode.py` (writes `decryption.txt` and the transcription and decryption of each message in `texts/`),
`texts/<entry>_reading.md`, `texts/<entry>_translation.md` (for the messages with a translation), `profile.json`, `WORKLOG.md`.

Work done by an AI agent (Claude Code, Claude Opus 5.6) on behalf of chikchikchak, 28 and 31 December 2026. No person has checked the readings.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station 8 UG to Station 7 OV, 16 July 1920](https://www.ww1ciphers.com/m/3011). 93% of the words of his text stand without brackets. Our own key on our own transcription gives 87% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
- [CAW-WBH, I.301.8.666/1, p. 38, 24 May 1920](https://www.ww1ciphers.com/m/15413). 83% of the words of his text stand without brackets. Our own key on our own transcription gives 61% letter for letter. State kept: no higher state by our count.
