# Sevastopol to Moscow, radiogram SER no. 286, 27 December 1920 (catalogue 13095)

Status: in progress. Read in part: 19 of 32 cipher words come out as the figures stand (59.4%).

## Document

CAW-WBH, NDWP Division II, I.301.8.664, part 1, PDF pp. 104-107. [Scan](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=104). A Polish radio station took it down. 93 groups between clear Russian words in Latin letters (`clear_text.md`). The review compared PDF pp. 104-105 with the scan: the 46 groups agree, but for one overwritten figure. Pp. 106-107 were not compared. Date: the header has 27/12, the Polish log 28/XII; the review saw both on the scan. The earlier note of this project and the catalogue had 28 November. The contributor reads the address as the supply board (ЦУС) and the commissar for ammunition stores (Чрезкомвзрыв), not the Cheka; `snaryad1921` has the same address. On p. 105 the review reads *sajt- rowskiji* where the copy has *sajtič morskih*, probably *сортировки*, “sorting”. The fourth group of that page has an overwritten figure: 988684 in the copy, perhaps 988634, which would give *и* in clear.

## Key

Subtract 128732 and 237821 in turn (`added` A and B in `transcription.tsv`), as whole numbers. Start again with 128732 after every clear passage. The rest is three pairs from 01 to 29, read in the table of the key word **МОРЕ** (`key.tsv`). The table rule is that of the Polish cipher bureau (`targets/moskva1920`). There is no *й*; *и* serves for it. A short last group is filled up with 33 before the number is added.

This project found the key word on 23 December 2026 and drafted the passages (`research/hunt_2026-12-23/wbh_x4/held.json`). `targets/moskva1920` and `targets/dubinushka1920` use the same added numbers with other key words.

`python decode.py` writes `decryption.txt` and counts the words. Pairs above 29 stand in braces.

## Remaining gaps

- thirteen garbled words - blocker: workable; wrong figures in ten groups, one group sent twice, and the end broken off; a second reader should compare them with the scan
- some clear words (sajt- rowskiji, lone, moličestvo) - blocker: workable; spelling of the Polish operator

## Escalation

- [x] siblings - three other messages with the same added numbers
- [x] clear-pages - the clear words were copied; no decipherment on the sheets
- [x] known-keys - the key words of the other messages do not fit
- [ ] print - Soviet sources on Sevastopol of that winter not searched
- [x] key-rebuild - the table is complete
- [ ] retry - a second reader for the garbled groups on the scan

## Credit

Vincent Johansson, with Google Gemini (issue #4771, MIT licence): transcription, text, translation. The Polish cipher bureau of 1920: the added numbers and the table rule. This project: find, key word, draft. No person has checked the reading. The scan is not licensed with this folder.
