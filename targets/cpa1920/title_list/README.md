# Printed Little Leather Library title lists against the cpa1920 grid

Work of 24 Dec 2026 (Claude agent, for Brice Dudout). Base: main 564616ff, `key_new.tsv` unchanged. The grid, the
transcription and the runs are WAINUT's work, contributed by lccompany (PR #116).

## Protocol

`PROTOCOLE.md` (French, SHA-256 in `PROTOCOLE.sha256`) was written and hashed before any source page of this session
was opened; `ADDENDUM.md` was written after the lists were transcribed and before anything was counted
(`AVANT-COMPTE.sha256`). The hashes are local, not independently time-stamped. In short: only a period printed list
counts; each list is matched on its own; every title of a list is tried on every key line, number in positions 1-2 and
title from position 3 (with the author of the same entry); a title fits if all known letter cells of the line agree
(at least 3); a line is assigned only if one entry fits; anything else stays a proposal.

Declared prior: on 22 Dec titles of this series had already been picked by eye against the cells. That choice is not
used as evidence here; the matching below is automatic. The idea of looking at this publisher came from it.

## Sources (scans at archive.org; no image is committed)

| file | publication | item, image |
|---|---|---|
| `liste-independent-1916-10-02.tsv` | The Independent, 2 Oct 1916, p. 31 | `sim_independent_1916-10-02_88_3539`, n28 |
| `liste-newrepublic-1917-12-08.tsv` | The New Republic, 8 Dec 1917, p. v | `sim_new-republic_1917-12-08_13_162`, n4 |
| `liste-liberator-1918-04.tsv` | The Liberator, April 1918, p. 43 | `TheLiberator-Vol1No02`, n42 |
| `liste-instructor-1921-01.tsv` | Normal Instructor, Jan 1921, p. 72 | `sim_instructor_1921-01_30_3`, n75 |

All four are the publisher's own advertisements. The lists were typed from the page images by a model, once, and not
checked by a second reader. None of them is numbered.
The 1921 list was found and typed after the first count, so it is not in `AVANT-COMPTE.sha256`; it was counted with the
same script and rules.

## Results

`python compte.py ../key_new.tsv <list>` (standard library; output in `*.resultat.txt`).

| list | lines assigned | letter cells | control: cells shuffled, 2,000 draws |
|---|---|---|---|
| 1916, 1917, 1918 | 11 each (3-11, 14, 15) | 64 | 0 lines in 1,974 to 1,976 draws, never more than 2 |
| 1921 | 5 (3, 6, 8, 11, 15) | 28 | 0 lines in 1,972 draws, never more than 1 |

Line 1 is not assigned (in two lists both volumes of *Idylls of the King* fit), nor is line 2.

Seen after the count, so not a test: in the three 1916-18 lists, lines 3 to 15 follow the printed order of the
advertisement at a constant offset (lines 12 and 13, with too few cells to be assigned, fall on *Carmen* and
*Confessions of an Opium Eater*). Lines 17 and 18 do not follow that order, so none of these lists is the code page.

## Cells an assigned line gives (`cellules-proposees.tsv`)

Not entered in `key_new.tsv`: the weight of a printed title list is the maintainer's decision.

| cell | value | token count | effect |
|---|---|---|---|
| 3/13, 3/17, 3/18 | A, T, H | 3 | A11: Hugo STAHL (the Bureau wrote "S---l") |
| 5/12 | C | 4 | A706: UCP and CP |
| 5/13 | H | 1 | A706.5: "HP", probably a slip for CP |
| 5/29 | W | 1 | A706.1: ATWOOD (rests on the author's name, "G. Bernard Shaw") |
| 9/16 | T | 1 | A887.2: STR (needs the faint figure read as 9, blind shape check of 28 Nov, issue #1061) |
| 9/24 | R | 0 | would give "WIR" where "WIS" is expected: not applied, the token stays open |

`python compte_mots.py .. cellules-proposees.tsv`:

| | tokens | coded words complete |
|---|---|---|
| now | 415/439 (94.5%) | 88/107 (82.2%) |
| with these cells | 425/439 (96.8%) | 96/107 (89.7%) |

These are coded words only, not the README read bar over the sentences, which was not re-measured.

## Still open

- **No title page of the code's own edition was found.** It would give the two-figure numbers that start each line
  (37, 40, 42, 56 ...). The digit cells are therefore untested: that held-out check of the protocol had no object.
- D, E, N at 2/10-2/12 (ARDEN) stay proposals: the 1921 list prints *Enoch Arden - Tennyson*, and cell 2/23 needs
  the longer "Lord Alfred Tennyson" form, seen in no list. Line 2 is not assigned.
- 3/1, 14/2 (digit cells), 18/6, 26/30, the old-code cells, the torn tokens of A0886 and the last token of A887.3.
- 5/12 = C makes the writer of A706 count himself in the UCP, which `reading_a0706.md` notes as unexpected for a CPA
  organizer. The printed title gives C; who Grey wrote for is not established.
- The search was on archive.org full text and the web. HathiTrust, Google Books and the books' own last pages were
  not searched; seven scanned volumes of the series at archive.org show no list in their OCR.
