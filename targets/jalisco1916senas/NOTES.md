# jalisco1916senas: recognition signals for a patrol, two loose sheets, 1916 or 1917

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/153, part 1, PDF p. 100, and XI/481.5/152, PDF p. 3. Not a catalogue entry. The scans are linked, not copied.

Status: read.

**Read.** 7 of 7 cipher words, no hole. This is a very short text, and no outside text proves the key.

| Sheet | Signs | Cipher words | Sure |
|---|---|---|---|
| [153, part 1, p. 100](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_153_1.pdf#page=100) | 19 | 3 | 3 |
| [152, p. 3](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_152.pdf#page=3) | 26 | 4 | 4 |

[Transcription](transcription.txt), [key](key.tsv), [raw decryption](decryption.txt), [reading](reading.md), [English](translation.md).

## The message
A patrol goes out with a flag, *blanco* and *negro*. Its signal is *atención* and *asamblea*, its countersign *atención* and *paso de camino*. The last three look like the names of bugle calls, so patrol and post probably knew each other by bugle; that is the contributor’s suggestion.

**One message on two sheets.** The first sheet ends with *y como seña*, a cipher word and a mark like "#". The second begins with *y* and a cipher word and has *y contraseña*. The sheets are in two files. That they are one message is the contributor’s inference from the hand, the key and the sense. Nothing on the paper says it. We did not compare the hands.

**The date.** The sheets have no date. File 152 is labelled Jalisco 1916 and file 153 Jalisco 1917. Bernardo Montalvo noted that the sheet in file 153 lies between copies of telegrams of 3 and 4 September 1917. So: 1916 or 1917, not dated.

**The sender.** A major, "R. B. A…"; the name is hard to read (Montalvo’s note has Antuna, Ortega, Arteaga).

## Key
Two-figure numbers for letters. The tens go in pairs that mean the same: 1 and 5, 2 and 4, 3 and 7, 6 and 9.

| Tens | Units |
|---|---|
| 1 or 5 | 4 = a, 6 = m, 7 = i, 9 = l |
| 2 or 4 | 2 = l, 4 = i, 6 = t, 8 = a |
| 3 or 7 | 3 = n, 4 = s, 6 = r, 7 = g, 8 = b |
| 6 or 9 | 2 = e, 3 = o, 4 = p, 5 = c |

17 of the 27 numbers stand once. The letters g (77), p (64) and r (76) rest on one place each. These values are marked in key.tsv by the count 1.

## How it was found
tox5tox5 started from the clear words round the cipher: a flag is described by its colours. The rest followed from the letters found. No clear text of the message is known.

## Test
- 45 signs, 27 different numbers: 18 times a number comes back, and it always has the same letter.
- Ten pairs of numbers show the pairing of the tens (14/54, 28/48, 17/57, 26/46, 33/73, 34/74, 38/78, 62/92, 63/93, 65/95). The contributor did not look for it; it came out of the reading. No pair breaks it.
- Key search: 1,432 number tables of this repository share eight or more numbers with it; the best agreement is 0.33. So it is none of them.

## Transcription doubts
- none: the 45 numbers are the same in the copies of tox5tox5 and of Bernardo Montalvo. The sheet in file 152 was compared with the scan in the review: 26 of 26 numbers as given. The sheet in file 153 was not opened by us. The first clear word is doubtful (*Sale* or *Sólo*); it is not cipher.

## Limits
- Seven words. A text of this length cannot prove a key with 27 numbers by itself; the fit of the clear words and the pairs of tens support it.
- No person has checked the signs or the reading.

## Remaining gaps
None in the cipher. Date, place and sender stay open.

## Escalation
- [x] siblings - no other sheet in this key is known
- [x] known-keys - 1,432 tables compared, none agrees

## Prior work
Bernardo Montalvo copied both sheets first and listed them as not read (N1668 and N1670). The sweep of 27 December 2026 (`research/sweep_2026-12-27_ahsedena_4815`) named them as too short. No earlier reading was found in this repository or in the lists of the WWI Cipher Repository that we hold.

## Credit
tox5tox5, [issue #5922](https://github.com/dbourdeau/cyphersolver/issues/5922), with Claude (Anthropic), CC BY 4.0: the joining of the two sheets, key, reading and translation.

Bernardo Montalvo, with Claude: first transcription of both sheets, [Zenodo 10.5281/zenodo.25734115](https://doi.org/10.5281/zenodo.25734115), CC BY 4.0.
