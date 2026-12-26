# corona1873: General Ramón Corona, Guadalajara, to the Minister of War, two telegrams of July 1873 in the "clave Santacilia"

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 6 of 8 cipher words come straight from the key; the other two, *Ceballos* and *sierra*, need one or two letters mended and are certain in context. The key was not broken by us: it is rebuilt from nine telegrams in the same cipher that the ministry or Corona's office could read at the time. What is new is the reading of the two that have no clear copy in the files. No person has checked the images.

[Reading, 5 July](reading_0705.md) · [English](translation_0705.md) · [Reading, 19 July](reading_0719.md) · [English](translation_0719.md) · [key](key.tsv) · [the nine key telegrams, word by word](key_telegrams.tsv) · [word by word](words.tsv)

> **5 July 1873.** Please impress on General Ceballos the need to keep two expeditions of federal troops, with some auxiliaries, moving on the sierra. Explanations follow by mail.
>
> **19 July 1873.** General Ceballos says in a telegram of yesterday: "Lozada is giving orders to all the chiefs of the sierra to submit in obedience to the Government. Until the answers come in I have ordered Robles to stay on watch, he at La Yesca and Altamirano at Hochotetal." I answered that I had taken note.

The words that were in cipher are *general Ceballos*, *sobre la sierra* and *Lozada da órdenes*. The rest is in clear on the sheets.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, on Memórica México. The scans are linked, not copied.

| telegram | page | numbers | cipher words | straight from the key |
|---|---|---|---|---|
| Corona to the Minister of War, 5 July 1873, received 7:20 in the evening | [XI/481.4/11730, PDF p. 14](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=14) | 27 | 5 | 3 |
| Corona to the Minister of War, 19 July 1873, received 4:10 in the afternoon | [XI/481.4/11730, PDF p. 52](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=52) | 10 | 3 | 3 |

Neither is in the catalogue. The minister was Ignacio Mejía.

**Who read them before us.** The minister's office, which had the key. Under the telegram of 19 July stands the draft of its answer, "Ent.º del parte (con cifras) del Gral Ceballos", noted, 19 July. The sheets carry no decipherment and we found none in the file.

**The name of the cipher.** Corona wired on 4 January 1873 about "my message in ciphers of yesterday" and ended "Clave Santacilia" ([10905 p. 45](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=45); the copy sent on to Veracruz is [p. 46](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=46)). The message of 3 January is one of the nine key telegrams. We suppose that the cipher was named after Pedro Santacilia, President Juárez's son-in-law; the file does not say so.

## How the cipher works

Most letters have two or more numbers, and the sender takes any of them. Consonants run backwards through the alphabet, in blocks:

| z | y | v | t | s | r | q | p | ñ | n | m | l | j | h | g | f | d | c | b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 20 | 21-23 | 24-26 | 27-29, 44 | 30 | 31-33 | 34 | 35-37 | 39, 40 | 41-43 | 45 | 46 | 47 | 48 | 49, 50 | 52, 53 | 54, 55 |

| a | e | i | o | u |
|---|---|---|---|---|
| 5, 10, 15 | 4, 9, 12 | 3, 8, 13 | 2, 7, 14 | 6, 11 |

A few larger numbers stand for whole words: 188 *Lozada*, 239 *Tepic*, 278 *seis*. One word: `14 29 50 12 36 9 26` = o-r-d-e-n-e-s.

The order is our observation. It was not used to build the key, and it supports it: every settled consonant falls into its place except 44 = r (nine times in the key telegrams), which stands where k would be. The numbers 1, 18, 19, 38 and 51 have no settled value; none occurs in the two telegrams.

## Where the key comes from

`derive_key.py` builds [key.tsv](key.tsv) from nine telegrams read at the time and from nothing else. Eight have a clear text in the files; for the ninth (10905 p. 39, two names) Corona's draft has only the initials, and leaving it out changes no value. A number gets a letter if at least two occurrences agree and they are more than half. All 24 numbers that the two telegrams use for letters are settled this way, the rarest (b = 54) by three occurrences. So no letter of the reading rests on the passage it reads.

| key telegram | clear text | what it says |
|---|---|---|
| [10903 p. 27](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=27), Corona, 21 Nov 1872 | [p. 29](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=29) | Andrés Rosales and Pragedis Núñez, chiefs of importance for Tepic, have come in |
| [10903 p. 28](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=28), Corona, 22 Nov 1872 | [p. 30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=30) | They say they have means; with Sanromán they leave for Mexico City on the 26th |
| [10905 p. 39](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=39), Corona, 3 Jan 1873 | the two names; initials in the draft, [10903 p. 40](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=40) | Rosales and Núñez have come to him and ask for orders |
| [10903 p. 52](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=52), Mejía, received 17 Jan 1873 | beneath | 300 pesos: 200 for Núñez, 100 for Rosales |
| [10903 p. 53](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10903.pdf#page=53), Corona, 17 Jan 1873; as received, [10905 p. 63](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=63) | beneath the first | The Lozada party decided for war in a general meeting on the 15th |
| [10904 p. 31](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10904.pdf#page=31), Mejía, 13 Feb 1873 | beneath | Oceguera is on his way |
| [11725 p. 166](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11725.pdf#page=166), Mejía, 28 June 1873 | [p. 167](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11725.pdf#page=167) | About Aldaz: ask Ceballos for a report by mail, not by telegraph |
| [11730 p. 60](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=60), Corona, 20 July 1873 | [p. 63](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=63) | Ceballos's news of the 19th: pardon refused, Lozada executed at six this morning |

All of these were read at the time. We claim no reading of them; they are here because they are the key.

**188 = Lozada** rests on one place. In the telegram of 20 July (p. 60) the number is written "18-8" after *ha sido ejecutado*, and Corona's clear version of 22 July (p. 63) has "ha sido ejecutado Lozada". The same telegram splits 278 (*seis*) as "2-78". It is independent of the telegram of 19 July, but it is a single witness. Without it the count is 5 of 8.

## Could it be an accident?

[control.py](control.py):

- **Each key telegram read with a key made from the others.** 735 of 773 letters agree with the clear text (95%). The rest are slips of the senders and clerks, such as every c of 17 January except one written with a number for e.
- **Random keys.** The same values were dealt out at random to the same numbers 5,000 times. For 5 July none gives Spanish words as well as the key. For 19 July three of 5,000 do: with nine letters that passage is too short to prove anything alone. It rests on the key from the other telegrams, and on its sense.

`docs/_validate.py` calls the text too short to test, which is right.

**Outside support for 5 July.** On the same day the minister wired Ceballos at Tepic: tell me what federal force is operating in the sierra with the auxiliaries, for there must be at least two columns, "como indiqué hace tiempo" ([11730 p. 28](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=28), clear). That is the request in Corona's telegram: General Ceballos, two expeditions, the sierra, federal troops with auxiliaries. We cannot tell whether it was sent before or after Corona's arrived.

## The two mended words

- **Ceballos.** The key gives *cebalos*, with one l. The clerks elsewhere write ll with two numbers (41 42 in the telegram of 28 June), so we count the word as short of a letter. The name stands in clear in the telegram of 19 July. If one l is accepted as a spelling, the count is 7 of 8.
- **sierra.** The key gives *siessa*: 24 26 stand where two numbers for r (27-29 or 44) are wanted. The figures are plain on the sheet, so the slip is the sender's or the telegraph's.

## What was happening

Manuel Lozada had held the district of Tepic for years almost as a state of its own. In January 1873 he marched on Guadalajara; Corona stopped him at La Mojonera on 28 and 29 January, and a campaign of some months in the mountains followed (Lira Larios 2019, [p. 57](https://www.redalyc.org/journal/898/89862270003/89862270003.pdf#page=26)). By May the American minister in Mexico thought only a few hundred men were left with him ([Nelson to Fish, 1 May 1873](https://history.state.gov/historicaldocuments/frus1873p1v1/d295)).

**5 July.** General José Ceballos commanded at Tepic. On 1 July he had told the minister that only his 600 auxiliaries could follow up the last rebels: federal troops would be destroyed, as had happened to those who last went into the sierra, "en razon á que llueve dia y noche" ([11730 p. 3](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=3)). Corona, his superior at Guadalajara, thought otherwise. He asks the minister to press Ceballos, and puts only the general's name and the sierra in cipher. On 3 July he had passed on, in clear, that Altamirano was about to march for the sierra ([11730 p. 10](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=10)).

**19 July.** Andrés Rosales, one of the two chiefs who had left Lozada in the autumn of 1872 ([p. 40](https://www.redalyc.org/journal/898/89862270003/89862270003.pdf#page=9)) and who are named in the key telegrams, caught him on 14 July at the Cerro de los Arrayanes. Lozada was tried on the 16th, sentenced on the 18th and shot near Tepic on the 19th at six in the morning (Lira Larios, [p. 57](https://www.redalyc.org/journal/898/89862270003/89862270003.pdf#page=26); the reports of the capture are in 11730 pp. 55-58). Ceballos's words, "yesterday", are therefore of 18 July: the prisoner was sending his chiefs orders to submit on the day of his sentence. Corona's telegram reached Mexico City at 4:10 in the afternoon of the 19th, ten hours after the execution. Neither he nor the minister shows any sign of knowing.

The news itself was sent in this cipher on 20 July, and evidently could not be read: on the 22nd Corona repeated it in clear, since it was in ciphers "que no se comprende", and on the 23rd the minister, on the President's decision, ordered it published and asked for a report on the refusal of the pardon ([11730 p. 63](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11730.pdf#page=63)). *El Pájaro Verde* had its first notice on the 24th (Lira Larios, p. 57, note 76).

That Lozada gave such orders as a prisoner is in none of the works we could open. We do not know whether it is in those we could not (below).

*Hochotetal* is spelled so on the sheet. We have not identified the place.

## Is it in print?

We found neither telegram in print. Seen: Regina Lira Larios, "Del Plan Libertador al fusilamiento de Manuel Lozada en 1873", *Tzintzun* 70 (2019), pp. 33-64 ([open copy](https://www.redalyc.org/journal/898/89862270003/89862270003.pdf)), and her article in *Estudios de Historia Moderna y Contemporánea de México* 57 (2019); Elisa Ramírez Castañeda in *El héroe entre el mito y la historia* (UNAM, 2000), [pp. 295-299](https://historicas.unam.mx/publicaciones/publicadigital/libros/374/374_04_14_tigrealica.pdf); web searches for the wording. Not seen: Aldana Rendón, *Rebelión agraria de Manuel Lozada: 1873* (1983); Meyer, *La tierra de Manuel Lozada* (it uses telegrams printed in *El Federalista*); the *Diario Oficial* and the newspapers of July 1873; the ministry's *Memoria* of 1873.

## What was checked

The two passages were copied from the images by one AI agent and again by another that had neither the key nor the first copy ([transcription_second.txt](transcription_second.txt)). A third compared both with the images. All 37 numbers agree. The key telegrams were copied once and compared with the images by a second agent.

## Transcription doubts

- 41 in *Ceballos* (11730 p. 14) - read: 41; the second copyist thought 47 or 11 possible; on an enlargement it is 41; 47 and 11 give g and u, not l; checked: image, decode, independent transcription.
- 24 26 in *sierra* (11730 p. 14) - read: 24 26; both plain, though the word wants two numbers for r; checked: image, decode, independent transcription.

Both stand in the two words already counted as holes, so the count from certain signs alone is the same: 6 of 8.

## Remaining gaps

- **Ceballos (5 July)** - blocker: needs-physical-access; one l is missing on the sheet received in Mexico. Corona's own draft, if his Guadalajara files survive, would show whether he wrote two.
- **sierra (5 July)** - blocker: needs-physical-access; two numbers are wrong on the same sheet. The same draft would settle it.

Neither leaves the sense in doubt.

## Escalation

- [x] siblings: every page of 10903, 10904, 10905, 11724, 11725 and 11730 looked at. Nine other sheets use this key; all were read at the time. The Ceballos telegrams in 11724 p. 190 and 11725 pp. 169-170 use another key and were also read at the time.
- [x] clear-pages: no decipherment of the two in 11730.
- [x] known-keys: Corona's cipher of 1871-72 ([corona1871](../corona1871/NOTES.md)) is a different table: its consonants run forwards from 16 = b.
- [x] print: the works listed above.
- [x] key-rebuild: from the nine telegrams read at the time.
- [x] retry: both mended words looked at again on enlargements.

## Credit

Andrew Beling, with AI agents. [corona1871](../corona1871/NOTES.md) first worked on Corona's cipher telegrams in this archive.
