# garcia1873: G. García, Governor of Zacatecas, to the Minister of War, 2 January 1873, in two ciphers

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 4 of 5 cipher words come straight from the key in each of the two versions. The fifth, *fuerza*, has a wrong last number in one and is an unlisted code number in the other. Both keys come from telegrams that the ministry deciphered at the time. No person has checked the images.

[Reading, García's cipher](reading_garcia.md) · [English](translation_garcia.md) · [Reading, Rocha's cipher](reading_rocha.md) · [English](translation_rocha.md) · [García's key](key_garcia.tsv) · [Rocha's key](key_rocha.tsv) · [word by word](words.tsv)

> There is a conspiracy. Send me some troops.

(*Se conspira. Mandeme alguna fuerza.*)

**This is the key of [garciaguerra1871](../garciaguerra1871/NOTES.md)**, found there from the ciphertext and marked "proposed, not validated". A telegram of the same governor with the ministry's own clear copy now confirms it; see below. That folder is not changed here.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, on Memórica México. The scans are linked, not copied. Not in the catalogue.

| version | page | numbers | words | straight from the key |
|---|---|---|---|---|
| García's telegram as received in Mexico City on 2 January 1873, 6:50 in the evening, in his own cipher | [XI/481.4/10908, PDF p. 3](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=3) | 29 | 5 | 4 |
| The same text as the ministry sent it on in Rocha's cipher, received at Veracruz on 3 January, 11:56 | [XI/481.4/10908, PDF p. 4](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=4) (draft on p. 3, same numbers) | 23 | 5 | 4 |

**How one text came to be in two ciphers.** The minister, Ignacio Mejía, was at Veracruz. Benítez, the ministry's chief clerk (*oficial mayor*), wrote under García's telegram: "El Gobernador de Zacatecas en su clave que no llevó V. y que yo traduzco á la de Rocha dice", and then the numbers. The minister had left García's cipher behind but had the one used with General Rocha, so Benítez deciphered and enciphered again.

**Who read it before us.** Benítez on 2 January, and the minister, who answered on the 5th. Neither wrote the clear text down in this file; its summary says only that the governor "pone en cifras" a message ([p. 2](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=2)).

## How the ciphers work

**García's.** One number for one letter, with a second number for a few; we found no order in it. `74 18 95 32 12 74 12` = m-a-n-d-e-m-e.

**Rocha's.** Letters are numbers below 30, one each, running roughly backwards through the alphabet (6 u, 8 s, 9 r, 10 o, 12 p ... 26 e, 28 a), and larger numbers are whole words, nearly in alphabetical order. The text opens with 253, *se*. `16 28 14 24 26 16 26` = m-a-n-d-e-m-e.

The two versions check each other. Decoded with two unrelated keys they give the same four words.

## Where the keys come from

Neither key uses the telegram of 1873. `derive_key.py` builds both from telegrams with a clear text of the time. A number gets a letter if at least two occurrences agree and they are more than half.

- **García's key**, [key_telegram_garcia.tsv](key_telegram_garcia.tsv): his telegram of 24 January 1871 ([10844 p. 58](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=58)) with the ministry's clear copy ([p. 57](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=57), headed "Del Gobernador de Zacatecas"). It says that García de la Cadena has shown a certificate that he was living peacefully at Tepic when the amnesty was published. It settles every number of the first four words, and 16 = f, 39 = u, 12 = e and 47 = r of the fifth. 91 = z is not in it: we take that from *Zacatecas* in the telegram of 6 June 1871 read in garciaguerra1871.
- **Rocha's key**, [key_telegram_rocha.tsv](key_telegram_rocha.tsv): General Sóstenes Rocha's telegram from Zacatecas, 28 March 1874 ([11019 pp. 3-4](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11019.pdf#page=3)), with the clear copy on [p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11019.pdf#page=5). It is fourteen months later but plainly the same table: it opens with the same 253, over which a clerk has written "se". It settles every letter of the three middle words.

Both were read at the time. They are here as key material, not as new readings.

## The word *fuerza*

- In García's version the key gives *fuerz* and then 10, a number that occurs nowhere else in his telegrams that we have. *a* is 18. We suppose 18 was misread or missent as 10.
- In the ministry's version the word is the single number 121. The word list is nearly alphabetical (109 *ejército*, 148 *la*, 150 *los*, 174 *manera*), so 121 should be a word between *ejército* and *la*. *Fuerza* fits. No other telegram we have uses 121.
- The minister's answer of 5 January is about troops: organise "la fuerza de su estado" and you will have help from the federation in time ([10908 p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=5), clear).

We take *fuerza* as certain in sense, but count it as a hole in both versions: one sign is wrong in the first, and in the second the value comes only from this text.

## What this means for garciaguerra1871

The clear copy of January 1871 tests the key of that folder from outside. Sixteen numbers are settled here and also have a value there. Fifteen are the same. The other is **16**, which that folder has as *a* "by hand" and which is *f* here three times (*certificado*, *gefe*, *pacífico*).

With 16 = f its doubtful word *aeacientes* becomes *feacientes*, that is *fehacientes*, the reading it already proposed. In the telegram of Donato Guerra 16 stands once more, where *a* is wanted in *insurreccionada*; there it would be a slip for 18. 74 = m is new. The held-out test that failed there is not repaired by this, but the key no longer rests on it.

## Could it be an accident?

[control.py](control.py) deals the values out at random to the same numbers 5,000 times and scores the result for Spanish words. In neither version does one random key do as well as the real one. `docs/_validate.py` calls García's text too short to test.

## What was happening

**The sender.** The file calls him the Governor of Zacatecas. "G. García" signs both as governor in January 1871 and in January 1873. He is Gabriel García Elías in a series on the governors of Zacatecas in *El Siglo de Torreón*, of which we saw only search extracts.

**The alarm.** He does not say who was conspiring. A letter he signed on the same day gives one worry: the political chief at Sánchez Román had reported on 29 December that the village of Apozol, in Jalisco, had risen, and that at "Alqueztan" sixty-odd men were in arms "á favor de Lozada", close to the border of his state ([10905 p. 52](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=52)). Mejía answered that on 10 January: the governor must keep the disturbers out ([p. 53](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=53)). That the two messages are about the same danger is our inference. Manuel Lozada of Tepic marched on Guadalajara later in the month; see [corona1873](../corona1873/NOTES.md).

**The answer.** Mejía sent no troops. From Veracruz on 5 January he acknowledged "el telegrama de V. en cifra" and told García to organise his own force ([10908 p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=5)); Benítez passed it on the same day ([p. 6](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=6)).

**Why the minister was at Veracruz.** The railway from Mexico City to Veracruz was opened by President Lerdo on 1 January 1873, and Mejía's telegrams of the next days come from Veracruz and Orizaba, on that line ([10905 p. 43](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=43), [p. 50](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=50)). That he travelled for the opening is our inference.

## Is it in print?

We found no printed text. Web searches for the wording, the governor and a conspiracy at Zacatecas in January 1873 gave nothing. The newspapers of Zacatecas and the ministry's *Memoria* of 1873 were not seen.

## What was checked

Both versions were copied by one AI agent and García's telegram and the draft again by another that had neither key nor first copy ([transcription_second.txt](transcription_second.txt)). A third compared them with the images, with the copy received at Veracruz as well. All numbers agree.

## Transcription doubts

- 12 in the last line of García's telegram, the e of *fuerza* (10908 p. 3) - read: 12; written over another figure, 13 or 18 possible below it; checked: image, decode, independent transcription.
- 10, the last number (10908 p. 3) - read: 10; plain on the sheet, though 18 is wanted; checked: image, decode, independent transcription.

Both stand in the word already counted as a hole, so the count from certain signs alone is the same: 4 of 5.

## Remaining gaps

- **10 in García's version** - blocker: needs-physical-access; it is plain on the sheet received in Mexico City. The governor's draft at Zacatecas would show whether he wrote 18.
- **121 in the ministry's version** - blocker: no-key-material; the word list of Rocha's cipher, or another telegram that uses 121, would fix it. We looked through every page of 10908 and 11019 and found none.

## Escalation

- [x] siblings: all pages of 10908, 10844 and 11019 looked at.
- [x] clear-pages: no clear text of this telegram in 10908; the summary on p. 2 does not give it.
- [x] known-keys: García's is the key of garciaguerra1871. [corona1871](../corona1871/NOTES.md) and [corona1873](../corona1873/NOTES.md) are other tables.
- [x] print: web searches only; see above.
- [x] key-rebuild: both keys rebuilt from clear texts of the time.
- [x] retry: the last number looked at again on an enlargement; 121 bracketed by the alphabetical word list.

## Credit

Andrew Beling, with AI agents. García's key was first found by dudout (Brice Dudout) in [garciaguerra1871](../garciaguerra1871/NOTES.md); 91 = z is taken from there.
