# chihuahua1911: two telegrams to the 2nd Military Zone, Chihuahua, May 1911, in two keys of one build

Status: read. 33 of 37 cipher words (89.2%) in two telegrams.

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/65, part 2. Not a catalogue entry. The scans are linked, not copied.

Two columns of the Federal Army on their way to Chihuahua in the last days of the revolution of 1911 report to the headquarters there. Each has a key of its own.

| | Telegram | Signs | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| 65_2-p061 | 17 or 18 May 1911, Col. Alberto Dorantes, San Sóstenes, to Gen. Lauro del Villar, 2nd Military Zone, Chihuahua, XI/481.5/65, part 2, PDF p. 61 | 83 | 12 | 9 | 3 | [reading](texts/65_2-p061_reading.md), [English](texts/65_2-p061_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_65_2.pdf#page=61) |
| 65_2-p169 | 29 May 1911, Brig. Gen. Joaquín Téllez, Rosales, to the General commanding the Zone, Chihuahua, XI/481.5/65, part 2, PDF p. 169 | 138 | 25 | 24 | 1 | [reading](texts/65_2-p169_reading.md), [English](texts/65_2-p169_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_65_2.pdf#page=169) |

**65_2-p061.** 17 or 18 May 1911, Col. Alberto Dorantes, San Sóstenes, to Gen. Lauro del Villar, 2nd Military Zone, Chihuahua; XI/481.5/65, part 2, PDF p. 61. General Luque’s column has 1,600 men, with families from Ojinaga and Coyame, eight hundred animals and eighty carts; Dorantes asks for orders to march on. The telegraph office’s copy on PDF p. 60 has letters written over the numbers. Open: ochocientos, ordenes, marcha.

**65_2-p169.** 29 May 1911, Brig. Gen. Joaquín Téllez, Rosales, to the General commanding the Zone, Chihuahua; XI/481.5/65, part 2, PDF p. 169. Téllez comes by land with the garrison of Hidalgo district because bridges and water tanks are burnt; the armoured car has been burnt by General Escudero. The text of the time is written in clear below the numbers. A single 8 stands twice for *que*. It may be short for 18, 48 or 78. Open: carro.

A word is *sure* only when every sign gives its letter with the key. Spelling as sent.

## Key
Both keys have three alphabets of thirty places. The tens of a number name the row, three tens to each row, and the last figure gives the place. Full lists in [key_A.tsv](key_A.tsv) (Dorantes) and [key_B.tsv](key_B.tsv) (Téllez). Letters in brackets do not occur in the text and come only from the order of the alphabet.

| Key A, tens | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4, 6, 8 | a | (b) | c | d | e | f | g | h | i | (j) |
| 1, 3, 9 | (k) | l | ll | m | n | (ñ) | o | p | q | r |
| 2, 5, 7 | s | t | u | (v) | (x) | (y) | (z) | | | |

| Key B, tens | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3, 6, 9 | a | b | c | d | e | (f) | g | (h) | i | (j) |
| 2, 5, 8 | l | ll | m | n | ñ | o | p | (q) | r | rr |
| 1, 4, 7 | s | t | u | v | (x) | y | (z) | que? | | |

[luque1911](../luque1911/NOTES.md) and [diaz1911](../diaz1911/NOTES.md) have the same kind of table with other values.

No other key file of this repository has the same table (compared by program).

## How it was found
tox5tox5 took key A from the letters that the telegraph office wrote over the numbers of its copy (p. 60), and key B from the clear text below the numbers.

## Test
The two keys come from clear texts of the same messages, so these texts do not test them. What speaks for them is the order: every letter falls in its place in an alphabet.

## Transcription doubts
- none: the contributor marked no sign as doubtful. The sheets were not opened here, so no sign was checked against the image.

The slips are marked as holes in the reading:

| Telegram | Word | The key gives |
|---|---|---|
| 65_2-p061 | *ochocientos* | ochocqentos |
| 65_2-p061 | *ordenes* | ordenns |
| 65_2-p061 | *marcha* | macha |
| 65_2-p169 | *carro* | carrm |

## Limits
- The signs, the readings and the English are tox5tox5’s, made with an AI model ([issue #6124](https://github.com/dbourdeau/cyphersolver/issues/6124)). Here the key was applied again by program and every word was counted again (`verification/words_6124.tsv`). A word is *sure* only when every sign gives its letter with the key; a clear text of the time does not fill a hole here. No person has checked these texts.
- 65_2-p061 stands exactly at the bar: 9 of 12 words. One more hole would make it “read in part”. The telegraph copy on p. 60 gives 7 of 12 by the contributor’s count.
- The sheets and the clear texts were not opened here.
- The date of 65_2-p061 is 17 or 18 May.
- Printed works were not searched.

## Remaining gaps
- ochocientos, ordenes, marcha (65_2-p061) - blocker: no-key-material; the signs as copied do not give the word
- carro (65_2-p169) - blocker: no-key-material; the signs as copied do not give the word

## Escalation
- [x] siblings - no other telegram in key A or key B is known to us
- [x] clear-pages - PDF p. 60 has the letters for 65_2-p061; the text stands on the sheet of 65_2-p169
- [x] known-keys - compared by program with every key file under targets/: none is the same
- [ ] print - not searched
- [x] key-rebuild - the tables are regular; the letters in brackets do not occur
- [ ] retry - the four open words were not looked at again on the scan; 65_2-p061 stands exactly at 75%, so a second look at that sheet would help

## Prior work
No earlier reading of these sheets was found in this repository. The contributor did not find them in Bernardo Montalvo’s general index (Zenodo) either. DECODE, Cryptiana and printed works were not searched. We make no claim of a first reading.

## Credit
Both telegrams: tox5tox5, [issue #6124](https://github.com/dbourdeau/cyphersolver/issues/6124), with Claude (Anthropic): transcription, readings and translations. The two keys are tox5tox5’s too.
