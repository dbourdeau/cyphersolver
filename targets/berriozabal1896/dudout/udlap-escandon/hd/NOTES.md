# The Díaz-Escandón table tested on three more sheets, from the archive's larger scans

A follow-up to #5684, which rebuilt 63 numbers of the table used in 1910 between Porfirio Díaz and Pablo Escandón, governor of Morelos. The table was
frozen as published there and tested on three sheets that had no part in it. **The test was met.** The clear text of all three is printed in
the UDLAP records: these are cipher and clear pairs, not new readings.

## The sheets

UDLAP, Archivo Porfirio Díaz, Telegramas 1910. No image is copied here.

| Folio | Date | Direction | Groups | Letters under the numbers |
|---|---|---|---|---|
| [4257](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4257&period=1910-11) | 7 Nov 1910 | Díaz to Escandón | 130 | no |
| [4644](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4644&period=1910-11) | 20 Nov 1910 | Díaz to Escandón | 33 | no |
| 4755, second sheet of [4754](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4754&period=1910-11) | 21 Nov 1910 | Escandón to Díaz | 17 | yes |

In 4257 Díaz passes on a report about a woman in Cuautla said to spread revolutionary ideas, and advises watching her closely. In 4644 he says there is nothing
against Sánchez but that he should not be lost from sight. 4755 ends the telegram of 4754: *(familia) en Tetecala*.

## The measurement

S = groups that agree with the clear / groups that have a value in the table. Required: at least 0.85, and at least 0.30 above the best of 200 tables
with shuffled letters. "Strict" counts every group.

| Tested on | S | Best shuffled | Strict | |
|---|---|---|---|---|
| the three together (decisive) | 0.9941 (168/169) | 0.2899 | 0.9333 (168/180) | met |
| 4257 alone | 0.9917 (119/120) | 0.3083 | 0.9154 (119/130) | secondary |
| 4644 alone | 1.0000 (32/32) | 0.3750 | 0.9697 (32/33) | secondary |
| 4755 alone | 1.0000 (17/17) | 0.4118 | 1.0000 (17/17) | secondary |

- [AVENANT-2.md](AVENANT-2.md) (in French) was hashed before these scans were opened. One measurement was made.
- Two of the three sheets, with 163 of the 180 groups, carry no letters: their copies are blind to the text. In #5684 only 2284 had that quality.
- Known beforehand: the clear texts, and a very small view of 4257 and 4644 opened earlier the same day, in which part of the numbers of 4644 can be read. None of this entered the table.
- The one disagreement is 4257, last line, group 8: copied 70? where *cerca* needs c. A fold damages the second digit, and the third reader hesitated between 78 and 70.

## New values

Described after the measurement, in [new_values.tsv](new_values.tsv). `table63.tsv` is unchanged. None was filled in by analogy.

| Number | Letter | Seen | In |
|---|---|---|---|
| 99 | v | five places, two telegrams | *vive, Vera, activa, vigilarla, vista* |
| 36, 96 | ll | one place each | *calle*, twice |
| 84 | g | one place | *asegura* |
| 91 | ñ | one place | *señora* |
| 94 | m | one place | *muy* |
| 37 | q | one more place | *que* |

- With these the table would have 70 numbers. ñ and ll were missing before; x and k still are.
- **37** was left open in #5684: q in 4754, ñ in 4914. It now has two certain places for q. The place in 4914 stays in doubt, see below.

## Two places read again on the larger scans

- **2284, last line:** 32 72 59 93, both readers sure. #5684 had 52? for the first group. 32 = r is what *Urias* needs, so the lone contradiction of 52 = i disappears.
  No value changes.
- **4914, first line, group 6:** both readers and the third give 37, with medium confidence, and 31 as the other possibility. Not settled. If it is 31, then 31 = ñ and
  nothing speaks against 37 = q; if it is 37, the clerk of *compañía* used a number that stands for q elsewhere.

The measurements of #5684 were not run again with these readings.

## How the sheets were copied

Two agents copied each sheet separately, without key or clear text; they agree on 130 of 130, 33 of 33 and 16 of 17 numbers. A third settled the last one (70 or 76, read 70) and
looked at the doubtful places ([arbiter.tsv](arbiter.tsv)). Sheets 2 to 6 of 4914 were not found online. No person has checked the readings against the sheets.

## Rerun

    python3 -I -B mesure2.py table63.tsv sheets/4257.txt clear/4257.txt sheets/4644.txt clear/4644.txt sheets/4755.txt clear/4755.txt

Output in [results.txt](results.txt), hashes in [freeze.hash.txt](freeze.hash.txt).
