# The number table of the Díaz-Escandón telegrams, 1910 (UDLAP)

Porfirio Díaz and Pablo Escandón, governor of Morelos (Cuernavaca), wrote to each other in a table of two-digit numbers that is not among the
published tables of this repository. We rebuilt 63 of its numbers from five telegrams. **The clear text of all five is already printed in the UDLAP
records: these are cipher and clear pairs, not new readings.**

(Maintainers, 31 December 2026: this package came in beside the checks of the 1896 key, under `berriozabal1896/dudout/udlap-escandon`. It is **not** the 1896 key, so it was moved here.)

## The telegrams

UDLAP, Archivo Porfirio Díaz, Telegramas 1910. No image is copied here.

| Folio | Date | Direction | Groups | Letters under the numbers | Role |
|---|---|---|---|---|---|
| [3729](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=3729&period=1910-10) | 1 Oct 1910 | Díaz to Escandón | 97 | yes | builds the table |
| [2284](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2284&period=1910-07) | 2 Jul 1910 | Díaz to Escandón | 137 | no | first half builds, second half tests |
| [4754](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4754&period=1910-11) | 21 Nov 1910 | Escandón to Díaz | 74 | yes | test |
| [4670](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4670&period=1910-11) | 20 Nov 1910 | Escandón to Díaz | 64 | yes | test |
| [4914](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4914&period=1910-11) | 23 Nov 1910 | Escandón to Díaz | 67, sheet 1 of 6 | yes | test |

Folio [4777](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4777&period=1910-11) is the typed clear copy of 4754. Of 4754 and 4914
only the opening sheet was seen. `clear/` holds the text of the records as printed, `sheets/` the copied numbers ([ ] = clear words, ? = doubtful).

## The measurements

S = groups that agree with the clear / groups that have a value in the table. Required: S at least 0.85, and at least 0.30 above the best of 200
tables with shuffled letters. "Strict" counts every group, with or without a value.

| Track | Table | Tested on | S | Best shuffled | Strict | |
|---|---|---|---|---|---|---|
| A | 3729 + first half of 2284 | second half of 2284 | 0.9516 (59/62) | 0.3871 | 0.8676 (59/68) | met |
| B | best published table outside the reserve (`brook1841`) | second half of 2284 | 0.3235 (22/68) | 0.3824 | 0.3235 | **not met** |
| C | 3729 + 2284 | 4754, 4670, 4914 together | 0.9840 (184/187) | 0.3369 | 0.8976 (184/205) | met |

- [PROTOCOL.md](PROTOCOL.md) was hashed before any image was opened. [AVENANT-1.md](AVENANT-1.md) adds the three November telegrams; it was hashed before
  their images were opened, and before track A was measured. Each track was measured once (both files are in French).
- B is the expected result: `choisir.py` ran 455 published tables of 20 letters or more over the unreserved part, and the best agrees no better than chance.
- Track C crosses direction: a table built on what Díaz sent fits what Escandón sent back.

`tableA.tsv` and `tableC.tsv` are the tables as measured. Table C has one wrong value, left as it was: 30 = e should be b. Sheet 2284 writes *á* before
*Alberto*, which the record does not print, and the count slipped by one letter there.

## The table

[valeurs.tsv](valeurs.tsv) was drawn up after the measurements, from the five sheets together. It gives every place, so any value can be checked.

| Letter | Numbers | Letter | Numbers | Letter | Numbers |
|---|---|---|---|---|---|
| a | 59 79 89 | i | 52 72 82 | r | 32 42 92 |
| b | 30 40 90 | j | 10 20 | rr | 56 76 |
| c | 53 73 83 | l | 11 21 61 | s | 33 43 93 |
| ch | 75 | m | 34 44 | t | 14 24 64 |
| d | 51 71 81 | n | 38 48 98 | u | 57 77 87 |
| e | 50 70 80 | o | 35 45 95 | v | 39 49 |
| f | 58 78 | p | 17 27 67 | y | 13 23 |
| g | 54 74 | q | 47 | z | 18 28 68 |
| h | 19 29 | | | | |

- **Seen at one place only:** 13, 18, 20, 28, 29, 39, 40, 47, 49, 54, 56, 68. The place of 40 is also doubtful on the sheet.
- **Contradictory:** 37 is q in 4754 (*quien*) and ñ in 4914 (*compañía*). No value is given. In 4914 the 7 has an extra bar at its foot, so the group may be 31; not settled.
- **Not covered:** ñ, x, k, and every number not listed. None was filled in by analogy.
- 74 rests partly on the letter written under 3729:24, g: the clerk has *gefe* where the record prints *jefe*. 75 = ch is the letter under 4754:13.

**Against published tables.** No value is confirmed by either table compared number by number: with the 1896 key (`berriozabal1896`) 22 numbers are shared and one agrees
(45 = o); with `trevino1910` 58 are shared and none agrees. All 63 values are therefore additions, not corrections.

**Analysis.** Numbers with the same letter share the last digit, and their tens fall in three sets: 1-2-6, 3-4-9, 5-7-8. `trevino1910` (Andrew Beling) has the same build with
other sets (1-5-8, 2-3-6, 4-7-9). It is a table of the same kind, filled differently. The missing numbers could be guessed from this; we have not done so.

## Places where sheet and table disagree

- 2284:66 has 23 = y where the record prints *Ignacio*; the clerk probably wrote *Ygnacio*. 2284:134 is read 52 and r is expected (42 is possible); this line was seen only in a blurred view.
- 4754:29 is 49 = v where the record prints *Ud.*; the clerk probably wrote *Vd.*
- 4754:62 and 4914:39 are read 18? where h and n are expected. The third reader saw 19 and 48 there, which would fit. The agreed copy was kept.
- 3729:13 to 17 spells *usted*; the record abbreviates *Ud.*

## How the sheets were copied

- Two agents copied each sheet separately, without key or clear text. They agree on 97 of 97, 137 of 137, 72 of 74, 64 of 64 and 67 of 67 numbers.
  A third agent settled the two differences and looked at the doubtful places (`arbiter_1.tsv`, `arbiter_2.tsv`).
- **The letters under the numbers are visible on every sheet but 2284, so those copies are not blind to the letters.** 2284 is the only test free of this.
- The third reader thinks three groups of 3729 may be struck out (4th line, group 8; 5th line, groups 8 and 9). Both copyists kept them, and a letter stands under each. They are kept.
- The images were small screen captures. No person has checked the readings against the sheets.

## Earlier work

Nothing on Escandón's telegrams or these folios was found in `targets/`, `research/` or the catalogue of this repository. The issues and pull requests on GitHub, DECODE, HCPortal, Cryptiana
and printed work were not searched for this folder.
The clear texts and scans are UDLAP's; the letters under the numbers are by the clerks of 1910.

## Rerun

    python3 -I -B mesure.py tableA.tsv sheets/2284.txt clear/2284.txt
    python3 -I -B mesure2.py tableC.tsv sheets/4754.txt clear/4754.txt sheets/4670.txt clear/4670.txt sheets/4914.txt clear/4914.txt
    python3 -I -B valeurs.py tableC.tsv sheets clear out.tsv

Output in [results.txt](results.txt), hashes in [freeze.hash.txt](freeze.hash.txt). `choisir.py` wants the published `key.tsv` files gathered in one folder as `<target>.tsv`.
