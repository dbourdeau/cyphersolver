# pena1879: Miguel de la Peña and General Servando Canales, Matamoros, to the Minister of War, May to August 1879

Status: already solved. The War Ministry deciphered the telegrams, and the clear copies are in the same files. This folder adds the key and the copies.
Found by tox5tox5 (issue #4505, 27 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11686 pp. 123, 125, 126](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=123) | Miguel de la Peña | Matamoros, 1879-05-13 | 11686 pp. 128-129 | 109 | 35 | 30 | 4 | 1 |
| [11686 p. 139](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=139) | Gen. S. Canales | Matamoros, 1879-05-28 | 11686 p. 140 | 29 | 9 | 8 | 1 | 0 |
| [11686 p. 141](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=141) | Gen. S. Canales | Matamoros, 1879-05-31 | 11686 p. 142 | 50 | 19 | 18 | 1 | 0 |
| [11686 p. 153](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=153) | Gen. S. Canales | Matamoros, 1879-06-08 | 11686 p. 154 | 18 | 8 | 7 | 1 | 0 |
| [11686 p. 161](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=161) | Gen. S. Canales | Matamoros, 1879-06-24 | 11686 p. 162 | 13 | 13 | 13 | 0 | 0 |
| [11686 p. 163](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=163) | Gen. S. Canales | Matamoros, 1879-07-19 | 11686 p. 166 | 10 | 10 | 10 | 0 | 0 |
| [11686 p. 184](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11686.pdf#page=184) | Gen. S. Canales | Matamoros, 1879-08-01 | 11686 p. 186 | 44 | 15 | 13 | 1 | 1 |
| all | | | | 273 | 109 | 99 | 8 | 2 |

## The system

Four things are mixed in one telegram:

1. **Letters for letters**: a g, c e, d p, e o, g n, h m, i ll, j l, l j, ll i, m h, ñ c, o a, p b, q z, u v, v u, w t, x s, y r (cipher, plain).
2. **Numbers for letters**, in two runs of the alphabet: 152 a to 160 l, and 132 d to 151 z.
3. **Words for words**, mostly with the same first letter: *galgo* for *Gobernador*, *paladin* for *parte*, *normandia* for *novedad*. 72 of them are in [key.tsv](key.tsv).
4. **A number with *cs*** after a word marks the ending: *oca* 6 = *ocupan*, *racion* 77 = *robar*, *pinchar* 1 = *podrá*.

The design is that of [plata1879](../plata1879/NOTES.md), and the endings are used as there and in [ogazon1877](../ogazon1877/NOTES.md). The letters, the numbers and the cover words are others, so it is a key of its own. By the contributor five cover words occur in both, all with another meaning.

1257 in the telegram of 31 May stands for *orden*. By the contributor Plata has 1282 for it and the numbers of Canales are 7 lower, which gives 1275: two figures are changed. 68 (13 May) stands for *armas*; the review found no other case.

The meaning of a cover word comes only from the clear copy of the telegram it is in. Only *normandia* (*novedad*) and *galgo* (*Gobernador*) are met twice. So the words "from the key" below are not a test of the key, except those in letters and numbers.

## Test

- By the contributor, 90 of 91 numbers for letters agree and 99 of 106 letters.
- By the contributor, two more telegrams of Canales, of 17 and 18 July 1879 (exp. 9924 pp. 225 and 230, clear copies pp. 227 and 232), have twelve words in the same numbers, 85 numbers, and all agree. They were not used to make the table. The review read the numbers on the two scans: all 85 agree. The clear copies were not opened.

## Where the cipher and the clear copies differ

By the contributor: on 13 May *templario* stands where the copy has the name *Jesús L. Torres*. On 31 May the copy has *presidente del Ayuntamiento de Tula*. On 24 June *pide* is not in the copy. On 1 August *facto* is not in the copy.

## Words with a slip

The word, and in brackets what the key gives:

- 11686 pp. 123, 125, 126: *importancia* (mportancia), *incapaz* (incapan), *Santa Cruz* (santa?ruz), *corregira* (colregila)
- 11686 pp. 123, 125, 126, not settled: *templario* (?)
- 11686 p. 139: *trasmitirle* (trasbitirle)
- 11686 p. 141: *Gojon* (g?jon)
- 11686 p. 153: *vigilancia* (vvgilancia)
- 11686 p. 184: *esas* (esa?)
- 11686 p. 184, not settled: *facto* (?)

## What was checked

- The key was run over all 273 signs by script: 99 of 109 cipher words come out whole, 8 have a slip that the clear copies settle, 2 are not settled.
- The copies were not compared with the scans in the review: Memórica México refused our request (403). No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- *copia* and *copin* (13 May) - read: both *Coronel*; checked: decode. *copia* comes first (11686 p. 123, form 1) and *copin* second (p. 125, form 2), as in transcription.txt: the contributor looked at the scans again (issue #4505, 28 Dec 2026).

## Remaining gaps

- *templario* (11686 pp. 123-126) - blocker: open-codes; the copy has a name in this place
- *facto* (11686 p. 184) - blocker: open-codes; the copy leaves it out

## Escalation

- [x] siblings: the contributor went through the file; no other item in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with 1757 key files of the repository; none fits.
- [x] print: not searched.
- [x] key-rebuild: the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4505, CC BY 4.0): the telegrams, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
