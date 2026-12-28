# Sir James Mackenzie, Lord Royston, to his father the Earl of Cromartie, Edinburgh, 1709-1711: a number alphabet left bare by Fraser

Status: read. 63 of 66 cipher words come whole from the attested key (95%). Seven letters; the three holes are single wrong numbers.

Contributed by warrofua (issue #3938; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

Letters of Sir James Mackenzie, a judge as Lord Royston, to his father, the first Earl of Cromartie: on his lawsuit with the Earl of Bute, on money and on his family. Fraser heads letters 327 and 328 as from "George Mackenzie, afterwards of Rosehaugh". The author argues from the cipher, the lawsuit and the family that Sir James wrote them; this is likely and is followed here.

The letters of 1708-1709 use another cipher, in letters (`royston1708cromartie`).

## The key

Numbers 11 to 32 for the letters in order; i and j are 19, u, v and w are 30. 0 at the end of a word is empty. The letter x is printed between some words of the letter of 8 November 1709; it seems to be only a divider and is left out here. In the review four more words were found that way in the letter of 8 November 1709: "till S. GO x UP, which will not be this TEN x DAYS", and the glossed name Pollock.

| document | words whole / all | share | state |
|---|---|---|---|
| l327: 8 November 1709 (no. 327) | 8/9 | 88.9% | read |
| l328: 10 December 1709 (no. 328) | 3/3 | 100.0% | read |
| l329: 13 December 1709 (no. 329) | 9/10 | 90.0% | read |
| l342: Edinburgh, 15 March 1711 (no. 342) | 9/9 | 100.0% | read |
| l343: Edinburgh, 20 March 1711 (no. 343) | 9/9 | 100.0% | read |
| l344: Edinburgh, 26 March 1711 (no. 344) | 5/5 | 100.0% | read |
| l345: Edinburgh, 19 April 1711 (no. 345) | 20/21 | 95.2% | read |

## Checks

- The numbers of pp. 104, 105, 106, 121, 124 and 126 were compared with the page images in the review, those of pp. 103, 107, 123 and 125 with the page images at the write-up (25 Dec 2026): no difference from the issue.
- Corrected at the write-up from the page images: "rories" (p. 123) belongs to letter 342, which runs from p. 121 to p. 123, not to letter 343; in letter 327 the text has "done by delaying" (the "U" was a scanning error for 14) and a drawn sign ▱, not the letter O, for a person; that letter names no place.
- Shuffling test: control.py.

## Transcription doubts

- `14` (l327.g04, first number of "delaying") - read: d; checked: image, decode, transcription; the scanned text has U, the page image has 14, and Fraser prints "d e l a y i n g" above it.
- The manuscripts were not seen - read: as printed by Fraser; checked: image of the printed pages, decode; the three wrong numbers are listed under Remaining gaps.

## Second copy (issue #4471, 27 December 2026)

Claude agents for Brice Dudout copied the cipher words of letter 329 on p. 106 from the page image before they opened `key.tsv`: groups 1 to 8 of the ten in the letter. All 50 numbers agree, and the key gives the same output. They too read 26 in the first word, where *president* needs 28; the hole stays. They had seen a few lines of `profile.json` before. That order is their own statement; the time-stamp is not from outside. One model, one pass. No person looked at the image. The last two words of the letter and the other six letters were not part of this check.

## Remaining gaps

- l327.g01 `25 27 15 25 24 28 15 28 28 15 12` (prepo[s]sesse[d]) - blocker: needs-physical-access: one s is missing, and the last number is 12 (b) where 14 (d) is needed
- l329.g01 `25 27 15 26 19 14 15 23 29` (pre[s]ident) - blocker: needs-physical-access: 26 (q) printed where 28 (s) is needed
- l345.g02 `30 19 16 13` (uif[e]) - blocker: needs-physical-access: 13 (c) printed where 15 (e) is needed
- The initials A., B., S., M., R are clear letters for persons and ▱ is a drawn sign for a person; they are not part of the count: B. seems to be the writer and A. the receiver, by the sense.

## Escalation

- [x] siblings: the other letters in the same volume were searched for the same signs (scanned text).
- [x] print: the edition explains none of the signs beyond what is said here; two web searches by the author.
- [ ] physical: the manuscripts were not seen.
- [ ] DECODE was not searched.

## Who

warrofua, with Anthropic Claude: alphabet completed from the six glosses, words written out, transcription and translation (issue #3938). Reviewed for the maintainers by an AI agent.
