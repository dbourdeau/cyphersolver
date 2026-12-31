# gonzalez1880b: General Manuel González to General Francisco Tolentino, five telegrams, July 1880

Status: already solved. Tolentino's staff wrote the clear texts below the telegrams or on the next page. This folder adds the key and the copies. Key alone: 107 of 142 cipher words; with the clear copies 128.
Found by tox5tox5 (issue #5572, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [12067 pp. 33-34](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=33) | Manuel González | Mexico City, 1880-07-01 | p. 34 | 62 | 55 | 31 | 10 | 14 |
| [12067 p. 70](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=70) | Manuel González | Celaya, 1880-07-11 | p. 71 | 46 | 24 | 18 | 6 | 0 |
| [12067 p. 95](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=95) | Manuel González | Silao, 1880-07-15 | p. 95 | 12 | 14 | 13 | 1 | 0 |
| [12067 p. 149](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=149) | Manuel González | Guadalajara, 1880-07-25 | p. 150 | 27 | 22 | 20 | 2 | 0 |
| [12067 p. 184](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=184) | Manuel González | Guadalajara, 1880-07-29 | p. 185 | 31 | 27 | 25 | 2 | 0 |

Together: 178 numbers, 142 cipher words, 107 from the key, 21 more from the clear copies, 14 not settled.

## The key

key.tsv has only what occurs: the letters, and the cover words set against the clear copies. A cover word mostly has the first letter of its plain word (*pisar* = *para*, *libano* = *luego*). "Nc" is a number with *centavos*, an ending; *qq* (*quintales*) marks the plural.

It is a third set of González: his telegram of 11 May 1880 to the ministry ([gonzalez1880](../gonzalez1880/NOTES.md)) has other cover words and letters.

Evidence: The clear copies of Tolentino's staff (12067 pp. 34, 71, 95, 150, 185).

## Test

Mostly cover words, each used once or twice: no test is possible. The key rests on the clear copies.

On 29 July González tells Tolentino to use the equivalent words and not numbers: "he dicho que con los números se hacen los mensajes ininteligibles". The slips in these telegrams are nearly all in the numbers.

## Words with a slip

The word, and in brackets what the key gives:

- 12067 pp. 33-34: *marchar* (marcha), *personal* (ñpersonal), *Mazatlán* (?), *[?]* (?), *[?]* (???), *de* (de), *la* (la), *que* (que), *[?]* (?), *de* (de), *la* (la), *[?]* (?), *[?]* (?), *de* (de), *[?]* (?), *[?]* (??), *llego* (???), *[?]* (?), *corta* (??rta), *salga* (t?lga), *Reyes* (rey?s), *feccionado* (fecsionado), *[?]* (??), *Ynzunza* (yzunzy)
- 12067 p. 70: *va por* (?), *vía* (?ia), *tierra* (tiera), *mar* (agua), *embarcaciones* (gmayrcaciones), *montaña* (?ontaña)
- 12067 p. 95: *l* (?)
- 12067 p. 149: *tinue* (tinve), *campaña* (campañ?)
- 12067 p. 184: *mensajes* (mensaje), *ininteligibles* (inninteligbles)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 12067 pp. 33-34: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 70: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 95: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 149: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 184: the numbers and the clear copy. The copy here is the agent's own.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- 12067 pp. 33-34, *salga*: one number is lost in a tear.
- 12067 p. 70, "o por mar": the sheet has 158 136 152 158, which is *agua*; the clear copy has *mar*.
- The review copied the five sheets again from the scans. The contributor's list of numbers follows the clear words and differs from the sheets in some places.

## Remaining gaps

- 12067 pp. 33-34, "metafora con centavos ... empezar arrobas al maiz": 14 of 55 words not settled - blocker: no-key-material; the staff's version ("Vista lo mandado puede quedarse en esa el Gral. R. Márquez") does not follow the cipher word for word

## Escalation

- [x] siblings: the contributor went through the file; the five telegrams are those of the table.
- [x] clear-pages: used.
- [x] known-keys: the word book is that of plata1879 (KubaFracek, pull request #3436); the cover words are not those of gonzalez1880 or tolentino1879.
- [x] print: not searched; the reading does not depend on it.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the slips were looked at again on the scans in the review.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5572, CC BY 4.0): the telegrams, the copies, the key and the readings. KubaFracek: the word book (plata1879). Counts and checks: the review (AI agent).
