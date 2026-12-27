# Sir Dudley Carleton to Sir Ralph Winwood, July-September 1617 (not in the catalogue): Count Henry as "a head of a faction amongst the soldiers"

Status: in progress (two letters read, three read in part, one decoded, not read). 56 of 79 cipher words come whole from the attested key (70.9%; before 45). Nearly all the letters are read. The open pieces are mostly numbers for persons.

Contributed by Joshua Farrow (warrofua), issue #3992 and its comment of 26 December 2026, CC BY 4.0.

## What it is

Carleton, ambassador at The Hague, writes to the Secretary of State during the quarrel between the Remonstrants and the Contra-Remonstrants. The edition of 1775 names many persons above their numbers, but leaves the spelled words in figures. Later passages of 1619-20 are printed with a solution; they use another table.

The project folder `carleton1782` is about another man and another time.

## The key

a 7-10, b 12, c 13 14, d 15 16, e 17 19 20, f 21 22, g 23, h 25 26, i 27-30, l 33 34, m 35, n 37 38, o 39 40 42, p 43, r 47 48, s 49 50, t 51 52, u and v 53 55; empty: 3 4 5 63 65 67 68.

In "a letter from 12" (21 July) the 12 stands alone for a person or place, not for b. The replay gives b there; the reading leaves it open.

| document | words whole / all | share | state |
|---|---|---|---|
| carleton07jul1617: 7 July 1617 (p. 147) | 5/7 | 71.4% | read in part |
| carleton21jul1617: 21 July 1617 (p. 150) | 26/33 | 78.8% | read in part |
| carleton31jul1617: 31 July 1617 (p. 153) | 13/19 | 68.4% | read in part |
| carleton12aug1617: 12/22 August 1617 (p. 160) | 1/1 | 100.0% | read |
| carleton01sep1617: 1 September 1617 (p. 173) | 4/12 | 33.3% | decoded, not read |
| carleton20sep1617: 20 September 1617 (p. 180) | 7/7 | 100.0% | read |

## Numbers for persons and places (added 26 December 2026)

Joshua Farrow found more passages in this cipher in the same book (1, 4 and 29 September, 11 and 30 October 1617; pp. 174, 178, 183, 185, 189, 196) and compared them with letters in clear on the same matters.

| number | value | what proves it |
|---|---|---|
| 100, 214 | the King; the synod | Winwood in clear, 27 August (p. 169): the King will send learned persons to assist at the synod, best if count Maurice or the four provinces ask. Carleton, 20 September (p. 180): 100 will send ASSISTANTS to the 214, asked by the PROVINCES or by 171 (Maurice) |
| 180, 182 | Guelderland, Zealand | p. 183: "190 of 180. 182. 183. and 186." are the provinces that want the King's letter on the synod answered; in clear the four provinces for the synod are Guelderland, Zealand, Friesland and Groningen, in this order. Grotius went to Zealand against the synod (pp. 163, 167), as 177 did to 182 (p. 147) |
| 184 | Utrecht | the chief of 184 were at the meeting at Utrecht (p. 173); 184 opposes the States General, and the next sentence is about the states of Utrecht (p. 189) |
| 189 | The Hague | 180 and 182 send to 189 "at the appointed time" (p. 147); 196 "shall be returned to 189" (p. 174) |
| 196, 270 | Du Maurier; France | "196, who is now presently in 270" (p. 174); in clear the French ambassador was then in France. Not in the passages of this folder |

Not counted, by the sense only (marked "placed" in key.tsv, in [ ] in the reading): 177 Grotius, 178 Uytenbogaert, 181 Holland, 215 Mathenesse. With them the share would be 64 of 79 (81%). Also proposed: 183 Friesland, 186 Groningen, 185 Overyssel, 216 Hogerbeets, 246 the Elector Palatine, 119 England.

The review found the passages of pp. 147, 169, 173, 174, 180, 183, 185 and 189 in the machine-read text of the book, with these numbers and these clear words. The page images of the new passages were not opened in the review.

## Checks

- Pages 150, 153, 173 and 180 compared with the page images: no difference from the issue. Pages 147 and 160 compared only with the machine-read text of the scan.
- `python control.py`: 13 of 13 spelled words with the real key; 2000 shuffled keys give none.
- In a letter of 1619 (p. 335) the edition prints "Raydyre" for a man who offered to kill Barnevelt and Grotius. warrofua reads the figures 50 10 56 42 61 51 20 as Ravoyre, with the other table. This was not checked here.
- No person has checked this reading.

## Transcription doubts

- the manuscript was not seen; the signs are those of the edition.
- 12 on p. 150 stands alone and is read as a number for a person, not as b.

## Remaining gaps

- carleton07jul1617.g01 `177` ([grotius]) - blocker: open-codes: by the sense Grotius; not proved
- carleton07jul1617.g03 `43 47 40 53 27 38 20` (provin[c]e) - blocker: open-codes: the figure for c is missing
- carleton21jul1617.g05 `181` ([holland]) - blocker: open-codes: by the sense Holland; not proved
- carleton21jul1617.g06 `12` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g09 `212` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g12 `53 17 51 52 19 47` ([l]etter) - blocker: open-codes: 53 is u; 33 is needed
- carleton21jul1617.g17 `127` (#) - blocker: open-codes: a person or body, not identified
- carleton21jul1617.g24 `181` ([holland]) - blocker: open-codes: by the sense Holland; not proved
- carleton21jul1617.g25 `114` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g02 `173` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g03 `176` (#) - blocker: open-codes: a person or body, not identified
- carleton31jul1617.g04 `178` ([uytenbogaert]) - blocker: open-codes: by the sense Uytenbogaert; not proved
- carleton31jul1617.g12 `25 40 55 17 3 4` (hou[s]e) - blocker: open-codes: the figure for s is missing
- carleton31jul1617.g16 `9 53 49 17` ([c]ause) - blocker: open-codes: the figure for c is missing
- carleton31jul1617.g18 `178` ([uytenbogaert]) - blocker: open-codes: by the sense Uytenbogaert; not proved
- carleton01sep1617.g01 `178` ([uytenbogaert]) - blocker: open-codes: by the sense Uytenbogaert; not proved
- carleton01sep1617.g02 `179` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g04 `176` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g05 `177` ([grotius]) - blocker: open-codes: by the sense Grotius; not proved
- carleton01sep1617.g06 `215` ([mathenesse]) - blocker: open-codes: by the sense Mathenesse; not proved
- carleton01sep1617.g07 `32 10 51 52 29 37 17 45 50 19` ([m]attine[s]se) - blocker: open-codes: 32 and 45 occur only here; m is 35 and s is 49
- carleton01sep1617.g09 `216` (#) - blocker: open-codes: a person or body, not identified
- carleton01sep1617.g11 `195` (#) - blocker: open-codes: a person or body, not identified

## Escalation

- [x] siblings: six letters of one summer.
- [x] clear-pages: the names printed above the numbers.
- [x] known-keys: the table of 1619-20 is different.
- [x] print: 1775; the French edition of 1759 by the contributor.
- [x] key-rebuild: complete for the letters used.
- [x] retry: the letters of September and October 1617 in the edition (issue #3992, comment of 26 December 2026); after 30 October 1617 the edition has another table.
- [ ] physical: the originals not seen.

## Who

warrofua, with Anthropic Claude: letter table found, passages of six letters read, numbers for persons and places proved from other letters (issue #3992). Reviewed for the maintainers by an AI agent.
