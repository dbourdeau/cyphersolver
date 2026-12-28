# martinez1918: General Eugenio Martínez to Colonel Elpidio Rodríguez, three telegrams, 4 and 5 June 1918

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/77, part 1. Not catalogue entries. The scans are linked, not copied.

**Read.** 123 of 129 cipher words are sure (95.3 %), in three telegrams with one key. Each telegram passes the bar by itself.

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 4 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Col. Elpidio Rodríguez, Santa Rosalía, no. 1209, XI/481.5/77, part 1, PDF p. 139 | 135 | 23 | 21 | 2 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=139) |
| t2 | 5 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Col. Elpidio Rodríguez, La Boquilla, via Camargo, no. 1647, XI/481.5/77, part 1, PDF p. 143 | 439 | 89 | 86 | 3 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=143) |
| t3 | 5 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Col. Elpidio Rodríguez, La Boquilla, via Camargo, no. 1227, XI/481.5/77, part 1, PDF p. 147 | 85 | 17 | 16 | 1 | [reading](texts/t3_reading.md), [English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=147) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. Words are counted as sent, with the spelling of the sender; abbreviations (*gral*, *corl*) count as words. t1 and t3 have fewer than 40 cipher words, with two holes and one, so the short-text floor of the README is used for them.

## The sheets
**t1.** Typed, with a typed signature; office notes and strokes in pencil. The sheet does not name the key. Marked "Urgente" in pencil. Ink blots at the start of several lines. No letters over or under the numbers.

**t2.** Typed, with a typed signature; office notes and strokes in pencil. The sheet does not name the key. Groups struck out by the typist in runs 7, 11, 15 and 24 are not counted. A hole takes a letter or two of the clear text beside the twentieth run. No letters over or under the numbers.

**t3.** Typed, with a typed signature; office notes and strokes in pencil. The sheet does not name the key. A group, 13, is struck out in the first run and is not counted. No letters over or under the numbers.

## Key
Four runs of the alphabet a to z, k and w included, over the numbers 1 to 100 (00 = 100). Full list in [key.tsv](key.tsv).

| Numbers | Letters |
|---|---|
| 01-26 | opqrstuvwxyzabcdefghijklmn |
| 27-52 | klmnopqrstuvwxyzabcdefghij |
| 53-78 | not determined: not used in these telegrams |
| 79-00 | not determined: not used in these telegrams |

The telegrams use only the numbers 01 to 52, so the first two rows are fixed and the others are not known. The sheets do not name the key.

Martínez used another key with each of the officers of the same operation: S, Z with Colonel Escobar (martinez1918b) and W, P, O with Generals Muñoz and González (martinez1918c).

## How it was found
Bernardo Montalvo searched for the starting letters of the rows on each telegram, scoring the output with Spanish letter sequences. The telegrams were found to share the same letters, and are together here for that reason.

## Test
- All 676 keys for the two rows in use were tried on each telegram alone. O, K is the best for each of the three: t1 -2.792, t2 -2.479, t3 -2.261.
- Score of the three with the key: -2.504. Second best key: O, E, -5.311. Best of 2000 shuffled keys: -6.923. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- **The same message in another key.** On 6 June Martínez sent a copy of t2 to General González, in the key of martinez1918c (its t1). The two sheets do not put the same words in cipher, so each can be compared with the other: see [PARALLEL.tsv](../martinez1918c/verification/PARALLEL.tsv).
- **The same rows elsewhere.** The rows O, K are also those of [martinez1917_no673](../martinez1917_no673/NOTES.md), a telegram of Martínez of 29 December 1917 to General Pablo González (XI/481.5/76, part 6, PDF p. 13; PR #4654). The contributor saw it on 28 Dec 2026, after this key was found, and did not use it. So Martínez used the same two rows with two officers, five months apart.
- **A clear telegram of the next day.** PDF p. 149 (folio 134) is a message of Martínez of 6 June, no. 1658, typed all in clear, to Lt. Col. Pablo C. García at Santa Rosalía. It orders "los veinticinco hombres que dejó el Coronel Rodriguez, en la Boquilla" to join him, because the General "que le indiqué" could not arrive in time. The key gives *veinticinco* in t2 and *la boquilla* in t1 and t3.
- **The press.** *El Pueblo* (Mexico City), 13 June 1918, p. 4, in a letter from Camargo of 8 June, says that Villa held Valle de Zaragoza and that the forces of General Alfredo Rueda Quijano attacked the place for more than six hours. The issue of 18 June, p. 4, also from Camargo, says that the forces of General Ernesto García, which had left Parral to join Rueda Quijano, came near to catching Villa there. The key gives Rueda Quijano and Zaragoza in t1 and t2, and García in t2. The paper does not print the telegrams. It was read after the decipherment (Hemeroteca Nacional Digital de México, pages 558a33037d1ed64f168e8abe and 558a33037d1ed64f168e9004).
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 13 (fourth run, group 10) - read: 13, the first figure under an ink blot; checked: image, second reading, decode; it gives the a of *boquilla*
- t1: 05 (third run, group 3) - read: 05, the nought under ink; checked: image, second reading, decode; it gives the s of *resendis*
- t1: 01 (fifth run, group 5) - read: 01, the nought typed over another figure; checked: image on 28 Dec 2026, decode; it gives the o of *llevo*
- t1: 13 (eighth run, group 5) - read: 13, the first figure typed over; checked: image on 28 Dec 2026, decode; it gives the a of *fracaso*
- t1: 05 (eighth run, group 8) - read: 05, the 5 typed over; checked: image, second reading, decode; it gives the s of *fracaso*
- t1: 21 (ninth run, group 7) - read: 21, blotted; checked: image, second reading, decode; it gives the i of *resendis*
- t1: *Coronel Castañeda* and *Teniente Coronel Resendis* - read: as on the sheet; checked: image, second reading, decode; the last group of *castañeda* is 52, clear, which gives z where a (13 or 43) is wanted
- t2: 19 (first run, group 1) - read: 19, the second figure typed over, could be 18; checked: image, second reading, decode; it gives the g of *gral*
- t2: 45 (first run, group 12) - read: 45, the 5 typed over; checked: image, second reading, decode; it gives the c of *francisco*
- t2: 30 (fourth run, group 4) - read: 30, the first figure typed over; checked: image on 28 Dec 2026, decode; it gives the n of *veinticinco*
- t2: 26 (sixth run, group 23) - read: 26, the 6 typed over; checked: image, second reading, decode; it gives the n of *no*
- t2: 13 (seventh run, group 53) - read: 13, the second figure typed over; checked: image on 28 Dec 2026, decode; it gives the a of *garcia*
- t2: 21 (seventh run, group 85) - read: 21, the first figure typed over; checked: image, second reading, decode; it gives the i of *caballeria*
- t2: 16 (ninth run, group 1) - read: 16, the first figure blotted; checked: image, second reading, decode; it gives the d of *dia*
- t2: 20 (tenth run, group 15) - read: 20, a 2 and a 3 typed one over the other, could be 30; the Zenodo record has 30 and the second reading gave 20, which is followed; checked: image, second reading, decode; it gives the h of *dicho*
- t2: 15 (eighteenth run, group 8) - read: 15, the 5 typed over another figure; checked: image, second reading, decode; it gives the c of *garcia*
- t2: *doce* (before the fourth run) - read: "doce dejará Ud."; checked: image, second reading, decode; the sense wants *donde*, and the same message in martinez1918c t1 has "En este lugar dejará Ud."
- t3: 01 (first run, group 8) - read: 01, the nought typed over another figure; checked: image on 28 Dec 2026, decode; it gives the o of *camargo*
- t3: 15 (first run, group 25) - read: 15, a pencil stroke over the first figure, could be 45; checked: image, second reading, decode; both give the c of *con*

**Sure words that rest on a doubtful number.** Fifteen of the 123 sure words hold a number listed above that is typed over, blotted or under ink. The two copies agree on them, except for the 20 of *dicho*, but the readers could guess the word, so we cannot rule out that the word helped to choose the figure. Without these words the count is 108 of 129 (83.7 %):

| | Sure | Without the doubtful numbers | Words left out |
|---|---|---|---|
| t1 | 21 of 23 | 16 of 23 | *resendis* (twice), *boquilla*, *llevo*, *fracaso* |
| t2 | 86 of 89 | 77 of 89 | *gral*, *francisco*, *veinticinco*, *no*, *garcia* (twice), *caballeria*, *dia*, *dicho* |
| t3 | 16 of 17 | 15 of 17 | *camargo* |

They are weak evidence for the key by themselves. Other sheets give most of the words again: *boquilla* and *resendis* are in t3 with clear numbers, and eight of the nine words of t2 (all but *no*) are in martinez1918c t1, in clear or in its own key, with no doubtful number. *Con* in t3 is not counted here, because 15 and 45 are both c.

## Limits
- An AI model read the groups from the scans for the Zenodo record. On 27 Dec 2026 a model of the same family copied the 659 groups again from the scans without opening that transcription. It differed in one: t2, tenth run, group 15, where two figures are typed one over the other (20 for 30); 20 was followed, and it completes *dicho*. That second reader had already seen the Spanish text of the telegrams, so it was not fully blind, and two models of one family can share an error. No person has checked the transcriptions or the readings. In the review of PR #4803 (28 Dec 2026) an AI agent compared all 439 numbers of t2 (PDF p. 143) with the scan and found no difference; it had the transcription beside it.
- The sheets are the sender's office copies. No sheet has a decipherment and none was found for them.
- The rows of the key marked "?" have no number in these telegrams.
- The persons and places are as the texts give them, and were not looked up beyond the newspaper named under Test.

## Remaining gaps
- Castañeda, trescientos (t1); González, enemigo, cuatro (t2); Tte. (t3) - blocker: no-key-material; one letter each; the figures are clear on the sheets and do not give the word
- the rows 53-78 and 79-00 - blocker: no-key-material; no number of these rows in the three telegrams

## Escalation
- [x] siblings - no other telegram of the Zenodo record is in this key; martinez1917_no673 has the same two rows
- [x] clear-pages - PDF pp. 131 to 155 were looked through for a clear copy; only the clear telegram of p. 149 was found
- [x] known-keys - the starting letters O, K are in no other key of the Zenodo record
- [ ] print - printed works were searched in part (see Prior work)
- [ ] key-rebuild - two rows only
- [n/a] retry - the figures of the open places are clear on the sheets

## Prior work
Searched on 27 Dec 2026 in this repository: the shelfmark XI/481.5/77 and the names in targets/, research/ and catalogue.json; nothing found (martinez1923 is another matter of the same general, five years later, in another cipher). Searched again on 28 Dec 2026 on main: murguia1917 t17 to t19 are now there, from the same file but from other pages; none of the telegrams of this folder was found. Not checked: DECODE and Cryptiana live, HCPortal, www.ww1ciphers.com. Print: the names Rueda Quijano and Elpidio Rodríguez, Valle de Zaragoza and the date were searched by program in texts downloaded on 25 and 26 Dec 2026: Barragán, Historia del Ejército y de la Revolución Constitucionalista (vols. I to III), Valadés on Murguía (1935, in the INEHRM reprint of 2007), Loyo's thesis on Amaro, FRUS and the OCR of some pages of El Pueblo. Only the two newspaper letters named under Test in NOTES.md were found, and they do not print the telegrams. Fabela's Documentos históricos and Narváez's book of 2019 were not searched for these. This does not show that they are unpublished. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25595075, CC BY 4.0.
