# luque1911: General Gonzalo Luque, Ojinaga, four telegrams, February and April 1911

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/62 and 64. Not catalogue entries. The scans are linked, not copied.

**Read.** 135 of 137 cipher words are sure (98.5 %), in four telegrams with one key. Each telegram passes the bar by itself.

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 5 February 1911, Brigadier General Gonzalo Luque, Ojinaga, to the General commanding the Zone, Chihuahua, XI/481.5/62, part 2, PDF pp. 88 and 91 to 94 | 219 | 46 | 46 | 0 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_62_2.pdf#page=88) |
| t2 | 10 April 1911, Brigadier General Gonzalo Luque, Ojinaga, to the General commanding the Zone, Chihuahua, XI/481.5/64, part 1, PDF pp. 324 and 325 | 110 | 20 | 20 | 0 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_64_1.pdf#page=324) |
| t3 | 22 April 1911, General Gonzalo Luque, Ojinaga, to the General Secretary of War and Navy, Mexico City, XI/481.5/64, part 3, PDF pp. 232 to 234 | 250 | 42 | 40 | 2 | [reading](texts/t3_reading.md), [English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_64_3.pdf#page=232) |
| t4 | 28 April 1911, General Gonzalo Luque, Ojinaga, to the General commanding the Zone, Chihuahua, XI/481.5/64, part 2, PDF pp. 186 to 188 | 120 | 29 | 29 | 0 | [reading](texts/t4_reading.md), [English](texts/t4_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_64_2.pdf#page=186) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. Words are counted as sent, with the spelling of the sender.

## The sheets
**t1.** Five forms, handwritten, signed by Luque in the telegraphist's hand; the last form has only clear text. No name of a key. Small pencil ticks under most of the groups, but no letters over or under the numbers.

**t2.** Two forms, handwritten, sent by way of Laredo on the 13th and signed by Luque in the telegraphist's hand; at the foot, "Procedente de Ojinaga con fecha 10". On the back (p. 326), in red, a note of 15 April that receipt of another like it had already been acknowledged. No name of a key. No letters over or under the numbers. The quotation marks that open the message to the Secretary are not closed on the sheet.

**t3.** Three sheets, headed "Cópia" and marked urgent: the Spanish is handwritten, with the letter of Captain A. E. Williams, 3rd Cavalry, typed in English in the middle; signed by Luque. No name of a key. No letters over or under the numbers.

**t4.** Three forms, handwritten in ink, headed Nuevo Laredo; at the end, notes that it comes from Ojinaga on 28 April and was received in Chihuahua by mail on 8 June. Signed by Luque in the telegraphist's hand. Another copy of the same message is on pp. 176 and 177. No name of a key. No letters over or under the numbers.

## Key
The alphabet runs in order, with ch, ll, ñ and rr as letters. The last figure of the number gives the letter; the tens only say which third of the alphabet. Full list in [key.tsv](key.tsv).

| Tens | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7, 8, 9 | i | a | b | c | ch | d | e | f | g | h |
| 4, 5, 6 | r | j | l | ll | m | n | ñ | o | p | q |
| 1, 2, 3 | que (10) | s | t | u | v | x | y | z | rr | q |

The number 10 is *que*. It is taken from the sense, in three places of two telegrams of the Zenodo record, one of them t3 here; the word is counted as restored. 20, 30 and the other numbers missing from key.tsv are not in these texts, except the doubtful sign read 6 in t3. 27 and 37 should be z by the pattern, but in other telegrams of the record three places ask for another letter, so they are left out. This table corrects the one in version 4 of the Zenodo record, where 10 is s and the single figures 2, 3, 6 and 8 have values.

The sheets do not name the key. It is not the key of diaz1911 or of guerra1911.

## How it was found
Bernardo Montalvo rebuilt the table from telegrams of this command that have a period decipherment (Zenodo record, claves/GRUPOS.md) and from the order of the alphabet. Two values, 19 and 29, were filled by language model, not from period letters: 19, q, is used twice here (*quinientos* in t3, *que* in t4). The four telegrams here have none. Only the value of 10, *que*, comes in part from one of them (t3).

## Test
- **Period decipherments.** Three other telegrams of Luque from Ojinaga, 4 to 6 February 1911 (exp. 62 part 2, PDF pp. 18-20, 128-129 and 227), were typed out in clear at Chihuahua (pp. 21, 130 and 228). The key was run on their 512 groups: 494 of 518 letters agree. Twelve of the 24 differences are the first amount of p. 128, which the clerk wrote in figures (301). These sheets are of the set used to rebuild the table, so this shows that the key is right, not that it was found alone. Run by run in [verification/WITNESS.tsv](verification/WITNESS.tsv).
- **Shuffled keys.** Score of the four with the key: -2.195. Best of 2000 copies with the letters shuffled among the numbers in use, whole words left in place: -6.104. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 22 (third run, group 23) - read: 22, the second 2 written over; checked: image, blind second reading, decode; it gives the t of *batir*
- t1: 72 (sixth run, group 3) - read: 72, the 2 written over; checked: image, blind second reading, decode; it gives the b of *Barranco*
- t1: 57 (seventh run, group 27) - read: 57, the 5 written over; checked: image, blind second reading, decode; it gives the o of *ellos*
- t1: 12 (eighth run, group 13) - read: 12, the 2 under a blot; checked: image, blind second reading, decode; it gives the t of *todos*
- t1: 71 (eleventh run, group 1) - read: 71, could be 91; checked: image, blind second reading, decode; it gives the a of *al*, the same letter either way
- t2: 73 (fifth run, group 28) - read: 73, the crossed 7 could be a 4; checked: image, blind second reading, decode; it gives the c of *cartuchos*
- t2: 74 (fifth run, group 33) - read: 74, the 7 written over; checked: image, blind second reading, decode; it gives the ch of *cartuchos*
- t3: 11 (second run, group 18) - read: 11, the last figure under a heavy stroke, could be 10; checked: image, blind second reading, decode; it gives the last s of *rebeldes*
- t3: 6 (eighth run, group 1) - read: 6, a sign unlike the other 6s of the sheet, most likely an opening question mark with its dot above; checked: image, blind second reading, decode; it is left out of the reading
- t3: 10 (eighth run, group 2) - read: 10, clear; checked: image, blind second reading, decode; in version 4 of the Zenodo record it is an s, but here, as in two places of the telegram of 13 January (61, part 2, PDF p. 390), the sense asks for the whole word *que*

## Limits
- The groups were read from the scans by an AI model. Another agent then read the sheets from the scans alone, without the transcription, the key or the reading. Of the 699 groups it differed in one: t3 run 8 group 1, a sign copied here as 6, which it took for an opening question mark. Both are models of the same family, so they can share an error. No person has checked the transcriptions or the readings.
- That sign is left out of the reading of t3.
- t4 exists in a second copy, on pp. 176 and 177 of the same part. It is less clean and is not used.
- The persons and places are as the texts give them, and were not looked up.

## Remaining gaps
- the sign read 6, seguro (t3) - blocker: no-key-material; the first is probably not a number; the second is one letter that the sheet does not give

## Escalation
- [x] siblings - six more telegrams in this key, and the second copy of t4, were edited and stay out, because each is below 95 % and longer than 40 cipher words or has more than two holes: 61 part 2, PDF p. 390; 65 part 2, p. 133; 64 part 2, pp. 176, 219 and 240; 65 part 1, pp. 4 and 109. Others of the record in this key were not edited
- [x] clear-pages - about eight pages on each side of every sheet were looked through for a clear copy; none found for these four
- [x] known-keys - compared with diaz1911 and guerra1911; it is neither
- [ ] print - searched online in part, nothing found; several works were not available (see Prior work)
- [x] key-rebuild - the table is regular; 27 and 37 stay open
- [n/a] retry - the open places are slips of the sender or doubtful signs

## Prior work
The maintainers list "Luque to Gen. Hernández, 1911", exp. 62 vol. 2, PDF pp. 18-21, 87-94, 128-130 and 227-228, as held (research/hunt_2026-12-23/mexico4/messages.json); t1 is on those pages. Another telegram of Luque from Ojinaga, 13 March 1911 (CEHM CMXV.14.1354.1, numbers 1 to 150, decoded in part, not read), is in `targets/duron1911/siblings/luque1354`; it is not in this key. Its notes quote Luque's diary of the siege (XI/481.5/63, part 2, PDF p. 331). Searched on 25 Dec 2026 in this repository for the other three: the shelfmarks and the name Luque in targets/ and research/; nothing found. Printed works and newspapers were searched online on 25 Dec 2026. The Spanish text of these telegrams was compared by program with the full text of, among others, M. A. Sánchez Lamego, *Historia militar de la Revolución mexicana en la época maderista*, vol. I, J. Barragán, *Historia del Ejército y de la Revolución Constitucionalista*, vols. I to III, R. Puente, *Pascual Orozco y la revuelta de Chihuahua* (1912), and *Papers Relating to the Foreign Relations of the United States, 1911*, and with 273 newspaper pages of the Hemeroteca Nacional Digital de México, 174 of them of 1910 and 1911. None of these telegrams was found. *Foreign Relations*, 1911, docs. 641, 652, 682 and 689, summarizes other reports of Luque. Most of these texts are OCR of poor quality, so this does not show that they are unpublished. Vols. II and III of Sánchez Lamego, the *Diario Oficial* of 1910 and 1911 and R. Narváez's book *Criptografía diplomática, política y militar en México (1813-1926)* (2019) were not available. Isidro Fabela's collection was searched only through its index (vol. XXVIII) in Google Books snippets. Not checked: DECODE and Cryptiana live, HCPortal. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25595075, CC BY 4.0.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [General Gonzalo Luque, Ojinaga, to General en Jefe de la Zona, Chihuahua, 5 February 1911](https://www.ww1ciphers.com/m/290) (his count: 17 of 17 (deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
