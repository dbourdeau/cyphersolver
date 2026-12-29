# gonzalez1919_sonora: General Pablo González's command, three telegrams in "Clave Sonora", June to September 1919

Status: read. 19 of 21 cipher words are given by the key (90.5%).
Found by Tarruck Wheeler (issue #4737, 28 December 2026). Method: key recovered from ciphertext-only.
Catalogue: #12992.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [check](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/185, PDF p. 86; exp. XI/481.5/225, PDF pp. 73 and 81. The scans are linked, not copied.

| pages | from, to | date | signs | cipher words | not given by the key |
|---|---|---|---|---|---|
| [exp. 185, p. 86](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_185.pdf#page=86) | Cuautla to Puebla | 16 June 1919 | 32 | 8 | 1 |
| [exp. 225, p. 73](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_225.pdf#page=73) | Puebla to Oaxaca | 3 July 1919 | 29 | 5 | 0 |
| [exp. 225, p. 81](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_225.pdf#page=81) | Puebla to Tacubaya | 7 September 1919 | 53 | 8 | 1 |

The keys are named on the sheets.

## The key

The second figure is the column. The first figure is the row, and each row has two first figures to pick from. A dot is a cell that does not occur.

```
      0  1  2  3  4  5  6  7  8  9
1 9   .  e  a  g  i  h  f  c  b  d
0 7   m  .  .  p  r  .  o  ll l  n
3 5   v  y  s  .  .  .  .  u  t  x
```

*d* (19) and *y* (31) come from the telegram of 3 July, one sign each. 44 and 54 are not in the table.

González's headquarters used several tables of this type (three rows, a to i, l to r, s to z), each with the name of a place or star: [Sonora](../gonzalez1919_sonora/NOTES.md), [Veracruz](../gonzalez1919_veracruz/NOTES.md), [Durango](../gonzalez1919_durango/NOTES.md), [Tabasco](../gonzalez1919_tabasco/NOTES.md), Saturno ([villasenor1917](../villasenor1917/NOTES.md)). The letters are mixed differently in each, and the name does not give the order. None of them opens another.

## Test

Made by the contributor, not made again: on the numbers shuffled three times the solver never gave Spanish (scores 716 to 719 below zero, against 644 for the real order). Outside check: the clear telegram on exp. 225, PDF p. 82 has the names Colucán and Pablo Soto, found after the key was finished. The telegram of 3 July was not used for the key; it reads 27 of its 29 numbers straight.

## Words that differ from the key

- R02: 44 gives *{44}*, read *#*
- R10: 15 12 98 91 54 gives *habe{54}*, read *habe[r]*

44 may be a sign for the word *de*. One use cannot prove it.

## What was checked

- The key was run over all 114 signs by script.
- All numbers compared with the scans (exp. 185 p. 86; exp. 225 pp. 73 and 81): no difference. PDF p. 82 was not opened in the review.
- Not searched: the printed literature, DECODE. No person has checked the images or the reading.

## Transcription doubts

- 76 before 54 (exp. 225 p. 81) - read: not read, *habe[r]* stands open; checked: image, decode; it stands between two pen marks and may be struck out.

## Remaining gaps

- 44 (16 June) and habe[r] (7 September) - blocker: no-key-material; 44 and 54 stand once each and are not in the table; no key sheet is known.

## Escalation

- [x] siblings: the contributor looked through the file; what is in this key is here.
- [x] clear-pages: the contributor found no clear copy in the file.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none is the same.
- [x] print: one web search by the contributor; printed editions were not searched. One more web search in the review found nothing.
- [x] key-rebuild: every sign that has a sure value has it.
- [x] retry: the doubtful signs were looked at again on the scan in the review.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #4737, CC BY 4.0): the transcription, the key, the reading and the translation. Files and counts: the review (AI agent).
