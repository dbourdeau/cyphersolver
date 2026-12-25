# Charles Pinckney to Thomas Jefferson, Madrid, 4 June 1805, and George W. Erving to James Madison, Madrid, 29 October 1807 (not in the catalogue): coded lines in Pinckney's code

Status: in progress (read in part). 16 of 27 cipher words come whole from the attested key (59%). The line to Jefferson makes sense as a whole; three of its eight words use values placed by their neighbours in the code. The two lines of Erving are recorded as "decoded, not read".

Contributed by warrofua (issue #3776; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

Two letters from the American legation in Madrid, each with a few numbers of the code that Pinckney used and left to Erving. Founders Online prints them without a decipherment.

## The key

A code of about 1,700 numbers for words and syllables, in no simple order but with alphabetical blocks. The values come from targets/erving1807aug/key_pinckney.tsv and from decoded words in targets/erving1807. Four values are placed by their neighbours: 141 river, 1507 bra, 290 media, 807 du.

| document | words whole / all | share | state |
|---|---|---|---|
| pinckney4jun1805: Charles Pinckney, Madrid, to Thomas Jefferson, 4 June 1805 | 5/8 | 62.5% | read in part |
| erving29oct1807: George W. Erving, Madrid, to James Madison, 29 October 1807 | 11/19 | 57.9% | decoded, not read |

## Support

The editors' own note says that Pinckney and Monroe advised on 25 May 1805 to take both Floridas and the country west of the Mississippi. Issue #3776 cites the wording "to the Rio Bravo" from the Papers of James Madison, Secretary of State Series 9, pp. 399-401 (not checked here).

## Checks

- All numbers compared with copies of the two Founders Online pages (Wayback Machine): no difference from issue #3776.
- Every value used was looked up again in key_pinckney.tsv and erving_groups.txt.
- Too short for a statistical test.

## Transcription doubts

- the manuscripts were not seen; the numbers are those of the edition.

## Remaining gaps

- pinckney4jun1805.g06 `141` ([river]) - blocker: open-codes: placed by its neighbours
- pinckney4jun1805.g07 `1507. 374` ([bra]uo) - blocker: open-codes: 1507 placed by its neighbour
- pinckney4jun1805.g08 `71. 290. 1590. 38` ([immediately]) - blocker: open-codes: im, te and ly are known; 290 placed by its neighbours
- erving29oct1807.g04 `831. 594` (#) - blocker: open-codes: 831 open; 594 is n
- erving29oct1807.g05 `265` (#) - blocker: open-codes: open
- erving29oct1807.g06 `869` (#) - blocker: open-codes: open
- erving29oct1807.g07 `457` (#) - blocker: open-codes: open
- erving29oct1807.g10 `891` (#) - blocker: open-codes: open
- erving29oct1807.g14 `1387. 1107. 1635. 248` (#) - blocker: open-codes: con- and -tion known; 1107 open; 1635 is py in the key, which does not fit here
- erving29oct1807.g17 `807. 1473` ([duke]) - blocker: open-codes: 807 placed by its neighbours
- erving29oct1807.g19 `1286. 916` ([frias]) - blocker: open-codes: the code gives friend-as; the Duke of Frias is meant

## Escalation

- [x] siblings: the key comes from Erving's letters of 1807.
- [x] clear-pages: the clear text around the code used.
- [x] known-keys: Pinckney's code applied.
- [x] print: both editions.
- [ ] key-rebuild: other letters of Pinckney in this code would give 141, 1507 and 290.
- [ ] retry: after the key is extended.
- [ ] physical: the State Department copy of the letter of 1807 may carry a clerk's decipherment.

## Who

Feyseel Nur: the key table (targets/erving1807aug). warrofua, with Anthropic Claude: both letters found and decoded (issue #3776). The editors of the Papers of Thomas Jefferson gave six values. Reviewed for the maintainers by an AI agent.
