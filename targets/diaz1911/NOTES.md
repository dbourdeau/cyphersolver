# diaz1911: President Porfirio Díaz, Mexico City, to General Juan A. Hernández, Chihuahua, 3 January 1911

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/59, PDF p. 2. Not a catalogue entry. The scan is linked, not copied.

**Read.** 34 of 35 cipher words are sure (97.1 %).

[Reading](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_59.pdf#page=2))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Telegram no. 254, PDF p. 2 | 225 | 35 | 34 | 1 | 0 |

A word is *sure* when every letter comes from the key as written.

## The sheet
A "Mensaje oficial" form of Telégrafos Federales, written in ink by the receiving clerk at Chihuahua. All the text is in cipher except the word *dichos* in the middle and the last sentence. **No letters or words are written over or under the numbers.** The back (PDF p. 3) has a note in red of 4 January 1911 that answers the telegram in clear; it is not a translation.

## Key
A units table of three rows. The tens figure names the row and the units figure the letter, in alphabetical order with ch, ll, ñ and rr:

| tens | units 1 2 3 4 5 6 7 8 9 0 |
|---|---|
| 2, 6, 7 | a b c ch d e f g h i |
| 3, 8, 9 | j k l ll m n ñ o p q |
| 1, 4, 5 | r rr s t u v x x y z |

Full list in [key.tsv](key.tsv). Notes on some sheets of the same volumes call it "clave 1". It is of the same family as the War Ministry tables of 1878-1879 in trevino1879, mierteran1879 and diezgutierrez1878b, with the units in plain order.

Bernardo Montalvo found it on 22 Dec 2026 with a search over three-row alphabetical tables, scored with Spanish letter sequences, on this telegram alone. The Zenodo record of that day gives the third row as r rr s t u v x y z on units 1-9; units 8 and 9 are corrected and unit 0 is added here (see Test). This telegram uses only one of these cells, once: 40 in line 12, which had no letter in the first version and now gives z. That word is a slip on the form (see Transcription doubts), so the other 34 words are the same under both.

## Test
Three other telegrams of the same correspondence carry the letters of the receiving office written over the numbers: XI/481.5/60 part 1, PDF p. 361; 60 part 3, PDF p. 92; 61 part 1, PDF p. 26. They were transcribed after the key had been found. Of the 61 numbers of the key that occur there with a clear period letter, 60 have the same letter. The one that differs is 50, written *s* twice and *z* once by the office, where the table has z. Details in [verification/WITNESS.txt](verification/WITNESS.txt) and in the status column of key.tsv. This is a comparison with an existing decipherment of other telegrams, not a held-out test on this one.

## Transcription doubts
- 43 (line 5, the group before 54) - read: 43, the first figure written over another; checked: image, decode; it gives the s of *trasmitidas*
- 40 78 (line 12) - read: 40 78, both clear on the enlarged scan; checked: image, decode; they give *convzgne*, the sense wants 70 76 (*conviene*); a slip of the cipher clerk or of the telegraph, left as written

## Limits
- The groups were read from the scan and compared with it by AI models. No person has checked the transcription or the reading.
- The message of General Hernández "of today" that Díaz acknowledges was not looked for.

## Remaining gaps
- conviene (two letters) - blocker: no-key-material; the figures on the form do not give the letters

## Escalation
- [x] siblings - the same table reads the other cipher telegrams of Díaz and the War Ministry to Hernández of December 1910 to February 1911 in XI/481.5/60, 61 and 62 (about thirty, in the Zenodo record and its next version); they are not part of this folder
- [x] clear-pages - pp. 1-160 of the volume were looked through for a draft or translation; none found. The note on p. 3 answers the order in clear
- [x] known-keys - same family as trevino1879 and mierteran1879; no key in the repository is the same
- [x] print - no printed copy found in the works named under Prior work
- [x] key-rebuild - the table is regular and complete
- [n/a] retry - only one word is open and both figures are on the form

## Prior work
Not found on 23 Dec 2026 in this repository as cloned that day (every targets/*/profile.json and catalogue.json searched for the shelfmark) or in its issues and pull requests through #3261 (copy of 22 Dec), in the online catalogue records of CEHM-Carso, or by keyword in the OCR text of a short list of printed works (the Libro Rojo on Columbus, Barragán's Historia del Ejército y de la Revolución Constitucionalista, Matute, Ulloa). Not checked: DECODE and Cryptiana live, HCPortal, Isidro Fabela's Documentos históricos de la Revolución Mexicana, R. Narváez's articles and book on Mexican keys. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegram, transcription, key and reading, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25546103, CC BY 4.0.
