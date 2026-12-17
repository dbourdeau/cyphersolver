# Four "agent" ciphers for the Chinese telegraph code: a Nationalist training text of about 1939 (Chen Cheng papers)

Status: explained. A training text teaches four ways to encipher the standard telegraph code without a code book. It has printed keys and exercises, and a student's pencil answers. The replay decrypts both printed received telegrams to 信仰三民主義 (6 of 6 characters each). The keys reproduce the student's two worked answers group for group. No real telegram in these systems is in the item. Site page left to the maintainers.

## Source

Academia Historica (國史館), Taipei, 陳誠副總統文物 (Chen Cheng papers), 文件/國民黨黨務/工作報告, file 中央訓練團訓練教材彙輯
(Central Training Corps teaching materials), item **008-011001-00018-020**, 11 images, catalogue date 1939. Title:
調查演習：密碼的性質種類編製與使用. Viewed on the archive's online viewer with a free member account. The images carry the
archive's licence and are not reproduced here.

On the images (14 Dec 2026):

| Images | Content |
|---|---|
| P.1 | Cover 調查演習. |
| P.2-P.3 | 引言 (introduction). Ciphers matter more in wartime. The "enemy" (the Japanese) set up a telegram-breaking group at its special-service organ in Tianjin in 民國二十四年 (1935), and after the fall of Nanjing a large cipher-research organ in Shanghai, reading the party's, government's and army's traffic. Ciphers must be variable, light to carry and cheap in labour. |
| P.4-P.10 | 密碼實習題 (cipher exercises): four methods, each with its rule, a key and exercises on 信仰三民主義 (0207 0111 0005 3046 0031 5030). |
| P.11 | Note on the reverse table for decrypting method 4, then 結論. |

The text is stencil-duplicated. A student has worked some exercises in grey and purple pencil.

The 結論 calls these 適型密碼 (portable ciphers): methods and a few remembered numbers, with no book. They suit spies,
hence 間諜密碼. It rates the straight-line methods most convenient, the text-key and multiple-table methods more secure, and the table method most secure of all.

## The four methods (printed rules)

All arithmetic is digit by digit without carry or borrow (加法逢十不進，減法借位不還).

1. **直線加減法固定式**: an agreed number (底碼, here 82495) is run on digit by digit under the code and added; the
   receiver subtracts.
   - A harder form adds and subtracts the key-length segments in turn: first segment added, second subtracted, and
     so on.
2. **直線加減法連環式**: an agreed 暗碼 (here 6937) is added to the first code. Each plain code is then added to the next
   (an autokey). A note allows chained subtraction or alternation instead.
3. **文體加減法**: an agreed poem or text in telegraph code is the running key. The example is 萬里赴戎機 (5502 6849 6384
   2051 2894; the printed codes are the standard ones). Each telegram is to use one section of the text in turn (規定每電用一節輪流更換).
4. **複式對照法**: a table of five substitution rows for the digits 0-9. The code's digits go through the rows in turn,
   one digit per row, cycling (一碼用一項，週而復始循環輪用).

## Replay

`transcription.txt` (keys, rules, exercises as on the images), `key.json`, `decode.py`, `decryption.tsv`,
`reading.md`.

| Exercise | Method | On the image | Replay |
|---|---|---|---|
| 1B 譯來電 | 1 | printed cipher 8446 5935 9587 7994 2426 3279 | decrypts to 信仰三民主義, 6 of 6 |
| 2B 譯來電 | 2 | printed cipher 6134 0318 0116 3041 3077 5061 | decrypts to 信仰三民主義, 6 of 6 |
| 1C (alternating form) | 1 | student's pencil 8446 5397 1587 7998 8646 3279 | the key gives the same six groups |
| 4A | 4 | student's pencil 6570 1621 6113 4709 9461 | the table gives 2877 6570 1621 6113 4709 9461; the student left out the first group |

Exercise 1A has no answer written. 2A has only the first group, 6134, which matches. 3A has only the key's codes
written. 1B's printed cipher is the encipherment of 1A.

## Measurement (frozen 14 Dec 2026)

Plants and controls were run first (`decode.py --pre`, kept in `verification/pre_freeze_2026-12-14.txt`):
- Plants: 1,200 of 1,200 round trips over the four methods.
- Controls: 1,000 random keys and tables. Best 0 characters on 1B and 2B, 0 groups on 1C and 1 group on 4A.

The frozen plan (`frozen/PREREG.md`, SHA-256 of `transcription.txt` and `decode.py`) set the bound before the run.
Its RFC 3161 token is from DigiCert, granted 14 Dec 2026 17:16:22 GMT; only the hash was sent. The bound: 1B and 2B
must give 6 of 6, with no control above 1 of 6.

Result (`verification/run_2026-12-14.txt`):
- **1B 6 of 6, 2B 6 of 6: pass.**
- 1C 6 of 6 and 4A 5 of 5 groups agree with the student.

`docs/_replay.py zhongxun1939`: 12 of 12 units exact, reproduces.

## Transcription doubts

- 4A, fourth pencil group: read 4709; the last figure could be 1. The table gives 4709.
- P.4 key stream 8249 5824 9582 4958 2495 8249 under the codes: printed or pencil cannot be told at the viewer's size.
  It does not enter the replay.
- P.6 restates the key as 仍是 82495; the last figure is written like a 6 with a tail. The rule says "still", and 82495
  reproduces the student's 1C.

## Remaining gaps

- No real telegram in these systems is in the item (blocker: no-key-material).
- The text is undated beyond the catalogue's 1939 and names no author (blocker: no-key-material).

## Escalation

- Siblings at Academia Historica seen 14 Dec 2026: sanzi1938 (三字密碼 with 商數表), the 1933 Wang Qinquan proposals and
  the 1931 Feng Yuxiang method. None repeats these four methods.
- Print and online: a web search found nothing on this text. The DB repository has no target from the Chen Cheng
  papers.

## Credits

The training text is the work of an unnamed instructor of the Central Training Corps (中央訓練團), about 1939. The
pencil answers are by an unnamed student. Academia Historica holds and digitised the item. Andrew Beling with AI
agents (Claude Opus 5.5) found it, transcribed the keys and exercises and replayed them on 14 Dec 2026. No person has
checked the transcription yet.
