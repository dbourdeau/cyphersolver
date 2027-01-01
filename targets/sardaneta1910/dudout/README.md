# Díaz to Lieutenant Colonel Sardaneta, Torreón, 1910: a number table from two telegrams (UDLAP folios 1575 and 5085)

Porfirio Díaz to Lt. Col. Enrique Sardaneta, Torreón. UDLAP, Archivo Porfirio Díaz, Telegramas 1910, [folio 1575](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=1575&period=1910-06) (9 June) and [folio 5085](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=5085&period=1910-11) (25 November).

UDLAP prints the whole text of both in its records. These are cipher and clear pairs, not new readings. What the folder adds is the letter table that links them: 49 numbers, 22 letters.

## Texts (UDLAP records)

Bold is cipher on the sheet, the rest is in clear there.

> **1575** (23 groups). Enterado de su mensaje de ayer **trasmita usted al Jefe zona** noticias que me da.

*Noted, your message of yesterday. Pass on to the zone commander the news you give me.*

> **5085** (109 groups). Me refiero a su carta del 22. **No ha perdido usted** su posición en esa. La comisión **que se dio a Castro es pasajera y de** circunstancias, **ni habrá** porqué **abandonar a usted** cuando el gobierno **y yo** personal**mente, lo consideramos empeñoso, patriota y buen** amigo.

*I refer to your letter of the 22nd. You have not lost your position there. The commission given to Castro is temporary and due to circumstances, nor will there be any reason to abandon you when the government and I personally consider you diligent, a patriot and a good friend.*

## Test

No published table was a candidate: the 39 groups known before the start (all of 1575 and the opening 16 of 5085) were tried with the 1909-1911 tables of this repository and the 1896 one, and none gave running text to the eye. So the table was learned on the opening part of 5085 (groups 1 to 51) against the record, and tested once on the rest (groups 52 to 109).

The protocol (`PROTOCOL.fr.md`, in French) and both scripts were hashed before any image was opened. S is the share of the held-out groups with a value in that table whose letter agrees with the record. The bar was 0.85, and 0.30 above the best of 200 tables with shuffled values, on at least 20 groups.

| Held-out part of 5085 | Result | Best shuffled table |
|---|---|---|
| **S, groups with a value (decisive)** | **1.0000 (40 of 40)** | 0.3750 |
| all groups | 0.6897 (40 of 58) | 0.2586 |

The test was met. The other 18 groups are numbers that do not occur in the opening part.

Folio 1575 is too short for a verdict. As a description only, the table of the whole of 5085 agrees with its record on 20 of 20 groups with a value (best shuffled table 0.4500), 20 of 23 in all.

    python3 mesure.py 5085_sheet.txt 5085_notice.txt
    python3 mesure_1575.py 5085_sheet.txt 5085_notice.txt 1575_sheet.txt 1575_notice.txt

## Values (`values.tsv`)

49 numbers over the 132 groups; none takes two letters. 18 of them occur in both telegrams, with the same letter each time. 28 occur in 5085 only and 3 in 1575 only (63 = f, 66 = j, 86 = z). 18 numbers rest on a single group.

| | |
|---|---|
| a | 24 44 64 |
| b | 31 51 |
| c | 65 |
| d | 28 48 68 |
| e | 27 47 67 |
| f | 63 |
| h | 71 91 |
| i | 10 30 50 |
| j | 26 66 |
| l | 78 |
| m | 13 53 |
| n | 19 39 59 |
| ñ | 56 |
| o | 17 37 57 |
| p | 70 90 |
| q | 72 |
| r | 77 87 97 |
| s | 22 42 62 |
| t | 20 40 60 |
| u | 29 49 69 |
| y | 15 35 55 |
| z | 86 |

**Observation, made after the test.** The letter depends on the units digit and on the group of the tens digit: {1, 3, 5}, {2, 4, 6} or {7, 8, 9}. All 49 numbers fit; they fill 22 places, 16 of them seen through two or three numbers. This is the build of `trevino1910` and `gomez1910`, with other groups and other letters. The numbers it would predict (11 = b, 46 = j and so on) are not in `values.tsv`, because they do not occur in these two telegrams.

## Against the neighbouring tables (`compare_tables.txt`)

| Table | Numbers in common | Same letter | Other letter |
|---|---|---|---|
| `berriozabal1896` | 18 | 1 (10 = i) | 17 |
| PR #5656 (Villar, 1910) | 21 | 1 (10 = i) | 20 |
| `trevino1910` | 46 | 1 (30 = i) | 45 |
| `gomez1910` | 38 | 0 | 38 |

Fourteen more tables were compared; the most any shares is four letters (`pimentel1910`, 4 of 46). We take this as a separate table for Sardaneta, in use in June and in November 1910. We cannot say whether other correspondents had it.

(Maintainers, 31 December 2026: the package came in under `trevino1910/dudout`, as the same collection, year and build; folio 1574, a witness there, is a telegram of the same day that names Sardaneta. The two tables are different, so it was moved here.)

## Limits

- The copies were made from two screen captures of 487 × 649 pixels. The archive's larger scans were not opened.
- Two agents copied the sheets separately and agree on all 132 numbers; a third looked again at 22 of them and changed none. Four in 5085 stay marked: line 4, 44 (or 24) and 22 (or 23); line 5, 62 (or 52); line 10, 53 (or 52). None is relied on alone for its value.
- The copyists did not see the UDLAP text, but the clear words on the sheets were visible to them.
- The table is learned by aligning the numbers with the record, so its agreement with that same text over all groups is circular. Only the held-out part counts as a test.
- All readings are by Claude models. No person has checked them. No image is included.

## Earlier work

The texts are UDLAP's. Nothing on Sardaneta's table or on folios 1575 and 5085 was found in this repository on 31 December 2026; Sardaneta appears once, as a word in the folio 1574 witness of `trevino1910` (Andrew Beling, #5221). The issues and pull requests on GitHub, DECODE, HCPortal, Cryptiana and printed work were not searched.

Prepared with Claude agents, for Brice Dudout.
