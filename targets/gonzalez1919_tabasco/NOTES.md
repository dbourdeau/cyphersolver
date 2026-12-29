# gonzalez1919_tabasco: Tacubaya to General Pablo González, "Clave Tabasco", 7 March 1919: an escort for a train of explosives

Status: read. 21 of 23 cipher words are given by the key (91.3%).
Found by Tarruck Wheeler (issue #4751, 28 December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [check](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/185, PDF pp. 29-30. The scans are linked, not copied.

| pages | from, to | date | signs | cipher words | not given by the key |
|---|---|---|---|---|---|
| [exp. 185, pp. 29-30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_185.pdf#page=29) | Tacubaya to Mexico | 7 March 1919 | 98 | 23 | 2 |

Bernardo Montalvo names a "Clave Tabasco" among the keys of this headquarters that were not opened; the sheet was found by Tarruck Wheeler.

The place of the addressee is not on the sheet as copied; "Mexico" in the table stands for the country.

## The key

The second figure is the column. The first figure is the row, and each row has two first figures to pick from. A dot is a cell that does not occur.

```
      0  1  2  3  4  5  6  7  8  9
0 7   a  c  .  h  e  b  ch d  g  i
5 9   .  .  o  qu .  l  m  n  p  r
3 6   s  u  .  .  y  t  v  x  .  .
```

53 stands once, for *qu*. 29 stands once, where *de* is wanted. b, ch, v and x rest on one or two numbers.

González's headquarters used several tables of this type (three rows, a to i, l to r, s to z), each with the name of a place or star: [Sonora](../gonzalez1919_sonora/NOTES.md), [Veracruz](../gonzalez1919_veracruz/NOTES.md), [Durango](../gonzalez1919_durango/NOTES.md), [Tabasco](../gonzalez1919_tabasco/NOTES.md), Saturno ([villasenor1917](../villasenor1917/NOTES.md)). The letters are mixed differently in each, and the name does not give the order. None of them opens another.

## Test

Made by the contributor, not made again: on the numbers shuffled four times the solver never gave Spanish (591 to 609 below zero, against 512). 

## Words that differ from the key

- R03: 72 92 96 75 59 74 60 gives *{72}ombres*, read *[h]ombres*
- R06: 29 gives *{29}*, read *#*

The Oliver American Trading Company sued Mexico in New York; the case reached the US Supreme Court in 1924 (264 U.S. 440; by the contributor, not checked in the review).

## What was checked

- The key was run over all 98 signs by script.
- All numbers compared with the scan (PDF pp. 29-30): no difference. The first number of the second sheet looks like 72.
- Not searched: the printed literature, DECODE. No person has checked the images or the reading.

## Transcription doubts

- 72, the first number after "compuesta de 25" (second sheet) - read: *[h]ombres*, open; checked: image, decode; it stands beside a small tear, and the word needs 73 or 03 (h).

## Remaining gaps

- none.

## Escalation

- [x] siblings: the contributor looked through the file; what is in this key is here.
- [x] clear-pages: the contributor found no clear copy in the file.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none is the same.
- [x] print: one web search by the contributor; printed editions were not searched. One more web search in the review found nothing.
- [x] key-rebuild: every sign that has a sure value has it.
- [x] retry: the doubtful signs were looked at again on the scan in the review.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #4751, CC BY 4.0): the telegram, the transcription, the key, the reading and the translation. Files and counts: the review (AI agent).
