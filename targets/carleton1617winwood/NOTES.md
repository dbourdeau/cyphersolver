# Sir Dudley Carleton to Sir Ralph Winwood, July-September 1617 (not in the catalogue): Count Henry as "a head of a faction amongst the soldiers"

Status: in progress (one letter read, two read in part, three decoded, not read). 45 of 79 cipher words come whole from the attested key (57%). Nearly all the letters are read. The open pieces are mostly numbers for persons and places.

Contributed by warrofua (issue #3992; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

Carleton, ambassador at The Hague, writes to the Secretary of State during the quarrel between the Remonstrants and the Contra-Remonstrants. The edition of 1775 names many persons above their numbers, but leaves the spelled words in figures. Later passages of 1619-20 are printed with a solution; they use another table.

The project folder `carleton1782` is about another man and another time.

## The key

a 7-10, b 12, c 13 14, d 15 16, e 17 19 20, f 21 22, g 23, h 25 26, i 27-30, l 33 34, m 35, n 37 38, o 39 40 42, p 43, r 47 48, s 49 50, t 51 52, u and v 53 55; empty: 3 4 5 63 65 67 68.

In "a letter from 12" (21 July) the 12 stands alone for a person or place, not for b. The replay gives b there; the reading leaves it open.

| document | words whole / all | share | state |
|---|---|---|---|
| carleton07jul1617: 7 July 1617 (p. 147) | 1/7 | 14.3% | decoded, not read |
| carleton21jul1617: 21 July 1617 (p. 150) | 23/33 | 69.7% | read in part |
| carleton31jul1617: 31 July 1617 (p. 153) | 13/19 | 68.4% | read in part |
| carleton12aug1617: 12/22 August 1617 (p. 160) | 1/1 | 100.0% | read |
| carleton01sep1617: 1 September 1617 (p. 173) | 3/12 | 25.0% | decoded, not read |
| carleton20sep1617: 20 September 1617 (p. 180) | 4/7 | 57.1% | decoded, not read |

## Checks

- Pages 150, 153, 173 and 180 compared with the page images: no difference from the issue. Pages 147 and 160 compared only with the machine-read text of the scan.
- `python control.py`: 13 of 13 spelled words with the real key; 2000 shuffled keys give none.
- In a letter of 1619 (p. 335) the edition prints "Raydyre" for a man who offered to kill Barnevelt and Grotius. warrofua reads the figures 50 10 56 42 61 51 20 as Ravoyre, with the other table. This was not checked here.
- No person has checked this reading.

## Transcription doubts

- the manuscript was not seen; the signs are those of the edition.
- 12 on p. 150 stands alone and is read as a number for a person, not as b.

## Remaining gaps

- carleton07jul1617.g01 `177` (#) - blocker: open-codes: a person or body, not identified
- carleton07jul1617.g02 `182` (#) - blocker: open-codes: a person or body, not identified
- carleton07jul1617.g03 `43 47 40 53 27 38 20` (provin[c]e) - blocker: open-codes: the figure for c is missing
- carleton07jul1617.g05 `214` ([synod]) - blocker: open-codes: by the sense the synod; not proved
- carleton07jul1617.g06 `180` (#) - blocker: open-codes: a person or body, not identified
- carleton07jul1617.g07 `189` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g05 `181` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g06 `12` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g08 `100` ([king]) - blocker: open-codes: by the sense the King; not proved
- carleton21jul1617.g09 `212` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g12 `53 17 51 52 19 47` ([l]etter) - blocker: open-codes: 53 is u; 33 is needed
- carleton21jul1617.g13 `100` ([king]) - blocker: open-codes: by the sense the King; not proved
- carleton21jul1617.g15 `214` ([synod]) - blocker: open-codes: by the sense the synod; not proved
- carleton21jul1617.g17 `127` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g24 `181` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g25 `114` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g02 `173` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g03 `176` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g04 `178` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g12 `25 40 55 17 3 4` (hou[s]e) - blocker: open-codes: the figure for s is missing
- carleton31jul1617.g16 `9 53 49 17` ([c]ause) - blocker: open-codes: the figure for c is missing
- carleton31jul1617.g18 `178` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g01 `178` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g02 `179` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g04 `176` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g05 `177` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g06 `215` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g07 `32 10 51 52 29 37 17 45 50 19` ([m]attine[s]se) - blocker: open-codes: 32 and 45 occur only here; m is 35 and s is 49
- carleton01sep1617.g09 `216` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g11 `195` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g12 `184` (#) - blocker: open-codes: a person or body, not identified
- carleton20sep1617.g02 `100` ([king]) - blocker: open-codes: by the sense the King; not proved
- carleton20sep1617.g04 `214` ([synod]) - blocker: open-codes: by the sense the synod; not proved
- carleton20sep1617.g05 `100` ([king]) - blocker: open-codes: by the sense the King; not proved

## Escalation

- [x] siblings: six letters of one summer.
- [x] clear-pages: the names printed above the numbers.
- [x] known-keys: the table of 1619-20 is different.
- [x] print: 1775; the French edition of 1759 by the contributor.
- [x] key-rebuild: complete for the letters used.
- [ ] retry: other letters of 1616-18 in the edition with 100, 173, 176-182, 214.
- [ ] physical: the originals not seen.

## Who

warrofua, with Anthropic Claude: letter table found, passages of six letters read (issue #3992). Reviewed for the maintainers by an AI agent.
