# reyes1886: five more cipher/translation pairs, 5 to 12 December 1885 (CEHM-Carso, Fondo DLI)

DLI.3.496.1, 499.1, 533.1, 551.1, 555.1, Revueltas in Mexico City to Reyes, each with a contemporary translation
on the same record. The content was already written out in 1885, so this is **not a new reading**. It is key
evidence. Scans: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/3/<n>/1/` (rights reserved by CEHM; no image
is in git; `images.sha256` pins the files read).

## Method
`CRITERION.md`, hashed in `CRITERION.sha256` before these five were typed or aligned and before any page 2 was
opened; `../siblings_1885/align.py` and `../key_frozen.tsv` unchanged.

    python3 -I -B ../siblings_1885/align.py ../key_frozen.tsv cipher_496.txt plain_496.txt cipher_499.txt plain_499.txt \
      cipher_533.txt plain_533.txt cipher_551.txt plain_551.txt cipher_555.txt plain_555.txt     # result.txt

`result_pooled.txt` is the same command with the seven pairs of `../siblings_1885/` added.

Not blind: page 1 of each record had been seen and the key and earlier results were known. One transcription pass,
one reader. A "?" marks a group not read without doubt.

## Result
- Gate: 566 of 576 sure occurrences of groups in the frozen key agree with the translations (0.983). 200 keys with the
  letters permuted reach 0.412 at best. An occurrence is "sure" only when at least 4 of its 6 neighbours already
  agree, so this is a conditional agreement, not the accuracy of the key over the telegrams.
- The 14 values confirmed on the earlier pairs, taken as predictions: 10 recur, 51 sure occurrences, all with the
  predicted letter (38 l 15, 44 d 10, 94 u 6, 98 s 5, 23 n 4, 40 g 3, 75 y 3, 24 m 2, 86 c 2, 28 l 1).
  20, 29, 85 and 88 give no sure occurrence here.

## Groups that were open

| group | these five | pooled (12 pairs) | verdict |
|---|---|---|---|
| 12 | no sure occurrence | ch 2, e 1 | conflict, unchanged |
| 82 | not met | not met | open |
| 53 | no sure occurrence | v 1 | seen once |
| 41 | no sure occurrence | h 1, o 1 | conflict |
| 58 | s 17, c 1 | s 29, z 1, a 1, c 1 | conflict by the criterion (mostly s) |
| 27 | j 1 | j 2 | j twice; `../NOTES.md` reports 27 = o on DLI.4.631.1: not proposed |
| 34, 39, 46, 93 | one each | two values each | conflict |
| 36, 51 | 36 l 1 | 36 l 1, 51 v 1 | seen once |
| 66 | l 2 | l 3 | "confirmed" as l by the script: see below |
| 65 | ñ 1 (Treviño) | ñ 1 | a further occurrence of the value noted in `../NOTES.md` |

## Remarks made after the test (by eye; not verdicts)
- **66 stands for "ll"**, not for "l". The criterion lets a group take "ch" but no other two-letter unit, so the script
  gives "l" and drops the second one. The three sure places are all a written "ll": "de ellas" (405), "no lleva" (496),
  "Valle" (533). 36 sits the same way in "lo lleven" (555), once.
- **12 on DLI.3.499**: "de 64-17-77-12-87" stands where the translation has "de marcha" (m, a, r, ch, a). The script
  does not count it, because the nine groups that follow have no counterpart in the translation and the alignment
  drifts there. 82 and 53 are not helped by these five records.

No count, grade or review field of reyes1886 is changed here.
