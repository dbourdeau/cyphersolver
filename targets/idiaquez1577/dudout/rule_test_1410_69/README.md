# The sign rules tested on a second glossed letter, AGS Estado 1410,69-70 (27 Dec 2026)

1410,69 (Idiáquez and Mendoza to Philip II, Genoa, 4 August 1577) has its period decipherment, 1410,70. The rules were proposed on 1410,115
and are taken unchanged from `../images_3_6/README.md`. Three of them had been tested on 1410,65-66 (`../images_3_6/rule_test_1410_65/`).

## Method

- `PROTOCOL.md` was hashed before the images of the pair were opened for this work (`SHA256.txt`; local hashes, no time stamp token).
- The 95 cipher lines (1,607 signs) were copied twice by Claude Opus agents who had only the images and the names of the shapes. A third agent
  copied 1410,70 without the cipher. The logs show that neither copyist opened the other's file, the key or the clear text.
- `test2.py` is the first test's program, run on two blocks because the letter passes into plain Spanish once. One run (`RESULT.txt`).

## Result

The copies agree on 0.987 of the signs. The frozen decode is at 0.069 and 0.068 errors per letter from the clear text (limit 0.35).

| rule | 1410,69 | verdict (needs 80 %, exact letters) | 1410,65 |
|---|---|---|---|
| R1 small 2 above = sign cancelled | 7 of 7 | **passes** | 5 of 6, passes |
| R3 dot before 7 = ch | 7 of 7 | **passes** | none |
| R2 2 with a vowel mark = f | 4 of 6 | fails | 1 of 1 |
| R4a tilde = r | 9 of 12 | fails | 3 of 3, passes |
| R4b underline = l instead of r | 7 of 9 | fails | 3 of 3, passes |
| R4c tilde on 30, 33, 35, 36 | none | not testable | none |
| R5 two dots above 15 = ll | 8 of 11 | fails | 1 of 1 |

For each rule the best of 200 random draws is 0.00, except 0.29 for R1. The rules that fail are far above chance, and several misses are
the edge of the alignment (*ellos*, *dellos*, *alla*: one l of the clear text goes to the sign before) or spelling (*deffectos*, one f in the signs). That was seen after the run, so the verdicts stand.

## Count

`count2.py` applies to the signs of images 3-6 only the rules R1 and R3, which passed here and failed nowhere: **475 of 516** (467 before). New:
*rayz, exhorta, lexos, hecho, sospechas, enpacho*, *mucho* twice.

On images 1-2 the same two rules touch four words of the published transcription: *aquí*, *llaman* (`10 7+² 21@ 15+ 16+ 17`) and *recato*
(`6e²` cancelled) are now given; *mudable* (`16| 6+ 8² 30.=`) is lost, because the rule cancels its last sign and the underlined 30 then needs R4b. So 175 of 187.

**Whole cipher: 650 of 703 words, 92.5 %** (640 before). Under 95 %.

## What to keep in mind

- **Departure, on the strict side.** The protocol counted a rule that had passed on either letter. R4a and R4b passed on 1410,65 but not here. With them the
  count is 487 of 516 and 178 of 187, together 665 (94.6 %). We do not use that figure.
- **Not done:** the extension to 1410,72-73, foreseen for a rule without occurrences. R4c alone could not bring the count to 95 %.
- The two copyists are the same model, so their errors may be shared. No person has checked the copies.
- 1410,69 lines 1-12 and their clear text had been copied in October 2026 to test the letter table, and part of them was seen when this pair was chosen.
- `clear_1410_70.txt` expands abbreviations.
- Nothing is added to the key. LcCompany/WAINUT's files for images 1-2 are not changed.

Run from this folder: `PYTHONPATH=../images_3_6/scripts python3 test2.py transcription_A.txt transcription_B.txt clear_1410_70.txt ../../key_frozen.tsv`
and `python3 count2.py`. Images: PARES 3576691, held locally and used privately; none is included. Origen de los datos: Ministerio de Cultura.
