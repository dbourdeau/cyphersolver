# The adopted sign table on R9614, against the decipherment of the time (R9613): rule fixed before the copy
Written 2026-12-24 11:30:54 CET, before any new copy of R9614.

## What is tested
The one-value-per-form sign table (41 forms, `sign_table_forms.tsv`), adopted by the maintainer on 24 December 2026 (#3488), run **without any change** on R9614 (RAH Salazar 9/24 ff. 208r-210v, 18 June 1522). R9614 is a second cipher copy of the letter whose decipherment of the time is bound with R9613 (ff. 206r-207v). The clear text is this folder's `R9613_decifrado_f206.txt`, as committed. `key_codes.tsv` is used as committed; the six proposed code values are **not** used.

## What was known beforehand
- The author has seen R9613's text, R9614's existing transcription and reduced views of the four images. That transcription (`dudout/R9614_signs.txt`) merges look-alike forms, so it cannot be used: R9614 is copied again.
- 26 code values in `key_codes.tsv` were taken from this same pair of documents in December. The **codes** are therefore not tested here. Only the signs are.
- The table was drawn from Tomokiyo's alphabet, and no value comes from R9613 or R9614 to our knowledge.
- The scoring program was tried on one passage only, R9623's paragraph in clear, already compared earlier.
- This file is hashed on our machine. Nothing was published before the measure: the hash has no outside witness.

## Steps
1. Two copies by sign form, all lines, by two AI agents blind to the key, the table, the folder, R9613 and each other, with the sheet of the earlier test (`CONSIGNE-COPISTES.md`).
2. A third agent settles the differences and the doubtful signs from the image alone. The sign file is hashed before any decoding.
3. `compare_clerk.py` once. Then two readers of the sense, blind to R9613 and to each other, and the strict count of the other letters.

## Measure
Program: `compare_clerk.py` with `aligne.c`. The decode and the clear text are aligned letter by letter (u = v, i = j = y). Counted: letters written with **signs** that stand against the same letter. Everything else counts as a miss, wording that differs between the two copies included. The controls are aligned anew each time and keep the right code values, which helps them.

| no. | criterion | pass |
|---|---|---|
| 1 | share of sign letters that agree | at least 85 %, **and** at least 30 points above the best of 1,000 mixed keys, **and** at most 10 of 1,000 tables with values exchanged between look-alike signs do as well, **and** above the old table (first value) |
| 2 | each form hidden in turn, then the letter that the clear text most often has there | at most one form (met 5 times or more) for which it is not the table's value |
| 3 | sure words, both readers agreeing, names included | at least 80 % |

**The table holds on R9614** if all three pass. If one fails, that is the headline. Any contradicted form is named, and no value is changed here.

Reported, not deciding: words of the clear text spelled in full by the decode, with and without names; the same without the 26 code values; the sure words of the readers against the clear text; the places of the six proposed code values, each with the clear text opposite. Names are the persons and places listed in the program.

## Limits
Copyists, arbiter and readers are AI agents of one family. No person checks the signs. R9614 is already counted once with R9613 and does not enter `fraction_read` again. Nothing here makes a new cipher or a new text.
