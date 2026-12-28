# galvan1887: General P. A. Galván, Guadalajara, to the Secretary of War, 10 February 1887

Status: read. No clear copy was found; the key was found from the cipher alone. 16 of 18 cipher words come out whole and two have one wrong letter each, under the floor for short texts (fewer than 40 cipher words, at most 2 holes).
Found by tox5tox5 (issue #4569, 27 December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11796 pp. 23-24](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11796.pdf#page=23) | Gen. P. A. Galván | Guadalajara, 1887-02-10 | none found | 92 | 18 | 16 | 0 | 2 |

## The key

The units figure gives the letter within a row, the tens figure one of three rows. A dash is a cell that does not occur.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **4, 6, 7** | s | a | o | r | e | b | - | c | u | - |
| **2, 8, 9** | ch | n | i | t | - | - | p | - | - | - |
| **1, 3, 5** | j | - | d | l | - | - | h | - | m | - |

b, ch, p, j and h rest on one sign each.

## How it was found and how far to trust it

By the contributor, a computer search for a table of three rows that gives Spanish (`search.py`, see "The search"). The five cipher passages are plain Spanish and join the clear words around them: *porque de lo contrario si la efectúa **de noche** ... y si de **dia no se hace** la jornada completa*. 40 different numbers fall into 18 cells, and 90 of 92 agree with the text. *la oscuridad perjuicio* has no link between the two words; this is what the numbers give.

The statistical test of the repository (`_validate.py`) is "weak" when every number is a sign of its own: the reading scores -2.095 per letter, the best key fitted to the shuffled numbers -2.246, with 92 numbers of 40 kinds. When each cell of the table (row and units figure) is one sign it passes (best refit -3.267). The rows of the tens are taken as known in the second test.

## The search

The contributor posted the program on 28 December 2026 (`search.py`): simulated annealing over the row of each first figure and the letters of the 30 cells, scored with a four-letter model of Spanish. It has no sign for *ch*.

- **Contributor's runs** (figures as reported), with a small sample of Spanish. The table came from 24 starts, five of which ended at the best score, four with this text. Two numbers were changed by hand, each used once: 20 to *ch* (*de noche*) and 75 to *b* (*subsiste*). In a second run of 60 starts, on 52,063 letters without this letter, two other tables came within 0.8 and 2.1 of the best score. The contributor therefore advises to keep the word "weak".
- **Review's run** (AI agent, 28 December 2026), same program, 400,000 letters of Spanish books from the project's corpus `es-gutenberg` (letters 2,000,000 to 2,400,000, without accents and spaces). 9 of 24 starts (seeds 0 to 23) end at the same best score, -195.5, with *denopelaoscuridadverjuicio, claces, temerundescandamiento, dianosehace, subsisteelmismotemoranterior*. The next different text has -217.2. This is the text of the folder except for 20 (*ch*) and 26 (*p*), which stand once each; *subsiste* comes out without a change by hand.
- **Control:** the same numbers in random order, four times, 12 starts each: best score -278.7.

So with a larger sample of Spanish the search finds the table by itself and no other table comes near. 20 = *ch* and 26 = *p* rest on the sense. The "weak" result of `_validate.py` above stands as it is: that test treats every number as a sign of its own.

## Not in the text

The first part of the letter, in clear, is only summed up in the issue: orders about a detachment of the 5th Regiment, which is to go from Colima to Manzanillo and by ship to Mazatlán; Galván asks approval for taking it by rail from Armería to Manzanillo.

## Words with a slip

The word, and in brackets what the key gives:

- 11796 pp. 23-24, not settled: *clases* (claces), *desbandamiento* (descandamiento)

## What was checked

- The key was run over all 92 signs by script: 16 of 18 cipher words come out whole, 0 have a slip that the clear copy settles, 2 are not settled.
- The copies were not compared with the scans in the review: Memórica México refused our request (403). By the contributor, every number was compared with the image a second time by the same reader. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marked no sign as doubtful in this group.

## Remaining gaps

- *clases* (77 13 61 47 44 60) and *desbandamiento* (12 44 60 47 ...) - blocker: no-key-material; 47 gives *c* both times. The sense is not in doubt; a clear copy or the answer would settle it

## Escalation

- [x] siblings: the contributor went through the file; no other item in this key was found.
- [x] clear-pages: none found by the contributor.
- [x] known-keys: compared by script with 1757 key files of the repository; none fits.
- [x] print: not searched.
- [x] key-rebuild: the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4569, CC BY 4.0): the telegram, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
