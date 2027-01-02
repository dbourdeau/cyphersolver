# escudero1911: Antonio M. Escudero, Hacienda de San Lorenzo, to the General commanding the Zone at Chihuahua, 29 January 1911

Status: read. 72 of 83 cipher words (86.7%).

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/62, part 1. Not a catalogue entry. The scans are linked, not copied.

A report on the field of La Mojina after the fight, in clear and cipher mixed. ([escudero1878](../escudero1878/NOTES.md) and the later folders of that name are other matters.)

| | Telegram | Signs | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| 62_1-p208 | 29 January 1911, Antonio M. Escudero, Hacienda de San Lorenzo, to the General commanding the Zone, Chihuahua, XI/481.5/62, part 1, PDF p. 208 | 592 | 83 | 72 | 11 | [reading](texts/62_1-p208_reading.md), [English](texts/62_1-p208_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_62_1.pdf#page=208) |

**62_1-p208.** 29 January 1911, Antonio M. Escudero, Hacienda de San Lorenzo, to the General commanding the Zone, Chihuahua; XI/481.5/62, part 1, PDF p. 208. After the fight at La Mojina, near El Carmen: twenty-eight dead of the troops and some seventy to eighty of the enemy, among them Pascual Orozco the father. The rebels besiege San Buenaventura. A typed “Traducción” stands on PDF p. 209. Open: Carmen, Mojina, batallon, enemigo, estos, caballos, varios, enemigo, cabecillas, Buenaventura, dicho.

A word is *sure* only when every sign gives its letter with the key. Spelling as sent.

## Key
Two-figure numbers for letters; the common letters have two or three numbers. Full list in [key.tsv](key.tsv).

a 31 61 71, b 41, c 11 81, ch 72, d 42, e 12 82 92, f 33 73, g 43, h 13, i 34 64 74, j 44, l 35 45 75, m 15 85, n 36 66 76, o 16 86 96, p 37 77, r 17 87 97, s 38 68 78, t 28 48, u 39 79, v 29 49 59, x 70, y 40, z 10. Q does not occur.

No other key file of this repository has the same table (compared by program).

## How it was found
This project’s sweep of 23 December 2026 had found part of the key from the cipher of a telegram of February 1911 (exp. 62, part 1, PDF pp. 223-224; `research/hunt_2026-12-23/mexico4/held.json`), and had noted that p. 208 is in the same key and that p. 209 is its clear text. tox5tox5 completed the key from that clear text and made the reading. Three values of the sweep were wrong: 73 is *f*, not *q* (*rectificacion*, *verificose*, *identificose*); 10 is *z*, not *j* (*desmoralizado*); 40 is *y*, not *v* (*treinta y dos*).

## Test
The key comes from a clear text of the same message, so this telegram does not test it. Most of the values had been found in the sweep from the cipher of another telegram alone.

## Transcription doubts
- none: the contributor marked no sign as doubtful, apart from the figures given as ?. The sheet was not opened here, so no sign was checked against the image.

The slips are marked as holes in the reading:

| Telegram | Word | The key gives |
|---|---|---|
| 62_1-p208 | *Carmen* | car?men |
| 62_1-p208 | *Mojina* | mojana |
| 62_1-p208 | *batallon* | batpgon |
| 62_1-p208 | *enemigo* | eiemigo |
| 62_1-p208 | *estos* | entos |
| 62_1-p208 | *caballos* | cabalos |
| 62_1-p208 | *varios* | uarios |
| 62_1-p208 | *enemigo* | eoemigo |
| 62_1-p208 | *cabecillas* | cabecilas |
| 62_1-p208 | *Buenaventura* | buenaventira |
| 62_1-p208 | *dicho* | dichn |

## Limits
- The signs, the readings and the English are tox5tox5’s, made with an AI model ([issue #6129](https://github.com/dbourdeau/cyphersolver/issues/6129)). Here the key was applied again by program and every word was counted again (`verification/words_6129.tsv`). A word is *sure* only when every sign gives its letter with the key; a clear text of the time does not fill a hole here. No person has checked these texts.
- The sheet and the “Traducción” were not opened here.
- *Varios* counts as a hole: its first number shows only a 9 on the sheet. The contributor took it as 79 (*uarios*); 49 would give *varios*.
- Printed works were not searched.

## Remaining gaps
- Carmen, Mojina, batallon, enemigo, estos, caballos, varios, enemigo, cabecillas, Buenaventura, dicho (62_1-p208) - blocker: no-key-material; the signs as copied do not give the word

## Escalation
- [x] siblings - the sweep lists more telegrams in this key, all in exp. 62: part 1 pp. 223-224; part 2 pp. 196-197; part 3 pp. 125-131, 198, 324-333; part 4 pp. 114, 140-145, 289-290, 336. They are the next step and are not transcribed here
- [x] clear-pages - “Traducción”, PDF p. 209
- [x] known-keys - compared by program with every key file under targets/: none is the same
- [ ] print - not searched
- [x] key-rebuild - only q is not known
- [ ] retry - the eleven open words were not looked at again on the scan

## Prior work
No earlier reading of these sheets was found in this repository. The contributor did not find them in Bernardo Montalvo’s general index (Zenodo) either. DECODE, Cryptiana and printed works were not searched. We make no claim of a first reading.

## Credit
The telegram: tox5tox5, [issue #6129](https://github.com/dbourdeau/cyphersolver/issues/6129), with Claude (Anthropic): transcription, readings and translations. With it the completed key.

Daniel Bourdeau: the lead and part of the key, sweep of 23 December 2026.
