# How Feng Yuxiang's cipher telegrams were read: Chai Zhijian's report to Chiang Kai-shek, 14 January 1931

Status: explained. The method section of a Nationalist intelligence report describes the code books of Feng Yuxiang's camp. It gives the reading rules, two specimen book pages and six worked examples. The six examples replay mechanically from the specimen pages and the rules (decoded 6 of 6, re-encoded 6 of 6). No Feng telegram in this system is in the item. Site page left to the maintainers.

## Source

Academia Historica (國史館), Taipei, Chiang Kai-shek papers (蔣中正總統文物), 特交檔案/一般資料, file 一般資料—民國二十年（一）,
item **002-080200-00050-030**, 8 images, dated 14 Jan 1931. Catalogue description: 柴之堅呈蔣中正天津市防務及租界情形與
馮玉祥密電譯法. Viewed on the archive's online viewer with a free member account. The images carry the archive's
licence and are not reproduced here. The pages seen bear the Defence Ministry declassification stamp of 10 Nov 2016 (P.1 not read, P.3-P.5 not opened).

On the images (14 Dec 2026):
- P.1 was not read: the zoom missed the image.
- P.2 begins Chai Zhijian's report (報告, Tianjin, dated 一月十四日下午十四時): 一、天津王天木九日函, on the Tianjin public security
  bureau's defence arrangements.
- P.6 continues it with (三)各方行動 (the movements of Zhang Zhitan, Li Xijiu and others). It then starts **3、馮玉祥密電譯法**,
  which runs over P.7 to P.8 and ends with Chai's signature and seal (謹呈 總座 柴之堅).
- P.3-P.5 were not opened.

## The method, as written (P.6-P.8)

1. Radio call sign RB (電台呼號RB).
2. A code-book page carries a two-character page label (78 in the specimen). Columns and rows are labelled with
   digits. A character's code is **page label, column label, row label** (譯碼先橫後直). In the specimen 木 stands in
   column 4, row 2, so 木 = 7842.
3. A mark written before a character changes its code:
   - **一反**: page, then row, then column (先直後橫): 木 = 7824.
   - **二反**: the two characters of the page label in reverse order (拐字之位置倒置): 木 = 8742.
   - **三反**: the third character of the code moved to the front (將電碼之第三字移置于前): 木 = 4782.
   - Two marks are applied in turn (依次而譯之): 一反 then 三反, 木 = 2784.
4. English: four letters to a group, the same rules with letters for the labels. The specimen page AE has columns T,
   M and rows B, D, so 九 = AEMB.
5. Each telegram needs three people with three books, one each for 一反, 二反 and 三反. No one can read it alone. The
   books are lithographed and compiled by Feng's side (電本係自編之石印密本).

Reading notes. 拐字 in (四) is read from the brush form and the example: the rule turns 78 into 87, so it means the
page label. Whether the three books differ in content or only in which mark their holder applies is not stated.

## The six examples

`transcription.txt` (grids and examples as written), `key.json` (the rules), `decode.py`, `decryption.tsv`,
`reading.md`.

| Ex. | Image | Marks | Code on the image | Decoded | Re-encoded |
|---|---|---|---|---|---|
| 1 | P.6 | none | 7842 | 木 | 7842 |
| 2 | P.7 | 一反 | 7824 | 木 | 7824 |
| 3 | P.7 | 二反 | 8742 | 木 | 8742 |
| 4 | P.7 | 三反 | 4782 | 木 | 4782 |
| 5 | P.7 | 一反 三反 | 2784 | 木 | 2784 |
| 6 | P.8 | none | AEMB | 九 | AEMB |

## Measurement (frozen 14 Dec 2026)

Plants and controls were run first (`decode.py --pre`, kept in `verification/pre_freeze_2026-12-14.txt`):
- Plants: 500 of 500. Random characters were encoded with random marks and decoded back.
- Controls: 1,000 random relabellings of the rows and columns of both grids. They reach 6 of 6 in 34 of 1,000,
  because five examples share one character on a 3 x 3 grid.

So the frozen plan (`frozen/PREREG.md`, SHA-256 of `transcription.txt`, `key.json` and `decode.py`) sets no control
bound. It asks only for a consistency check. The plan carries an RFC 3161 token from DigiCert (granted 14 Dec 2026
17:13:41 GMT; only the hash was sent).

Result (`verification/run_2026-12-14.txt`): **decoded 6 of 6, re-encoded 6 of 6**. This shows that the transcription,
the rules and the grids agree. Six examples cannot show more. `docs/_replay.py fengyuxiang1931`: reproduces.

## Transcription doubts

- 拐字 in rule (四): the second character is read 拐 from its form. The rule's meaning (page label reversed) is fixed by
  the example 7842 -> 8742, whatever the character is.
- The column labels of the specimen 78 page are 3 4 5 and the row labels 1 2 3. They are clear on P.6 and P.7 and
  consistent across the five drawings.

## Remaining gaps

- No telegram in this system is in the item (blocker: no-key-material). The catalogue's intercepted Feng telegrams
  (002-090400-00005-204, He Chengjun, 6 Jun 1929, and 116-010103-0003-084) have not been opened. They would show
  whether the method reads real traffic.
- The specimen pages give 9 and 4 characters, not a book (blocker: no-key-material).

## Escalation

- Siblings at Academia Historica, seen 14 Dec 2026: the 1938 三字密碼 (targets/sanzi1938), the 1933 Wang Qinquan
  proposals and the 1939 training text. None uses this layout.
- Print and online: a web search for 馮玉祥密電譯法 found nothing. The DB repository has no Feng Yuxiang target.

## Credits

The method was reported by Chai Zhijian (柴之堅) to Chiang Kai-shek on 14 Jan 1931; whoever obtained or worked it out
is not named. Academia Historica holds and digitised the item. Andrew Beling with AI agents (Claude Opus 5.5) found it,
transcribed the method and replayed the examples on 14 Dec 2026. No person has checked the transcription yet.
