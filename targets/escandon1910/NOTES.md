# Porfirio Díaz and Pablo Escandón, governor of Morelos, July to November 1910

**Status:** already solved. UDLAP prints the clear text of all the telegrams. New here: the number table (70 values), the copies of the sheets and three held-out tests.
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, Archivo Porfirio Díaz, Telegramas 1910, folios 2284, 3729, 4257, 4644, 4670, 4754, 4755 and 4914.
**Credit:** Brice Dudout, with AI agents (pull requests #5684 and #5690). The clear texts are UDLAP's; the letters under the numbers are by the clerks of 1910.

The two packages came in under `berriozabal1896/dudout/`. The table is not the key of 1896 (22 shared numbers, one agrees), so it has its own folder since 31 December 2026.
The packages stand unchanged in `dudout/` and `dudout/hd/`, with protocols (in French), hashes, copies and measures.

## The telegrams

| Folio | Date | Direction | Numbers | Cipher words from the key |
|---|---|---|---|---|
| 2284 | 2 July 1910 | Díaz to Escandón | 137 | 22 of 23 |
| 3729 | 1 October 1910 | Díaz to Escandón | 97 | 16 of 16 |
| 4257 | 7 November 1910 | Díaz to Escandón | 130 | 24 of 25 |
| 4644 | 20 November 1910 | Díaz to Escandón | 33 | 7 of 7 |
| 4670 | 20 November 1910 | Escandón to Díaz | 64 | 13 of 13 |
| 4754 | 21 November 1910 | Escandón to Díaz, sheet 1 | 74 | 19 of 20 |
| 4755 | 21 November 1910 | the same, sheet 2 | 17 | 3 of 3 |
| 4914 | 23 November 1910 | Escandón to Díaz, sheet 1 of 6 | 67 | 6 of 9 |

Together 110 of 116 words and 614 of 619 numbers (`python decode.py --check`, `python docs/_replay.py escandon1910`). The key was rebuilt partly from these texts, so
this figure says how well sheets and records agree. The tests below are the evidence for the key.

## The key

`key.tsv` is the one table: 63 values of #5684 (`dudout/valeurs.tsv`) and seven of #5690 (`dudout/hd/new_values.tsv`): 36 and 96 = ll, 84 = g, 91 = ñ, 94 = m, 99 = v, 37 = q.
The column `places` gives how often each value was seen. 36, 84, 91, 94 and 96 rest on one place each. 99 has five places.
37 = q has two places (*que*, *quien*) and one against it (4914, *compañía*), where the number may be 31.

Numbers of one letter share the last figure, and their first figures fall in the sets 1-2-6, 3-4-9 and 5-7-8.

## The tests

Each table was frozen before the test sheet was measured. Bar: 0.85, and 0.30 above the best of 200 shuffled tables.

| Table from | Tested on | Agree | Best shuffled |
|---|---|---|---|
| 3729 and half of 2284 | the other half of 2284 | 59 of 62 | 0.387 |
| 3729 and 2284 | 4754, 4670, 4914 | 184 of 187 | 0.337 |
| the 63 values | 4257, 4644, 4755 | 168 of 169 | 0.290 |

All three were met. The best of 455 published tables gave 22 of 68 on the first sheet, no better than chance. The maintainers ran the measuring scripts again and got the same figures;
they did not run the search over the 455 tables. The hashes have no outside time stamp.

## Where the sheet and the clear text differ

- The clerk wrote *gefe*, *usted*, *Ygnacio* and *Vd*, where UDLAP prints *jefe*, *Ud.*, *Ignacio* and *Ud.* The readings keep his spelling.
- Six words have a letter that the key does not give: *Urias* (2284), *cerca* (4257), *hoy* (4754), *compañía*, *cuanto* and the cut *estación* (4914).

## Transcription doubts

- 52 (2284, last line) - read: i, sense needs r; checked: image (larger scan, by the contributor's readers: 32 = r), decode; the frozen copy was kept, so the word stays a hole.
- 70 (4257, last line) - read: e, sense needs c; checked: image, decode; a fold damages the second figure, 78 is possible.
- 18 (4754 number 62, 4914 number 39) - read: z, sense needs h and n; checked: image, decode; the third reader saw 19 and 48, which fit.
- 37 (4914 number 6) - read: q, sense needs ñ; checked: image, decode; 31 is possible.
- No person has checked the copies. The maintainers did not open the scans.

## Remaining gaps

- x and k, and every number that does not occur - blocker: no-key-material; another telegram in this table is needed.
- 4914, sheets 2 to 6 - blocker: needs-physical-access; not found online. UDLAP prints their text.

## Escalation

- [x] siblings: eight sheets of this correspondence copied; the tables of other correspondents of Díaz compared.
- [x] clear-pages: folio 4777 is the typed clear copy of 4754.
- [x] known-keys: 455 published tables tried, none fits.
- [x] print: UDLAP's records carry the text. GitHub issues, DECODE, HCPortal, Cryptiana and printed work were not searched by the contributor.
- [x] key-rebuild: 63 values, then seven more.
- [x] retry: two doubtful places read again on the larger scans.
