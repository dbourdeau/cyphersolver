# martinez1918b: General Eugenio Martínez to Colonel J. Gonzalo Escobar, two telegrams, 5 and 6 June 1918

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/77, part 1. Not catalogue entries. The scans are linked, not copied.

**Read.** 40 of 40 cipher words are sure (100.0 %), in two telegrams with one key. Each telegram passes the bar by itself.

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 5 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Col. J. Gonzalo Escobar, Parral, no. 1236, XI/481.5/77, part 1, PDF p. 144 | 124 | 24 | 24 | 0 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=144) |
| t2 | 6 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Col. J. Gonzalo Escobar, Parral, no. 1652, XI/481.5/77, part 1, PDF p. 153 | 76 | 16 | 16 | 0 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=153) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. Words are counted as sent; abbreviations (*gral*, *corl*, *cornl*) count as words. Both telegrams have fewer than 40 cipher words, and neither has a hole.

## The sheets
**t1.** Typed, with a typed signature; office notes and strokes in pencil. The sheet does not name the key. The upper edge is torn. Groups struck out by the typist in runs 1 and 8 are not counted. No letters over or under the numbers.

**t2.** Typed, with a typed signature; office notes and strokes in pencil. The sheet does not name the key. Marked "MUY URGENTE". A group struck out by the typist in the last run is not counted. No letters over or under the numbers.

## Key
Four runs of the alphabet a to z, k and w included, over the numbers 1 to 100 (00 = 100). Full list in [key.tsv](key.tsv).

| Numbers | Letters |
|---|---|
| 01-26 | stuvwxyzabcdefghijklmnopqr |
| 27-52 | zabcdefghijklmnopqrstuvwxy |
| 53-78 | not determined: not used in these telegrams |
| 79-00 | not determined: not used in these telegrams |

The telegrams use only the numbers 01 to 52, so the first two rows are fixed and the others are not known. The sheets do not name the key.

Martínez used another key with each of the officers of the same operation: O, K with Colonel Rodríguez (martinez1918) and W, P, O with Generals Muñoz and González (martinez1918c).

## How it was found
Bernardo Montalvo searched for the starting letters of the rows on each telegram, scoring the output with Spanish letter sequences. The telegrams were found to share the same letters, and are together here for that reason.

## Test
- All 676 keys for the two rows in use were tried on each telegram alone. S, Z is the best for both: t1 -2.670, t2 -2.228.
- Score of the two with the key: -2.494. Second best key: S, T, -5.242. Best of 2000 shuffled keys: -6.565. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- **A third telegram, not in this folder.** The long message to Escobar of 5 June, no. 1246 (PDF pp. 141 and 142, 814 groups), is in the same key and scores -2.209. It stays out because 156 of its 165 cipher words are sure (94.5 %), just below the bar: nine words have a letter wrong or missing on the sheet.
- **The press.** *El Pueblo* (Mexico City), 13 June 1918, p. 4, in a letter from Camargo of 8 June, says that Villa held Valle de Zaragoza and that the forces of General Alfredo Rueda Quijano attacked the place for more than six hours. The issue of 18 June, p. 4, also from Camargo, says that the forces of General Ernesto García, which had left Parral to join Rueda Quijano, came near to catching Villa there. The key gives General Ernesto García in t1, who was to take command at Parral. The paper does not print the telegrams. It was read after the decipherment (Hemeroteca Nacional Digital de México, pages 558a33037d1ed64f168e8abe and 558a33037d1ed64f168e9004).
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 03 (seventh run, group 1) - read: 03, faint; checked: image, second reading, decode; it gives the u of *un*
- t1: 11 (seventh run, group 3) - read: 11, the second figure typed over, could be 14; checked: image, second reading, decode; it gives the c of *cornl*
- t1: 17 (eighth run, group 15) - read: 17, corrected in pen; checked: image, second reading, decode; it gives the i of *guarnicion*
- t1: *cornl* (seventh run) - read: as on the sheet; checked: image, second reading, decode; an abbreviation of *coronel*, like *corl* in the fourth run
- t2: 03 (fourth run, group 13) - read: 03, the second figure typed over; checked: image, second reading, decode; it gives the u of *ataque*

**Sure words that rest on a doubtful number.** Four of the 40 sure words hold a number listed above that is faint, typed over or corrected in pen: *un*, *cornl* and *guarnicion* in t1, *ataque* in t2. The two copies agree on them, but the readers could guess the word, so we cannot rule out that the word helped to choose the figure. Without them the count is 21 of 24 in t1 and 15 of 16 in t2, 36 of 40 together (90.0 %). They are weak evidence for the key by themselves.

## Limits
- An AI model read the groups from the scans for the Zenodo record. On 27 Dec 2026 a model of the same family copied the 200 groups again from the scans without opening that transcription. It differed in none. It also copied, or marked as overtyped, two groups struck out by the typist (t1, eighth run; t2, last run) that the transcription leaves out; seen again on the scan, both are cancelled. That second reader had already seen the Spanish text of the telegrams, so it was not fully blind, and two models of one family can share an error. No person has checked the transcriptions or the readings. In the review of PR #4803 (28 Dec 2026) an AI agent compared all 124 numbers of t1 (PDF p. 144) with the scan and found no difference; it had the transcription beside it.
- The sheets are the sender's office copies. No sheet has a decipherment and none was found for them.
- The rows of the key marked "?" have no number in these telegrams.
- The persons and places are as the texts give them, and were not looked up beyond the newspaper named under Test.

## Remaining gaps
- the rows 53-78 and 79-00 - blocker: no-key-material; no number of these rows in the two telegrams

## Escalation
- [x] siblings - two more telegrams of the Zenodo record are in this key: PDF pp. 141 and 142 (5 June 1918, 156 of 165 words) and p. 204 (15 September 1918, 38 groups, read in part). Both are below the bar
- [x] clear-pages - PDF pp. 136 to 161 were looked through for a clear copy; none found
- [x] known-keys - the starting letters S, Z are in no other key of the Zenodo record
- [ ] print - printed works were searched in part (see Prior work)
- [ ] key-rebuild - two rows only
- [n/a] retry - nothing is open in the two telegrams

## Prior work
Searched on 27 Dec 2026 in this repository: the shelfmark XI/481.5/77 and the names in targets/, research/ and catalogue.json; nothing found (martinez1923 is another matter of the same general, five years later, in another cipher). Searched again on 28 Dec 2026 on main: murguia1917 t17 to t19 are now there, from the same file but from other pages; none of the telegrams of this folder was found. Not checked: DECODE and Cryptiana live, HCPortal, www.ww1ciphers.com. Print: the names Rueda Quijano and Elpidio Rodríguez, Valle de Zaragoza and the date were searched by program in texts downloaded on 25 and 26 Dec 2026: Barragán, Historia del Ejército y de la Revolución Constitucionalista (vols. I to III), Valadés on Murguía (1935, in the INEHRM reprint of 2007), Loyo's thesis on Amaro, FRUS and the OCR of some pages of El Pueblo. Only the two newspaper letters named under Test in NOTES.md were found, and they do not print the telegrams. Fabela's Documentos históricos and Narváez's book of 2019 were not searched for these. This does not show that they are unpublished. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25595075, CC BY 4.0.
