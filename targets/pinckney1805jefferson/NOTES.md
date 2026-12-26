# Charles Pinckney to Thomas Jefferson, Madrid, 4 June 1805, and George W. Erving to James Madison, Madrid, 29 October 1807 (not in the catalogue): coded lines in Pinckney's code

Status: read, under the floor for short texts. 22 of 25 cipher words come whole from the attested key (88%): 7 of 8 in the line to Jefferson, 15 of 17 in the two lines of Erving. The three holes are *immediately* (290), *master* (457) and *duke* (807), whose values are placed.

Contributed by warrofua (issues #3776 and #4053; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

Two letters from the American legation in Madrid, each with a few numbers of the code that Pinckney used and left to Erving. Founders Online prints them without a decipherment. Erving's letter is on NARA microfilm M31 roll 12 (catalog 188605361), frames 0389 right and 0390 left, with no words over the numbers.

## The key

A code of about 1,700 numbers for words and syllables, in no simple order but with alphabetical blocks. The first values come from targets/erving1807aug/key_pinckney.tsv and from decoded words in targets/erving1807. Nine more were found on other pages of the same films, where the words were written over the numbers at the time (issue #4053; the place of each is in key.tsv): 141 river, 268 ci, 831 fe, 869 ng, 891 person, 1107 ne, 1286 fri, 1507 bra, 1685 c. 1286 was *friend* in the older table; the film has "friend" as 1286.943. Three values are only placed: 290 media (between 285 *men* and 295 *me*), 807 du (between 805 *duct* and 814 *down*), 457 master (by the sense, near 460 *mark* to 465 *many*).

| document | words whole / all | share | state |
|---|---|---|---|
| pinckney4jun1805: Charles Pinckney, Madrid, to Thomas Jefferson, 4 June 1805 | 7/8 | 87.5% | read (floor for short texts, 1 hole) |
| erving29oct1807: George W. Erving, Madrid, to James Madison, 29 October 1807 | 15/17 | 88.2% | read (floor for short texts, 2 holes) |

Until 25 December 2026 this folder had 16 of 27 words and Erving's lines as "decoded, not read".

## Support

The editors' own note says that Pinckney and Monroe advised on 25 May 1805 to take both Floridas and the country west of the Mississippi. Issue #3776 cites the wording "to the Rio Bravo" from the Papers of James Madison, Secretary of State Series 9, pp. 399-401 (not checked here).

Erving names the Duke of Frias in clear in the next sentence: he had been sent to congratulate the Emperor. For the fencing master: Augereau taught fencing before the Revolution and lived in Portugal from 1788 to 1791, by Wikipedia as cited in issue #4053. No other source for a fencing school at Lisbon was found, and the word *master* rests on the sense.

## Checks

- All numbers compared with copies of the two Founders Online pages (Wayback Machine).
- The 30 numbers of Erving's letter read on the film by warrofua's agents and again in the review: the print has two wrong, 265 for 268 and 1635 for 1685.
- The words over the numbers looked at in the review on M31 roll 7 frame 0354, roll 8 frame 0101 and roll 12 frames 0373, 0408, 0426 and 0427: each of the nine values as stated.
- Too short for a statistical test.
- No person has checked the reading.

## Transcription doubts

- none: all 30 numbers of the letter of 1807 are clear on the film (read twice). The manuscript of the letter of 1805 was not seen; its numbers are those of the edition.

## Remaining gaps

- pinckney4jun1805.g08 `71. 290. 1590. 38` (im[media]tely) - blocker: open-codes: 290 placed by its neighbours, no place with words over it found
- erving29oct1807.g05 `457` ([master]) - blocker: open-codes: placed by the sense, no place with words over it found
- erving29oct1807.g15 `807. 1473` ([du]ke) - blocker: open-codes: 807 placed by its neighbours

## Escalation

- [x] siblings: Erving's letters of 1807 and Pinckney's despatches on M31 rolls 7, 8 and 12.
- [x] clear-pages: the clear text around the code, and pages of the same films with words over the numbers.
- [x] known-keys: Pinckney's code applied.
- [x] print: both editions.
- [x] key-rebuild: nine values added from words of the time (issue #4053).
- [x] retry: all open numbers tried again with the extended key.
- [ ] physical: the first copy of the letter of 1807 may be in the Winthrop Family Papers, Massachusetts Historical Society (issue #4053).

## Who

Feyseel Nur: the key table (targets/erving1807aug). warrofua, with Anthropic Claude: both letters found and decoded (issue #3776), the film read and nine values added (issue #4053). The editors of the Papers of Thomas Jefferson gave six values. Reviewed for the maintainers by an AI agent.
