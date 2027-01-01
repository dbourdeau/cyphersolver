# Three short telegrams of 1910 with a known text: the 1896 key is not theirs (UDLAP folios 1838, 2445, 2822)

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*. No image is copied here.

**The messages were already known.** The UDLAP record prints the whole text of each. Folios 1838 and 2822 also have pencil letters of the time under the
numbers. This folder adds no reading of a message. It asks one question: is the 1896 key, found in use between Díaz and Villar in 1910 (PR #5656, #5666,
#5667), also used with these three recipients?

| Folio | Date | From, to | Text of the record (bold = in cipher) | Groups |
|---|---|---|---|---|
| [1838](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=1838&period=1910-06) | 15 June | Rafael Chousal to Gen. Abraham Bandala, San Juan Bautista | Enterado de su mensaje de hoy. **Mañana enviaré lista.** | 18 |
| [2445](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2445&period=1910-07) | 14 July | Díaz to Col. Emilio Kosterlitzky, Magdalena, Sonora | Enterado de su mensaje de antier. Será nombrado **Taurino M. Jiménez.** | 15 |
| [2822](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2822&period=1910-08) | 6 August | Díaz to Governor E. Muñoz Arístegui, Mérida | Recibí su carta de 29 de julio pasado y le agradezco los interesantes y detallados informes que me envía los cuales **aprovecharé bien y** en cuanto a **los amparos espero su** aviso telegráfico. | 33 |

It stands beside the two checks of the same key on folios 4516 and 3796 because it is their counterpart: the same key, tested, and not found.

## Result

Each sheet has one group per letter (*ch* counts as one), so group and letter are compared place by place, with nothing to adjust.
S = groups that agree / groups that have a value in the table. Criterion, hashed before the measurement: S at least 0.85, and 0.30 above the best of 200
tables with shuffled values. It is applied only from 12 such groups up. The counts were made before the measurement (`POWER.txt`).

| Folio | 1896 key | 1896 key with the 1910 values of the three PRs | Best shuffled | Verdict |
|---|---|---|---|---|
| 2822 | 0 of 13 | 0 of 17 | 0.31; 0.24 | **not met** |
| 2445 | 0 of 5 | 0 of 6 | 0.60; 0.50 | none: too few groups |
| 1838 | 1 of 3 | 1 of 6 | 1.00; 0.50 | none: too few groups |

**The other tables of 1910.** The fifteen number-to-letter tables of 1910 on main were tried in the same way. None fits: the highest S is 0.17 (`trevino1910` on
2822, 5 of 30), and no real table is above its best shuffled one. On 2445 four of them have only 10 or 11 groups to compare, so they get no verdict there. Counting a group as right when any alternative reading of the number fits does not
change this (`RESULT.txt`, columns *wide*).

**The three sheets against each other.** They share 8, 5 and 6 numbers. In each pair only one has the same letter, 59 = e, and that number is doubtful on
all three sheets. 98, clear on all three, is t, a and i.

**Shape of the tables.** In the 1910 tables on main, a letter has one units digit and three tens digits. The same shape was tested on each sheet, by
counting the pairs of groups that contradict it under the best grouping of the tens:

| Folio | Contradictory pairs | Lowest of 200 shuffles |
|---|---|---|
| 2445 | 0 | 2 |
| 1838 | 4 | 8 |
| 2822 | 12 | 46 |

## Reading of the result

- **Fact:** on these copies the 1896 key fails on folio 2822, and none of the fifteen 1910 tables agrees with any of the three sheets on more than 17 % of the groups compared.
- **Analysis:** the 1896 key finds almost no support on 2445 or 1838 either (one doubtful group, 39 = e), but the sheets are too short for the criterion we had fixed. Shared numbers with different
  letters show that the three sheets do not use one common table.
- **Hypothesis:** each recipient had his own table, of the shape already described in `trevino1910` and the other folders of Andrew Beling. Three short
  sheets support this; they do not prove it.

## Values

`values.tsv` gives number, letter, count, places and copying doubts for each sheet: 14 numbers for 2445, 26 for 2822, 14 for 1838. They belong to their own
sheet only and must not be added to `../../key.tsv`. No gap is filled from the shape of the table.

- Against the 1896 key and its 1910 values, over 55 number and letter pairs: 1 agrees (1838: 39 = e, doubtful, perhaps 29), 25 disagree (6, 15 and 4 for 2445, 2822 and 1838), 29 have no value there.
- Inside a sheet, 11 numbers are repeated and 10 keep one letter. The exception is 43 on 2822: r at 3:3 and i at 4:7. The first was copied with a
  doubt, and both copyists noted 42 as possible. It is left as copied.
- The contradictory pairs of 2822 all involve 43, 49, 52, 53, 56, 59 and 66. 52, 53, 59 and 66 are doubtful in the final copy, 43 and 49 were
  doubted by a copyist, 56 is plain. Those of 1838 set 19 = v against 39 and 59 = e (both doubtful), and 79 = m against 99 = n. So the contradictions may come from the copy; nothing was changed for that.

## How it was made, and limits

- **The image is very small.** On our screen capture the sheet is about 239 pixels wide, some 8 pixels per digit. The larger scan was not opened. 20 of the 66 groups keep a doubt.
- Two AI agents copied the numbers separately, without key, record or earlier reading. They agree on 13 of 15 (2445), 27 of 33 (2822) and 18 of 18 (1838).
  A third settled the doubts by shape. The pencil letters of 2822 and 1838 were in view, so those copies are not blind to the text.
- **The test was not blind.** The records and an earlier reading of 2445 and 1838 were known before the protocol was written, and the result was expected. The protocol says so.
- On 1838 a stroke runs into the dark margin after the last group of the line. A lost sign there is not seen and not excluded.
- All readings are by Claude models. No person has checked them against the image.

## Files

`PROTOCOL.md` (French) and `hashes.txt`, as written at the time · `gel/` numbers as frozen · `clair/` cipher part of the records, letter by letter · `copies/` both copies ·
`decisions.tsv` third reader · `pr_values/` the values of our three PRs, still open when this was written · `power.py`, `measure.py`, `values.py`, `lib.py` and their outputs.
`python3 -I -B replay.py` rebuilds the outputs from the keys of this repository.

## Prior work

Searched on 31 December 2026 in `targets/` and `research/` of main (a89f48747d3, then 996e4dc3d86), and in our local copies of PRs #5173, #5221 and #5318: no entry for folios 1838, 2445 or 2822, nor for
Kosterlitzky or Muñoz Arístegui. `bandala1876` is another cipher, of 1876. The live issues and pull requests, DECODE, HCPortal, Cryptiana and printed work were not searched.

Credit: the clerks of 1910 for the pencil letters; UDLAP for the scans and texts; Tarruck Wheeler for the 1896 key; Andrew Beling and the other authors of the 1910 folders for the tables.
