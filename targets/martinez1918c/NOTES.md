# martinez1918c: General Eugenio Martínez to Generals Mateo Muñoz and Francisco González, two telegrams, 6 and 10 June 1918

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/77, part 1. Not catalogue entries. The scans are linked, not copied.

**Read.** 113 of 118 cipher words are sure (95.8 %), in two telegrams with one key. Each telegram passes the bar by itself.

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 6 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Gen. Mateo Muñoz, Jiménez, for Gen. Francisco González, no. 1661, XI/481.5/77, part 1, PDF p. 148 | 496 | 96 | 92 | 4 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=148) |
| t2 | 10 June 1918, Gen. Eugenio Martínez, commanding military operations, Chihuahua, to Gen. Francisco González, Santa Rosalía, no. 1747, XI/481.5/77, part 1, PDF p. 168 | 106 | 22 | 21 | 1 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_77_1.pdf#page=168) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. Words are counted as sent; initials (*e*, *f*, *a m*) count as words. t2 has fewer than 40 cipher words and one hole; it also passes 95 %.

## The sheets
**t1.** Typed, with a typed signature, "E. Martínez", crossed by a flourish; office notes and strokes in pencil. The sheet does not name the key. Marked "MUY URGENTE". A line and a half before "Con fecha de ayer" is crossed out by the typist. A note in pencil at the margin belongs after "Cd. Camargo;": *para cuyo fin ya se ordenó se ponga máquina a su disposición* (an engine has already been ordered for the journey). The transcription and the reading leave it out. Groups struck out in runs 26, 27 and 29 are not counted. No letters over or under the numbers.

**t2.** Typed, with a typed signature; office notes and strokes in pencil. The sheet does not name the key. The number of the message is in pencil. No letters over or under the numbers.

## Key
Four runs of the alphabet a to z, k and w included, over the numbers 1 to 100 (00 = 100). Full list in [key.tsv](key.tsv).

| Numbers | Letters |
|---|---|
| 01-26 | wxyzabcdefghijklmnopqrstuv |
| 27-52 | pqrstuvwxyzabcdefghijklmno |
| 53-78 | opqrstuvwxyzabcdefghijklmn |
| 79-00 | not determined: not used in these telegrams |

The third row rests on 13 groups of t1, with 4 different numbers; t2 has none. No number above 78 occurs, so the fourth row is not known. The sheets do not name the key.

Martínez used another key with each of the officers of the same operation: O, K with Colonel Rodríguez (martinez1918) and S, Z with Colonel Escobar (martinez1918b).

## How it was found
Bernardo Montalvo searched for the starting letters of the rows on each telegram, scoring the output with Spanish letter sequences. The telegrams were found to share the same letters, and are together here for that reason.

## Test
- All 17,576 keys for the three rows in use were tried on t1 alone. The best is W, P, O (-2.269). On t2, which has no number of the third row, W, P is the best pair (-2.150).
- Score of the two with the key: -2.247. Second best key: W, P, S, -2.351. Best of 2000 shuffled keys: -6.925. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- **The same message in another key.** t1 repeats the orders sent the day before to Colonel Rodríguez, which are t2 of martinez1918, in the key O, K. 85 of the 96 cipher words of t1 are also in that telegram; 21 of the 85 stand there in clear, among them *noche*, *saldrá*, *correos rápidos*, *hombres de caballería* and *bandoleros*. The other 11 are other wording or another form of the same word (*general* for *gral*, *la Boquilla* for *esa*). Run by run in [verification/PARALLEL.tsv](verification/PARALLEL.tsv).
- **The press.** *El Pueblo* (Mexico City), 13 June 1918, p. 4, in a letter from Camargo of 8 June, says that Villa held Valle de Zaragoza and that the forces of General Alfredo Rueda Quijano attacked the place for more than six hours. The issue of 18 June, p. 4, also from Camargo, says that the forces of General Ernesto García, which had left Parral to join Rueda Quijano, came near to catching Villa there. The key gives Zaragoza, Ernesto García and Rueda Quijano in t1. The paper does not print the telegrams. It was read after the decipherment (Hemeroteca Nacional Digital de México, pages 558a33037d1ed64f168e8abe and 558a33037d1ed64f168e9004).
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 19 (ninth run, group 2) - read: 19, the first figure typed over; checked: image, second reading, decode; it gives the o of *correos*
- t1: 50 (thirteenth run, group 13) - read: 50, the second figure typed over; checked: image, second reading, decode; it gives the m of *hombres*
- t1: 52 (fourteenth run, group 13) - read: 52, the second figure typed over; checked: image, second reading, decode; it gives the o of *primero*
- t1: 11 (nineteenth run, group 6) - read: 11, the second figure typed over, could be 14; checked: image, second reading, decode; it gives the g of *madrugada*
- t1: 09 (26th run, group 6) - read: 09, the first figure typed over; checked: image, second reading, decode; it gives the e of *hombres*
- t1: 38 (27th run, group 2) - read: 38, the first figure typed over, could be 58; checked: image, second reading, decode; it gives the a of *pacificos*
- t1: 23 (29th run, group 1) - read: 23, the first figure typed over; checked: image, second reading, decode; it gives the s of *sin*
- t1: 09 (32nd run, group 10) - read: 09, the second figure typed over; checked: image, second reading, decode; it gives the e of *ataque*
- t1: between groups 5 and 6 of the 26th run - read: a group typed over and not legible, taken as cancelled; checked: image, second reading, decode; *hombres* is whole without it
- t2: 09 47 (second run, groups 1 and 2) - read: 0947, with no dash between; checked: image, second reading, decode; they give the e and j of *ejecutar*
- t2: 50 (fourth run, group 3) - read: 50, followed by an ñ in place of the dash; checked: image, second reading, decode; it gives the m of *numero*

**Sure words that rest on a doubtful number.** Seven of the 92 sure words of t1 hold a number listed above that is typed over: *correos* (ninth run), *primero*, *madrugada* (nineteenth run), *hombres* (26th run), *pacificos*, *sin* and *ataque* (32nd run). The two copies agree on them, but the readers could guess the word, so we cannot rule out that the word helped to choose the figure. Without them the count is 85 of 96 in t1 (88.5 %) and 106 of 118 in the two telegrams (89.8 %). They are weak evidence for the key by themselves, but all seven words are also in t2 of martinez1918, *correos* in clear and the others in that key, with no doubtful number. The 50 of the thirteenth run is in *hombres*, which is a hole already. The numbers listed for t2 are clear; only the dashes are missing.

## Limits
- An AI model read the groups from the scans for the Zenodo record. On 27 Dec 2026 a model of the same family copied the 602 groups again from the scans without opening that transcription. It differed in none; it noted one group typed over and not legible (t1, 26th run, between groups 5 and 6), which the transcription takes as cancelled. The 496 groups of t1 were copied once more the same day by another agent, which had also seen the Spanish text, with no difference. That second reader had already seen the Spanish text of the telegrams, so it was not fully blind, and two models of one family can share an error. No person has checked the transcriptions or the readings. In the review of PR #4803 (28 Dec 2026) an AI agent compared all 496 numbers of t1 (PDF p. 148) with the scan and found no difference; it had the transcription beside it.
- The sheets are the sender's office copies. No sheet has a decipherment and none was found for them.
- The rows of the key marked "?" have no number in these telegrams.
- The persons and places are as the texts give them, and were not looked up beyond the newspaper named under Test.

## Remaining gaps
- columna, Camargo, hombres, ataque (t1); fuerza (t2) - blocker: no-key-material; one letter each; the figures on the sheets do not give the word
- the row 79-00 - blocker: no-key-material; no number of this row in the two telegrams

## Escalation
- [x] siblings - no other telegram of the Zenodo record is in this key
- [x] clear-pages - PDF pp. 140 to 156 and 160 to 176 were looked through for a clear copy; none found. The same message in another key is on p. 143
- [x] known-keys - the starting letters W, P, O are in no other key of the Zenodo record
- [ ] print - printed works were searched in part (see Prior work)
- [ ] key-rebuild - three rows only
- [n/a] retry - the figures of the open places are clear or typed over by the sender

## Prior work
Searched on 27 Dec 2026 in this repository: the shelfmark XI/481.5/77 and the names in targets/, research/ and catalogue.json; nothing found (martinez1923 is another matter of the same general, five years later, in another cipher). Searched again on 28 Dec 2026 on main: murguia1917 t17 to t19 are now there, from the same file but from other pages; none of the telegrams of this folder was found. Not checked: DECODE and Cryptiana live, HCPortal, www.ww1ciphers.com. Print: the names Rueda Quijano and Elpidio Rodríguez, Valle de Zaragoza and the date were searched by program in texts downloaded on 25 and 26 Dec 2026: Barragán, Historia del Ejército y de la Revolución Constitucionalista (vols. I to III), Valadés on Murguía (1935, in the INEHRM reprint of 2007), Loyo's thesis on Amaro, FRUS and the OCR of some pages of El Pueblo. Only the two newspaper letters named under Test in NOTES.md were found, and they do not print the telegrams. Fabela's Documentos históricos and Narváez's book of 2019 were not searched for these. This does not show that they are unpublished. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25595075, CC BY 4.0.
