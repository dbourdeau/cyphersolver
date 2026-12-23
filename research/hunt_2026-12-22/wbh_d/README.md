# Lane wbh_d: CAW-WBH I.301.8, files outside 640, 646, 648 and 652-672 (22 Dec 2026)

Result: 2 ready, 2 held. 11 PDFs were delivered (1,146 pages); every page was seen on contact sheets.

## Route
The coordinator's downloader fetched the archived PDFs; this lane made no request to web.archive.org. Pages were triaged on
contact sheets (15 or 24 a sheet), then raw ciphertext and selected sheets were opened larger. Faint pencil pages in 642 and
the fully interlined intercepts were judged from the contact sheets only.

`lookup.py <groups>` searches `wbh_index.json` (1,306 catalogue entries and 9 leads of this archive). `build_records.py`
writes `ready.json` and `held.json`. `unlisted_urls.json` holds 20 addresses added to the downloader's list.

## Pages
| File | Pages | Content | Unread ciphertext |
|---|---|---|---|
| 629 | 12 | office papers, newspaper, travel costs | none |
| 641/1 | 130 | Poznań station, clear press and service radio, 1919-21 | none |
| 642/3 | 130 | Kraków station, clear press radio | p. 3 (ready) |
| 642/4 | 130 | Kraków station, clear press radio | none |
| 642/5 | 61 | Kraków station, clear press radio | none |
| 647/1 | 130 | cipher-office correspondence | pp. 109, 110 (held, Bentley code) |
| 647/2 | 130 | office correspondence, forms | none |
| 647/3 | 46 | office correspondence | none |
| 649/1 | 130 | translations of decrypts | none |
| 650/2 | 117 | NATISK intercepts, July-August 1920, with Russian readings between the lines | p. 23, lower message (ready) |
| 651/1 | 130 | pp. 5-35 translations; pp. 37-130 intercepts with readings | none; unglossed sheets settled below |

## Excluded: the unglossed five-digit sheets of 650/2 and 651/1, settled one by one
All pages of 650/2 and 651/1 pp. 37-130 were viewed again at a larger size to list every sheet with rows that carry no
reading. Those rows were transcribed (`natisk_check/sheets.txt`) and tested with the frozen pair table of
`targets/natisk1920` at all 100 shifts (`python natisk_check/test.py -t` prints the text). Coverage is the share of digit
pairs that have a value in the table. The control is the best shift on the same digits shuffled. All rows read as Russian
military text in the NATISK system, so none is an open cipher. Digits were copied once and not re-read, so the texts are
a test, not an edition.

| Sheets | Belongs to | Coverage (shift) | Best shuffled |
|---|---|---|---|
| 651/1 p. 68, 69 | parts II, III of Lwów 5754, first sheet p. 67 (glossed) | 91%, 98% (0) | 46%, 47% |
| 651/1 p. 73 lower rows | no. 23, 12 Aug; upper rows glossed | 97% (0) | 50% |
| 651/1 pp. 74-75 | no. 25, 12 Aug; opening and end glossed; second copy p. 77 | 94% (0) | 52% |
| 651/1 p. 77 unglossed rows | no. 25 as above, relay 1172 | 94% (0) | 48% |
| 651/1 p. 81 | part III of relay 1215, 13 Aug; same close as 650/2 p. 36 (glossed) | 93% (0) | 53% |
| 651/1 p. 86, 87 | parts II, III of relay 1034, nr 36; pp. 85, 88, 89 glossed | 98%, 95% (0) | 45%, 48% |
| 651/1 p. 99 (and 100, partly glossed) | parts IV, V of Lwów relay, opening p. 98 (glossed) | 97% (0) | 46% |
| 651/1 p. 102, 103 | parts II, III of no. 137, 16 July, opening p. 101 (glossed) | 95%, 88% (0) | 49%, 76% |
| 651/1 p. 104 lower rows, 105 | no. 22, 6 July, 7OG to 2WL; upper rows glossed | 97% (3) | 47% |
| 651/1 p. 106 lower rows, 107, 108 lower rows | relay 403, parts I-III, 5-6 July; other rows glossed | 87%, 83%, 72% (0) | 55%, 51%, 62% |
| 651/1 p. 121 lower rows, 122 | relay 1292, 18 July; opening glossed; pp. 116-117 and 120 carry the same groups | 87% (0) | 49% |
| 651/1 pp. 127 lower rows, 128, 129, 130 | parts V-VIII of no. 31, 18 July, opening p. 123; same text glossed in 650/2 pp. 85-86, 92 | 87%, 88%, 85%, 81% (0) | 57%, 48%, 52%, 46% |
| 650/2 pp. 15, 16 | copies of no. 55, 40 groups, 10 Aug; glossed on pp. 17-22; matched by groups, not tested | - | - |
| 650/2 p. 23, last rows of the upper message | no. 81, 154 groups; glossed copies pp. 37-38, 66-67 | 85% (0) | 46% |
| 650/2 p. 40 | part II of relay 743, opening p. 39; glossed copies pp. 31-32, 41-42 | 93% (0) | 46% |
| 650/2 pp. 52, 55, 56, 59, 60, 87 | no. 14, 306 groups, 10 Aug, 3LN and 1TK; openings glossed on pp. 54, 57-58 | 77%, 96%, 97%, 93%, 97%, 73% (0) | 48%, 46%, 46%, 43%, 55%, 47% |
| 650/2 p. 72 | close of no. 6, 14 Aug, opening p. 71; glossed copies pp. 13, 69, 81 | 98% (0) | 51% |
| 650/2 p. 114 last row, 115 | 7OV and 8NQ, 21-22 July; other rows glossed | 81% (1) | 48% |

- 651/1 p. 103 (17 pairs) and p. 108 (46 pairs) are too short for the coverage figure to decide alone. They are excluded
  because they are the numbered last parts of messages that read on their other sheets.
- 650/2 p. 111 is a short copy of the message glossed on pp. 112-113 (nr 52, 140 groups, preamble 876534).
- 650/2 pp. 52 and 87 are bad receptions of no. 14; pp. 55-60 give the clean text.
- The four-digit address groups that open many of these messages were not tested. The repository counts them as gaps in
  the NATISK messages (as in 6979), not as messages of their own.
- Not a sheet of these two files: 647/1 p. 112 forwards 14 cipher telegrams from Kowno (26 Feb 1920); its enclosures are
  not in this part.

## Left
- Not delivered: 628/1, 628/3, 628/4, 631/1-5, 632/2, 632/3, 632/5-7, 649/3, 650/1, 651/2.
- No archived address confirmed: 628/2, 632/1, 632/4, 641 after part 1, 642/1-2, 644, 649/2, and other I.301.8 numbers.
- 650/1 was sampled every ten pages by `research/sweep_2026-12-12_agn_en_clave`; it still needs full paging.
