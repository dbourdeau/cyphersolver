# garcia1873: G. García, Governor of Zacatecas, to the Minister of War, 2 January 1873, in his own cipher

Status: read (Andrew Beling, with AI agents, 26 Dec 2026), under the repository's floor for short texts. **4 of 5 cipher words straight from the key, 1 hole** (80% by the strict count; the floor allows a text of fewer than 40 cipher words to be "read" with at most 2 holes). The fifth word, *fuerza*, has a wrong last number. The key comes from a telegram of the same governor that the ministry deciphered at the time. No person has checked the images.

The same message, put into another cipher by the ministry, is in **[rocha1873](../rocha1873/NOTES.md)**: one folder per key.

[Reading](reading_garcia.md) · [English](translation_garcia.md) · [key](key_garcia.tsv) · [the key telegram, word by word](key_telegram_garcia.tsv) · [word by word](words.tsv)

> There is a conspiracy. Send me some troops.

(*Se conspira. Mandeme alguna fuerza.*)

## This is the key of garciaguerra1871

The key was first found by Brice Dudout (dudout), from the ciphertext alone, in [garciaguerra1871](../garciaguerra1871/NOTES.md), where it is marked "proposed, not validated" and the folder stands at "decoded, not read" after a failed held-out test. Here it is rebuilt independently from a telegram with the ministry's own clear copy, and it agrees with his (below).

We have not merged this telegram into that folder. The repository's rule is one folder for each key, not one key for each folder, and garciaguerra1871 is his ciphertext-only break with his own test and status. Joining a reading from a different method, and changing his key (16) and his status, would be decisions for him and the maintainers. The two folders link to each other.

## The document

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Operaciones Militares, on Memórica México. Memórica serves these files as open PDFs, with no account and no order. Its record for the files (seen for 10908 and 11730) gives the licence "Uso educativo no comercial", and the site's terms and conditions (last updated 30 May 2024) say that each resource carries the licence its contributor set, that the source must be cited, that the resources may not be used for commercial purposes unless stated otherwise, nor for political and electoral purposes, and that browsing the site implies accepting the terms. Nothing was signed, registered or clicked to agree. The scans are linked here, not copied. Not in the catalogue.

| version | page | numbers | cipher words | straight from the key |
|---|---|---|---|---|
| García's telegram as received in Mexico City on 2 January 1873, 6:50 in the evening, in his own cipher | [XI/481.4/10908, PDF p. 3](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=3) | 29 | 5 | 4 |

**Who read it before us.** Benítez, the ministry's chief clerk (*oficial mayor*), on 2 January: he deciphered it and put it into Rocha's cipher for the minister, who was at Veracruz (see [rocha1873](../rocha1873/NOTES.md)). The minister answered on the 5th. Neither wrote the clear text down in this file; its summary says only that the governor "pone en cifras" a message ([p. 2](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=2)).

## How the cipher works

One number for one letter, with a second number for a few; we found no order in it. `74 18 95 32 12 74 12` = m-a-n-d-e-m-e.

## Where the key comes from

The key does not use the telegram of 1873. `derive_key.py` builds [key_garcia.tsv](key_garcia.tsv) from García's telegram of 24 January 1871 ([10844 p. 58](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=58)) with the ministry's clear copy ([p. 57](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=57), headed "Del Gobernador de Zacatecas"), [key_telegram_garcia.tsv](key_telegram_garcia.tsv). It says that García de la Cadena has shown a certificate that he was living peacefully at Tepic when the amnesty was published. A number gets a letter if at least two occurrences agree and they are more than half.

It settles every number of the first four words, and 16 = f, 39 = u, 12 = e and 47 = r of the fifth.

- **45 = g** has two votes: *Gefe*, and the initial G of "García Cadena", where the cipher has `45 25` and the clear copy has the full name. That alignment is ours. 45 is used in *alguna*.
- **91 = z** is not from a clear text of the time: it is taken from *Zacatecas* in the telegram of 6 June 1871, read with Brice Dudout's ciphertext-only key in garciaguerra1871. It falls in *fuerza*, which is a hole anyway.

## The word *fuerza*

The key gives *fuerz* and then 10, a number that occurs nowhere else in his telegrams that we have. *a* is 18. We suppose 18 was misread or missent as 10. The ministry's version in Rocha's cipher has *fuerza* as one code number ([rocha1873](../rocha1873/NOTES.md)), and the minister's answer of 5 January is about troops: organise "la fuerza de su estado" and you will have help from the federation in time ([10908 p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=5), clear). We take *fuerza* as certain in sense but count it as a hole.

## What this means for garciaguerra1871

The clear copy of January 1871 tests the key of that folder from outside. Sixteen numbers are settled here and also have a value there. Fifteen are the same. The other is **16**, which that folder has as *a* "by hand" and which is *f* here three times (*certificado*, *gefe*, *pacífico*). With 16 = f its doubtful word *aeacientes* becomes *feacientes*, that is *fehacientes*, the reading it already proposed. In the telegram of Donato Guerra 16 stands once more, where *a* is wanted in *insurreccionada*; there it would be a slip for 18.

Numbers that occur only once here get no value, but they can be compared:

- 92 = h and 44 = y agree with that folder.
- **75** stands in *cuando* where o is wanted; that folder has 75 = b (from *caballería*).
- **76** stands in *publicó* as b; that folder has 76 = v (from *suvlevó*). With 76 = b Guerra's word would read *sublebó*, the same sound.
- 28 = p and 71 = o are not in that folder.

Three settled numbers here are not in that folder: 52 = o, 74 = m and 93 = v. The held-out test that failed there is not repaired by this, but the key no longer rests on it alone.

## Could it be an accident?

[control.py](control.py) deals the values out at random to the same numbers 5,000 times and scores the result for Spanish words. No random key does as well as the real one. `docs/_validate.py` calls the text too short to test. The version in Rocha's cipher, decoded with a key from another telegram, gives the same four words ([rocha1873](../rocha1873/NOTES.md)).

## What was happening

**The sender.** The file calls him the Governor of Zacatecas. "G. García" signs both as governor in January 1871 and in January 1873. He is Gabriel García Elías in a series on the governors of Zacatecas in *El Siglo de Torreón*, of which we saw only search extracts.

**The alarm.** He does not say who was conspiring. A letter he signed on the same day gives one worry: the political chief at Sánchez Román had reported on 29 December that the village of Apozol, in Jalisco, had risen, and that at "Alqueztan" sixty-odd men were in arms "á favor de Lozada", close to the border of his state ([10905 p. 52](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=52)). Mejía answered that on 10 January: the governor must keep the disturbers out ([p. 53](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=53)). That the two messages are about the same danger is our inference. Manuel Lozada of Tepic marched on Guadalajara later in the month; see [corona1873](../corona1873/NOTES.md).

**The answer.** From Veracruz on 5 January Mejía acknowledged "el telegrama de V. en cifra" and told García to organise the force of his state; he would have the help of the federation in due time ([10908 p. 5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=5)); Benítez passed it on the same day ([p. 6](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10908.pdf#page=6)). That answer sent no troops; whether any were sent later we have not seen.

**Why the minister was at Veracruz.** The railway from Mexico City to Veracruz was opened by President Lerdo on 1 January 1873, and Mejía's telegrams of the next days come from Veracruz and Orizaba, on that line ([10905 p. 43](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=43), [p. 50](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10905.pdf#page=50)). That he travelled for the opening is our inference.

## Is it in print?

We found no printed text. Web searches for the wording, the governor and a conspiracy at Zacatecas in January 1873 gave nothing. The newspapers of Zacatecas and the ministry's *Memoria* of 1873 were not seen.

## What was checked

The telegram was copied by one AI agent and again by another that had neither key nor first copy ([transcription_second.txt](transcription_second.txt)). A third compared them with the image. All numbers agree. An AI agent of ours that had not built the folder reviewed it and re-made its enlargements from the PDFs. The AI agents were Claude models made by Anthropic: Claude Opus 5.6 for the transcriptions, the key, the reading and the first version of this folder (26 Dec 2026), and Claude Opus 5.5 for the changes made after an internal review the same day. The copyists are of the same model family, so the second copy is independent in what it was given, not in model.

## Transcription doubts

- 12 in the last line, the e of *fuerza* (10908 p. 3) - read: 12; written over another figure, 13 or 18 possible below it; checked: image, decode, independent transcription.
- 10, the last number (10908 p. 3) - read: 10; plain on the sheet, though 18 is wanted; checked: image, decode, independent transcription.

Both stand in the word already counted as a hole, so the count from certain signs alone is the same: 4 of 5.

## Remaining gaps

- **10 at the end of *fuerza*** - blocker: needs-physical-access; it is plain on the sheet received in Mexico City. A draft or copy kept at Zacatecas might show whether the governor wrote 18. Searched: every page of AHSEDENA 10908, 10844 and 11019. Not searched: we consulted no catalogue of the Archivo Histórico del Estado de Zacatecas and looked for no Zacatecas collection on Memórica, so we do not know whether the governor's outgoing telegrams of 1873 survive. Even such a draft would leave the word a hole in the strict count, as at Guadalajara for corona1873; it would show only where the slip was made.

## Escalation

- [x] siblings: all pages of 10908, 10844 and 11019 looked at.
- [x] clear-pages: no clear text of this telegram in 10908; the summary on p. 2 does not give it.
- [x] known-keys: García's is the key of garciaguerra1871. [corona1871](../corona1871/NOTES.md), [corona1873](../corona1873/NOTES.md) and [rocha1873](../rocha1873/NOTES.md) are other tables.
- [x] print: web searches only; see above.
- [x] key-rebuild: rebuilt from a clear text of the time.
- [x] retry: the last number looked at again on an enlargement.

## Credit

Andrew Beling, with AI agents. García's key was first found by Brice Dudout (dudout) in [garciaguerra1871](../garciaguerra1871/NOTES.md); 91 = z is taken from there. The key rests on the Ministry of War's clear copy of García's telegram of 24 January 1871 (10844 p. 57).
