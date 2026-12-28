# gonzalez1919_veracruz: General Pablo González to Col. J. Rodríguez Malpica, "Clave Veracruz", 16 June 1919

Status: read. 21 of 22 cipher words are given by the key (95.5%).
Found by Tarruck Wheeler (issue #4738, 28 December 2026). Method: key recovered from ciphertext-only.
Catalogue: #12993.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [check](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/185, PDF p. 88. The scans are linked, not copied.

| pages | from, to | date | signs | cipher words | not given by the key |
|---|---|---|---|---|---|
| [exp. 185, p. 88](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_185.pdf#page=88) | Cuautla to Puebla | 16 June 1919 | 132 | 22 | 1 |



## The key

The second figure is the column. The first figure is the row, and each row has two first figures to pick from. A dot is a cell that does not occur.

```
      0  1  2  3  4  5  6  7  8  9
0 8   i  .  b  e  h  a  g  f  d  c
2 6   r  m  l  .  .  j  .  o  n  .
1 9   .  v  t  y  .  s  .  z  .  u
```

*Forajes* stands with one r in the cipher.

González's headquarters used several tables of this type (three rows, a to i, l to r, s to z), each with the name of a place or star: [Sonora](../gonzalez1919_sonora/NOTES.md), [Veracruz](../gonzalez1919_veracruz/NOTES.md), [Durango](../gonzalez1919_durango/NOTES.md), [Tabasco](../gonzalez1919_tabasco/NOTES.md), Saturno ([villasenor1917](../villasenor1917/NOTES.md)). The letters are mixed differently in each, and the name does not give the order. None of them opens another.

## Test

Made by the contributor, not made again: a key found from the first three runs only gives 47 of 49 numbers right in the other three. On the numbers shuffled three times the solver never gave Spanish (735 to 758 below zero, against 503). 

## Words that differ from the key

- R05: 61 80 68 00 95 12 60 80 08 67 15 gives *ministridos*, read *ministr[a]dos*

## What was checked

- The key was run over all 132 signs by script.
- All 132 numbers compared with the scan: no difference.
- Not searched: the printed literature, DECODE. No person has checked the images or the reading.

## Transcription doubts

- none: all 132 numbers were compared with the scan in the review, with no difference and no doubtful figure.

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

Tarruck Wheeler, with Claude (Anthropic) (issue #4738, CC BY 4.0): the transcription, the key, the reading and the translation. Files and counts: the review (AI agent).
