# Horace N. Allen, Seoul, and New York: two telegrams of 1896 on the Korean railways in the Anglo-American Telegraphic Code

Status: read (2 Jan 2027). 14 of 15 code words (93.3%) in 2 telegrams. Key: a printed code book (1891) and a list of private words that Allen wrote himself.

Contributed by Mikael Hammarlind, with AI-assisted research: issues [#6099](https://github.com/dbourdeau/cyphersolver/issues/6099) and [#6100](https://github.com/dbourdeau/cyphersolver/issues/6100). He asks that the New York Public Library and the Academy of Korean Studies be credited for the letters.

## The texts

| Telegram | Source | Code words | Read | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Allen to TURNHAND, New York, July 1896 | NYPL, Horace Newton Allen papers (MssCol 49), [R3-L4-01-088](https://waks.aks.ac.kr/extdata/project/2016/AKS-2016-KFR-1230009/AKS-2016-KFR-1230009_DES/pdf/R3-L4-01-088.pdf) | 9 | 9 | 0 | read | A |
| New York to Allen, Seoul, 10 October 1896 | NARA RG 84, telegram archive item [207](https://jeonbo.omeka.net/items/show/207) | 6 | 5 | 1 | read | A |

The grade is that of the review (an AI agent, not a person). The scans are linked, not copied.

- **July 1896.** The day is blank or illegible. The contributor thinks 3 July likely, because the French concession was signed that day. The catalogue names James R. Morse and Leigh S. J. Hunt as the receivers (contributor). TURNHAND is the cable address.
- **10 October 1896.** The sender is not identified; Morse is likely (contributor). The telegram answers Allen's of 8 October, which he quotes in a letter of that day (R3-L5-01-057): "There is a rumor afloat that the Seoul Chemulpo R.R. is in the market", and the Russian Minister at Seoul is displeased. *Engineer* and *China* are clear words. The contributor takes the China for the steamer and the engineer for W. T. Carley, from newspapers of October 1896 (not checked).

## The key

*The Anglo-American Telegraphic Code*, 1891 ([Internet Archive](https://archive.org/details/angloamericante00yorkgoog)). `key.tsv` has the words used here. The book leaves words blank on p. 428. On 9 May 1896 Allen wrote to Morse: "I would like to add the following to the code ... Page 428", and gave 16 of them ([R3-L4-01-065](https://waks.aks.ac.kr/extdata/project/2016/AKS-2016-KFR-1230009/AKS-2016-KFR-1230009_DES/pdf/R3-L4-01-065.pdf), pp. 3-4). The whole list is in `allen_list_1896-05-09.txt`. Four of the words occur in these telegrams: Accustom, Acquitment, Acquittal (twice), Acrid.

The copy of Allen's telegram of 8 October (R3-L5-01-057) has its own clear text. It was used as a control and is not counted as a reading.

## The count

Strict: *larcspur* is corrected to Larkspur from the book alone, so it is a hole (the contributor counts it apart as well). "Their" in the last phrase of July is a choice between two printed words, his and their.

## Transcription doubts

- July 1896, day - read: blank; checked: image; the month and year are clear.
- 10 October, *larcspur* - read: larcspur, c for k; checked: image, decode; hole.

## Verification

- Opened at the review (2 Jan 2027): item 207, R3-L4-01-088, R3-L4-01-065 and R3-L5-01-057. The transcriptions agree.
- Code book: Rye, Subduct and Larkspur on page images; Infausting, Mothiest, Covert and Riveting in the scanned text with their values; Thule, Bemingle and Abilities are in the scanned text, but split from their values.
- `python decode.py --check`: 14 of 15, no unmarked difference. `docs/_replay.py allen1896 --check` reproduces.
- Not checked: the page images for Thule, Bemingle and Abilities; the newspapers; the French dispatch of 8 July 1896 that the contributor cites; the catalogue's remark that the July telegram is unread; earlier readings outside this repository.

## Remaining gaps

- larcspur (10 October) - blocker: no-key-material; the book gives the sense, but no clear copy of this telegram is known here

## Escalation

- [x] siblings: Allen's letters of 9 May and 8 October 1896 were used.
- [x] clear-pages: the letter of 8 October has the clear text of the telegram that this one answers.
- [x] known-keys: the code book was found in print; the private words in Allen's own letter.
- [x] print: newspapers by the contributor; not repeated.
- [n/a] key-rebuild: the book is complete, and Allen's list fills its blanks.
- [x] retry: the open word was tried against the book.
