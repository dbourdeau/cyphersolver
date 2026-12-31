# Two cipher telegrams of General Heriberto Jara to General Cándido Aguilar, 4 and 6 May 1916 (CEHM-Carso, CC.3.1), clave 43

Centro de Estudios de Historia de México Carso, fondo CC, CC.3.1, 31 images ([record](https://www.cehm.org.mx/Buscador/FichaBasica/427446?Tipo=A)). Found by Daniel Bourdeau (lead 1455). No image is kept here.

**State.** Both telegrams were deciphered at the time, so nothing here is a new reading of an unread text. What is new is the key: they are in clave 43, already known from [columbus1916](../columbus1916/NOTES.md) and [lopezmanzano1916](../lopezmanzano1916/NOTES.md), and they correct two of its values and add six. By the key alone, with nothing taken from the clerk, 262 of 283 cipher words of A and 200 of 215 of B come out exactly: read in part.

## The 31 images

| images | document | cipher |
|---|---|---|
| 1 | cover, 1917 | no |
| 2 | telegram no. 8, Orizaba, 3 May 1916, Jara to Aguilar, asks for a conference by wire | no |
| 3-12 | **telegram A**, stamped 4 May 1916, Jara to Aguilar, sheets 2-10 (sheet 1 missing; image 4 is image 3 again) | 1,450 numbers, glossed letter by letter |
| 13 | telegram no. 55 (?), Orizaba, 4 May, Jara to Aguilar: conference at six about "my cipher telegram of today" | no |
| 14 | Mexico, 4 May, Aguilar to Jara: cipher telegram received | no |
| 15 | telegram no. 85, Orizaba, 5 or 6 May, Jara to Aguilar: Nafarrete has named Gen. Juan N. Guerra | no |
| 16 | typed clear copy of telegram B | no |
| 17-20 | **telegram B**, no. 18 (or 16), Orizaba, 6 May 1916, 12.20 pm, Jara to Aguilar | 925 numbers, partly glossed, the rest ticked off |
| 21 | 7 May, Aguilar to Jara: Nafarrate is provisional and will keep out of civil matters | no |
| 22 | telegram no. 125, Orizaba, 8 May, Jara to Aguilar: noted | no |
| 23-24 | Rito Nacional Mexicano to Carranza, 13 September 1916 | no |
| 25-29 | typed clear copy of telegram A, with the beginning that is missing on the forms | no |
| 30 | masonic New Year letter to Carranza | no |
| 31 | a back, with sums | no |

So the file holds two cipher telegrams, not about ten: the lead counted the sheets.

## Texts

- A: [reading](texts/reading_a.md), [English](texts/translation_a.md), [raw key output](texts/decryption_a.txt)
- B: [reading](texts/reading_b.md), [English](texts/translation_b.md), [raw key output](texts/decryption_b.txt)

Jara protests against the naming of General Emiliano P. Nafarrate (spelt Nafarrete in clear) to command in the Huasteca. The reason given is oil: Nafarrate's forces protected drilling and contracts against the decrees of the State.

## Clave 43: what changes

[key.tsv](key.tsv) says for each code how often it occurs in A and in B and whether the value is new; [key_clave43_before.tsv](key_clave43_before.tsv) is the table as we had it before.

| code | before | here | where |
|---|---|---|---|
| 43 | o | **para** | A image 9 "para el futuro" (gloss and clear copy), B image 18 "para el Estado" |
| 83 | y | **para** | B image 19 "para evitar", "para sustraerse" (gloss: *para*), image 20 |
| 41, 81 | none | x | extrangeras, máximun; expresadas |
| 25 | none | ñ | compañías, dueños, mañas |
| 21 | none | j | jefes, jefe |
| 23 | none | ll | desarrollo |
| 52 | none | q | cualquiera, maquinaciones, aquí, Quintanar |

In columbus1916 the gloss over 43 was copied as "rara"; it is *para*. In lopezmanzano1916, 83 = para gives *pertrechos para volverse a levantar* where the text now has *pertrechos y volverse*. Two other places there stay open: *parque [83] pertrechos*, and *individu[43]s*, where 43 is probably a slip for 46 (o). We changed neither folder.

58 earlier values occur here and hold, but 56, 59, 85 and 96 occur once each, in words that carry a slip: these telegrams prove nothing about them. 22 occurs once (u[22] for *un*) and is left without a value; it may be a slip for 20 (n). Twelve earlier values do not occur.

## Test

The table of clave 43 and the rule were written and hashed before any image was opened. Rule: the score of the decoded text (Spanish four-letter model) must be above all 200 tables with the values shuffled, with z of 4 or more, and at least 80 % of the numbers must have a value. One run for each telegram:

| | numbers | with a value | score | best of 200 shuffled | z | |
|---|---|---|---|---|---|---|
| A | 1,450 | 0.990 | -2.234 | -4.212 | 10.1 | pass |
| B | 925 | 0.992 | -2.201 | -4.247 | 10.3 | pass |

Not blind: the glosses lie over the numbers, and thumbnails of the clear copies had been seen before the first copy was made. The model and the scoring script are not in this folder.

A second check, made after the test: a key taken from telegram A alone gives a value to 920 of the 925 numbers of B, and 197 of its 215 words exactly. B adds only 83.

## Count

`python count_words.py`, on [transcription.tsv](transcription.tsv) and [words.txt](words.txt). A word is exact when the key gives it letter for letter (*con* for *com* before p accepted).

| | cipher words | exact, table before | exact, key.tsv | doubtful in sense | not exact |
|---|---|---|---|---|---|
| A | 283 | 253 | 262 | 2 | 19 |
| B | 215 | 191 | 200 | 0 | 15 |

Most of the 34 inexact words carry one wrong number (sender or wire); four in A have a number covered by ink. With the gloss and the clear copy of 1916, 279 of 283 and 212 of 215 are settled. The seven others are Quintanalgea twice, *nombrar* and *extraído* in A, *ex*, *ahí* and *vecino* in B. We keep the lower figures because in those 34 words the clerk's text and the key do not agree.

## Transcription

Pages 3, 5-7 and 17-20 were copied twice, from different enlargements: no difference. Pages 8-12 were copied once. One reader both times. No person has checked the copy, the readings or the English.

## Open

- [ ] A second copy of images 8-12, and four covered numbers (image 9 line 6, image 10 lines 12 and 13) - blocker: illegible
- [ ] Quintanalgea: Quintana, Quintanar or two names? - blocker: workable
- [ ] 83 and 43 in lopezmanzano1916 - blocker: workable

Tools: Python scripts in this folder. Work by Claude agents, directed by Brice Dudout, 31 December 2026.
