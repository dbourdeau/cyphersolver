# caracas1915: Colonel Ramón Caracas, Orizaba, and General Cándido Aguilar, Veracruz, 31 January 1915

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/316, vol. I, PDF p. 60 and 78. Not catalogue entries. The scans are linked, not copied.

**Read.** 11 of 11 cipher words are sure (100 %). The key was found from the numbers alone. **P. 60 also carries a decipherment of the time**: the office that received it wrote the letters over the numbers, and they agree with the key. P. 78, its answer, has no letters. (Until 24 Dec 2026 this line counted 10 words; *de* in "lista de complicados" had been left out.)

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Caracas to Aguilar, PDF p. 60: [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=60) | 40 | 7 | 7 | 0 | 0 |
| Aguilar to Caracas, PDF p. 78: [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=78) | 30 | 4 | 4 | 0 | 0 |

A word is *sure* when every letter comes from the key as written. Both texts have fewer than 40 cipher words.

## Key
Four runs of the alphabet a to z over the numbers 1-26, 27-52, 53-78 and 79-100, starting at 1 = m, 27 = i, 53 = v. **No group of the row 79-100 occurs in either telegram, so its starting letter is not known.** Full list in [key.tsv](key.tsv). It is the same table as in aguilar1915b, with other starting letters.

Bernardo Montalvo found it on 22 Dec 2026 with a search over the starting letters, and published p. 60 without saying that it carries letters; the maintainers pointed them out in issue #3265.

## Test
The letters over the numbers of p. 60, copied from the image, are those of the table wherever they can be read. P. 78 has 5 numbers that do not occur on p. 60 (14, 16, 27, 33, 58); the table gives them the letters that complete *Orizaba*. Details in [verification/WITNESS.txt](verification/WITNESS.txt).

## Transcription doubts
- 75 (p. 60, end of the line) - read: 75; the letter over it is an R written over another letter; checked: image, decode; it gives the r of *Rivas*
- p. 78, line 1, before 45 - read: a group overtyped, not counted; checked: image, decode; *lista* is complete without it

## Limits
- The groups were read from the scan and compared with it by AI models. On 24 Dec 2026 the author compared the numbers of both sheets (40 and 30) with the scans, from a list of them (not a blind reading), and found no difference. No person has checked the reading or the copy of the letters of p. 60.
- The message of the day before that Caracas answers was not found in the pages opened.
- The initials "J D L A" before the signature on p. 60 are taken as *Jefe de las Armas*, the title that p. 78 gives Caracas.

## Remaining gaps
- none

## Escalation
- [x] siblings - no other telegram with these starting letters in the Zenodo record
- [x] clear-pages - p. 60 has the letters; p. 78 is the answer
- [x] known-keys - same table as aguilar1915 and aguilar1915b, other starting letters
- [x] print - no printed copy looked for beyond Prior work
- [x] key-rebuild - three rows are fixed; the fourth is not attested
- [n/a] retry - nothing is open

## Prior work
Searched on 24 Dec 2026: the shelfmark in every targets/*/profile.json of this repository and its open pull requests; nothing on these telegrams besides issue #3265. Not checked: DECODE and Cryptiana live, HCPortal, Isidro Fabela's Documentos históricos de la Revolución Mexicana, R. Narváez's articles and book on Mexican keys. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3265: found the telegrams, transcription, key and reading, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25546103, CC BY 4.0. The maintainers noticed the letters on p. 60.
