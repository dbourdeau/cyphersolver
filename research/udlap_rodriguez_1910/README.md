# Pedro L. Rodríguez (Pachuca) and Porfirio Díaz, November 1910: a number table rebuilt from glossed telegrams

Six telegrams in two-digit numbers, UDLAP, Archivo Porfirio Díaz, Telegramas 1910: folios 4459, 4669, 4726, 4730 and 4769 (Rodríguez, governor of Hidalgo, to Díaz, 17 to 21 November) and folio 4515 (Díaz to Rodríguez, 18 November). On the five from Rodríguez, someone wrote the clear letter under each number. Folio 4515 has no such letters.

**The texts are not new.** UDLAP prints the clear text of all six in the `Contenido` field of its records, and #5221 classed twelve other folders of the same archive as already solved for that reason. What this folder adds is the table, and a test of it on two telegrams that were kept out of it.

All copies and readings are by Claude models. No person has checked them.

## Result

The table (`key.tsv`) comes only from the letters on 4459, 4669, 4726 and 4769. It was hashed before the record of 4515, the record of 4730 or the copied letters of 4730 were opened.

| Held-out telegram | Compared with | Agreement | Best of 200 shuffled tables | Distinct numbers | Test |
|---|---|---|---|---|---|
| 4515 (46 numbers) | UDLAP record | 41 of 43 (0.953) | 0.279 | 28 of 30 | met |
| 4730 (69 numbers) | letters on the sheet | 59 of 61 (0.967) | 0.246 | 33 of 34 | met |

The test, fixed before any image was opened: at least 0.85, at least 0.30 above the best shuffled table, and at least 12 comparable places. A place is comparable if its number is in the table and its clear letter is legible. Each telegram was measured once.

- **4515, first 12 numbers.** The brief already gave these as *vuelve Acosta*. Without them: 30 of 32 (0.938), best shuffled table 0.313.
- **4515, words.** The table alone completes 4 of the 9 cipher words, so by itself it deciphers the telegram without reading it. All nine words are in the UDLAP record of the same message (rule of #4889). How UDLAP obtained that text is not known.
- **Values seen at least twice** in the learning sheets: 40 of 40 on 4515, 55 of 57 on 4730.

## Text of 4515

> Vuelve Acosta en comisión ayúdalo y apóyalo enérgica y eficazmente. (UDLAP record; *eficazmente* is in clear on the sheet)

*Acosta returns on commission; help him and support him with energy and effect.*

The table alone gives, with `·` for a number it lacks:

    v·elveacostaencomisiona·udalogapogaloenergica·

## Where the table fails

- **76 and 86 on 4515** give g where the record has y. In the learning sheets the copyists took the small letter for a g. The records of those sheets have *tranquilo y* (76) and *influya* (86) there, so it is probably a y. The frozen table was not corrected.
- **67 and 97 on 4730** (one place each) were copied as i, against e in the table. The copyists marked both as doubtful, and the UDLAP record has *levantamiento* and *secundarán*, with e.
- **55 and 91** were left out by the rule fixed beforehand (no letter reached two thirds). 55 is u in 5 of 8 places.
- **19, 14 and 80** rest on one place each and are doubtful. 80 was copied q, where the record has the z of *Tamazunchale*.

## Exploratory: the table looks like a 3 × 10 grid

Seen after the two measures, so this is a hypothesis and not a tested result. The tens digits seem to fall into three groups, and a letter keeps its units digit whichever tens digit of the group is used:

| Tens | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 2, 4 | q | ? | l | ? | n? | m | p | n | o | ? |
| 3, 6, 9 | i | f | c | ch | b | d | h | e | g | a |
| 5, 7, 8 | z | ? | s | t | ? | u | y | v | ? | r |

- The middle row holds the letters a to i, the first row l to q, the last r to z. That order was not used to build the grid.
- 54 of the 57 values fit their cell. Of the 17 cells with two or more numbers, 16 agree fully; the best of 200 shuffled tables has 1. The three groups were chosen after seeing the table, so this comparison is generous.
- With y and z set from the records of the learning sheets, the grid gives 46 of 46 letters on 4515 and 65 of 68 on 4730. With the letters as copied: 42 and 64.
- `targets/trevino1910` describes a 3 × 10 grid too, with other groups of tens (1-5-8, 2-3-6, 4-7-9) and other letters.

Our values were also set beside the other two-digit tables under `targets/` from about 1896 to 1911. None matches: at most 6 equal values, of 35 shared numbers (`targets/hernandez1910`). `replay.py` does not redo this comparison.

## How the copies were made

- Each sheet was cropped to the body of the message. The copyists were not told who wrote it, when or where, and had no table and no record.
- Two agents copied each sheet. A third reread the doubtful places without seeing their readings, and the majority was kept.
- On 4515 and 4730 the two copies of the numbers were identical (46 of 46, 69 of 69), so no third agent was needed. For 4730 the numbers were copied first, with orders to ignore the small letters. Three other agents then copied the letters.

## Limits

- Only the first sheet of 4459, 4726, 4730 and 4769 was seen.
- The images are small (about 1,250 × 1,700 pixels). The small letters often touch the numbers, and e, i and c are easily confused.
- On 4730 the letters are on the same page as the numbers, so the number copyists could see them. They had no table to compare them with.
- The coordinating agent saw the numbers of 4515 and the learning sheets when checking the crops, before the table was built. A script built the table.
- Other folios of the same pair of correspondents (4537, 4591, 4710, 4753, 4949) were not opened.
- Earlier work was looked for in this repository only. No folder, lead or catalogue entry for Rodríguez or these folios was found. Printed editions and studies were not searched.

## Files

- `pairs.tsv`: one line per number (sheet, line, rank, number, letter on the sheet, table letter, agreement). `?` is an unread letter, `-` is none.
- `key.tsv`: the table as frozen, with counts.
- `replay.py`: recomputes the counts above, except the comparison with other folders. Run `python3 replay.py`.

No image is included.
