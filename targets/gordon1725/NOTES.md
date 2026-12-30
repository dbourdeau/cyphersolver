# gordon1725: John Hay and Prince James to Admiral Thomas Gordon in St Petersburg, 1725 and 1727

Status: read in part, 83 of 97 cipher words (85.6%). All spelled words are read; 14 code numbers are open, each met once. Blocked.
Contributed by Tarruck Wheeler (issue #5417, December 2026), on earlier work by this project's hunts of 22 and 23 December 2026 and by Joshua Farrow (issue #4107).
Method: key recovered based on plaintext from external sources. Not in the catalogue.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/gordon1725.html)

## The letters

National Records of Scotland, Abercairny papers, GD24; the item is not identified and the letters are not online. Printed with their numbers in
William Fraser, *The Red Book of Grandtully* II (Edinburgh, 1868), which is what was used.

| letter | pages | numbers | cipher words | from the key | by the old copy | open | class |
|---|---|---|---|---|---|---|---|
| [No. 344. John Hay, 2 June 1725](https://archive.org/download/redbookofgrandtu02fras/page/leaf377_w1400.jpg) | 476-479 | 200 | 55 | 46 | 1 | 8 | read in part |
| [No. 346. John Hay, 23 June 1725](https://archive.org/download/redbookofgrandtu02fras/page/leaf380_w1400.jpg) | 480 | 63 | 18 | 17 | 0 | 1 | read |
| [No. 347. John Hay, 25 August 1725](https://archive.org/download/redbookofgrandtu02fras/page/leaf381_w1400.jpg) | 480-481 | 45 | 15 | 13 | 1 | 1 | read |
| [No. 322. Prince James, 3 May 1727](https://archive.org/download/redbookofgrandtu02fras/page/leaf342_w1400.jpg) | 442-443 | 29 | 9 | 5 | 0 | 4 | decoded, not read |

John Hay of Cromlix, later Earl of Inverness, signs *J. Edwards*; James signs *Williams*.

## The key

Numbers up to 134 are letters, one to three for each; there is no order in them. Higher numbers are names and words. Letters stand for figures: {g l q t w} is 10,000. All values are in [key.tsv](key.tsv). The letters also use cover names in clear (Bond is the King, Mrs. Kent the Empress, Milton Petersburg): [cover_names.tsv](cover_names.tsv).

## Evidence

- No. 345 is the clear copy of no. 346. Fraser says so in a note on p. 480.
- The Historical Manuscripts Commission printed short versions of Gordon's own copies of nos. 344, 346 and 347 in 1885 (Tenth Report, Appendix, Part I, nos. 257 to 259, pp. 175 and 176). They have the same words where they are not shortened. One differs: the numbers give *supported*, the copy *supplied*.

## Words with a slip

- No. 344: **disarm'd** is printed 128 90 3 105 33 93 '8 (c i s a r m b); Gordon's copy has *disarm'd*.
- No. 347: **Glasgow** is printed with 49 (b) for l; Gordon's copy has *Glasgow*.

## Remarks

The code numbers stand for *the King*, *the English ministry* and so on; the reading gives the main word in bold and the rest in ( ). Guesses of the contributor, not counted: 270 the court, 302 the King's affairs, 387 the place of writing, 179 Captain Hay. *Waite* and *Johnston* are taken as the Duke of Liria: no. 321, two days earlier, says that he is on his way with a full power in blank. The key should be tried on GD24/5/83 (*Neper*, 20 October 1727).

## What was checked

- All but one of the 337 numbers were compared with the images of pp. 442 and 476 to 481 by an AI agent: they agree. P. 443 has one number, 176; it was not opened.
- Nos. 257 to 259 of the report of 1885 were compared with the letters.
- The key was run over all numbers by script (decode.py --check).
- A web search by the contributor found no reading but the short versions of 1885. DECODE was not searched.
- No person has checked the copy. The original letters were not seen.

## Transcription doubts

- none: the source is a print and every number is clear.

## Remaining gaps

- Code numbers 176, 179, 249, 270, 291, 302, 303, 361, 369, 372, 376, 387, 416, 437 - blocker: no-key-material

## Escalation

- [x] siblings: the four letters in the book with this cipher.
- [x] clear-pages: no. 345.
- [x] known-keys: issue #4107.
- [x] print: the book of 1868 and the report of 1885.
- [x] key-rebuild: done.
- [x] retry: every number compared twice.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5417); Joshua Farrow (issue #4107) for 32 letter numbers; first pairing and alphabet: the hunts of 22 and 23 December 2026 in this project.
