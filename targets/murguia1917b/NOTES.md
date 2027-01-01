# murguia1917b: General Francisco Murguía and the War Ministry (Generals Obregón and Castro), seven telegrams, January to November 1917

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/34, 72 and 76. Not catalogue entries. The scans are linked, not copied.

**Read.** 576 of 600 cipher words are sure (96.0 %), in seven telegrams with one key. Each telegram passes the bar by itself.

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 1 January 1917, Gen. Francisco Murguía, Ciudad Camargo, to Gen. A. Obregón, Secretary of War and Navy, Mexico City, XI/481.5/76, part 1, PDF p. 10 | 180 | 29 | 27 | 2 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_1.pdf#page=10) |
| t2 | 8 January 1917, Gen. Francisco Murguía, Parral, to Gen. A. Obregón, Mexico City, XI/481.5/76, part 1, PDF p. 47 | 175 | 40 | 38 | 2 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_1.pdf#page=47) |
| t3 | 9 January 1916 on the sheet; by its content and the other telegrams, 1917, Gen. Francisco Murguía, Parral, to Gen. Álvaro Obregón, Minister of War and Navy, Mexico City, XI/481.5/72, part 1, PDF pp. 6 and 7 | 700 | 154 | 151 | 3 | [reading](texts/t3_reading.md), [English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_72_1.pdf#page=6) |
| t4 | 13 November 1917, Gen. Francisco Murguía, Saltillo, to Gen. J. A. Castro, Undersecretary of War and Navy, Mexico City, XI/481.5/34, part 1, PDF p. 211 | 91 | 21 | 21 | 0 | [reading](texts/t4_reading.md), [English](texts/t4_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_34_1.pdf#page=211) |
| t5 | 18 November 1917, Gen. Francisco Murguía, Saltillo, to Gen. J. A. Castro, Undersecretary of War and Navy, Mexico City, XI/481.5/34, part 1, PDF p. 218 | 52 | 11 | 11 | 0 | [reading](texts/t5_reading.md), [English](texts/t5_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_34_1.pdf#page=218) |
| t6 | 3 March 1917, Gen. F. Murguía, Parral, to Gen. A. Obregón, XI/481.5/76, part 3, PDF pp. 13 to 14 | 894 | 171 | 164 | 7 | [reading](texts/t6_reading.md), [English](texts/t6_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_3.pdf#page=13) |
| t7 | 6 February 1917, no. 36, Gen. F. Murguía, Santa Rosalía, to Gen. A. Obregón, XI/481.5/76, part 6, PDF pp. 58 (foot) and 59 | 743 | 174 | 164 | 10 | [reading](texts/t7_reading.md), [English](texts/t7_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_6.pdf#page=58) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. Words are counted as sent, with the spelling of the sender. t1 has fewer than 40 cipher words and two holes, so the short-text floor of the README is used for it.

## The sheets
**t1.** Manuscript in pencil, signed, crossed out with a large X. After "con tanta" about ten groups are struck out by the writer and are not counted. No letters over or under the numbers.

**t2.** Manuscript in pencil, signed, marked "Via Western Union", with large pencil notes and strokes across it. No letters over or under the numbers. The hour, "12 m.n.", stands before the text.

**t3.** Typed on two sheets, headed "Western Union", signed by hand; pencil strokes in the margin beside the lines. The year is typed 1916. Six groups in the seventh run and one in the last are struck out by the typist and are not counted. No letters over or under the numbers.

**t4.** Typed, with a pencil flourish over the typed name and pencil notes. "las O.M." is struck out by the typist before "la 2a. Div." No letters over or under the numbers.

**t5.** Typed, with the name typed; crossed with an X in pencil, and with pencil notes. No letters over or under the numbers.

## Key
Four runs of the alphabet a to z, k and w included, over the numbers 1 to 100 (00 = 100). Full list in [key.tsv](key.tsv).

| Numbers | Letters |
|---|---|
| 01-26 | uvwxyzabcdefghijklmnopqrst |
| 27-52 | fghijklmnopqrstuvwxyzabcde |
| 53-78 | opqrstuvwxyzabcdefghijklmn |
| 79-00 | yzabcdefghijklmnopqrst |

Every row is fixed by the texts; the fourth is used in 57 groups of 1198. The sheets do not name the key. It served Murguía and the War Ministry, under Obregón in January 1917 and Castro in November.

It is not the key of murguia1917 (W, R, Q, C), which Murguía used with his own command in the same year.

## How it was found
Bernardo Montalvo searched for the starting letters of the four rows on each telegram, scoring the output with Spanish letter sequences. The telegrams were found to share the same letters. The maintainers' sweep of 23 December 2026 found the same key by itself on t3 (see Prior work).

## Test
- All 456,976 keys of this kind were tried on t3 alone. The best is U, F, O, Y. With nothing changed it reads the other four.
- Score of the five with the key: -2.203. Best of 2000 keys with random starting letters: -4.003. Best of 2000 shuffled keys: -6.873. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- The maintainers and the contributor found this key separately: A stands at 07, 48, 65 and 81 in both.
- **Letters of the time.** Eight other telegrams of the Zenodo control set are in this key and carry a decipherment of their own time (letters over the numbers, or a clear copy). They were chosen because the key agrees with 70 % or more of that decipherment. The key gives 1660 of the 1812 letters that can be compared (91.6 %). It was found without them. Run by run in [verification/WITNESS.tsv](verification/WITNESS.tsv).
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 26 (fifth run, group 1) - read: 26, could be 36; checked: image, blind second reading, decode; it gives the t of *tardanza*
- t1: 18 (first run, group 31) and 21 (fifth run, group 6) - read: as given, clear; checked: image, blind second reading, decode; they give l and o where *enemigo* and *tardanza* want m and n; taken as slips of the sender
- t2: 48 (second run, group 6) - read: 48, crossed by a stroke, could be 45 or 46; checked: image, blind second reading, decode; it gives the a of *carlos*
- t2: 04 (fifth run, group 3) - read: 04, retouched, could be 09 or 01; checked: image, blind second reading, decode; it gives the x of *extinto*
- t2: 30 (fifth run, group 22) - read: 30, crossed by a stroke, could be 36; checked: image, blind second reading, decode; it gives the second i of *ejercito*
- t2: 70 (second run, group 14) - read: 70, clear; checked: image, blind second reading, decode; it gives f where *Ozuna* wants n; the name is written without error in the ninth run
- t3: 00 (eleventh run, group 2; could be 60), 00 (eleventh run, group 46; could be 09), 39 (fifteenth run, group 9; could be 36), 02 (nineteenth run, group 3) and 81 (nineteenth run, group 15; could be 21) - read: as given, very faint noughts and figures; checked: image, blind second reading, decode; they give letters of *sta*, *seiscientos*, *encontrarse*, *revivirlas* and *sacar*
- t3: 03 (twenty-fifth run, group 48) - read: 03, faint, could be 08; checked: image, blind second reading, decode; it gives w where *Barbara* wants b (08)
- t3: 09 (twenty-sixth run, group 11) - read: 09, faint, could be 00; checked: image, blind second reading, decode; it gives c where *superintendente* wants t (00)
- t3: *salida del gral* (third run) - read: as on the sheet, with no name after it; checked: image, blind second reading, decode
- t3: 30 (fifth run, group 16) - read: 30, faint, could be 80; checked: image, blind second reading, decode; the second reading gave 80
- t4: 34 (third run, group 6) - read: 34, the 3 typed over another figure; checked: image, blind second reading, decode; it gives the m of *permito*
- t5: 52, 65 and 36 (groups 13, 30 and 32) - read: as given, crossed by a pencil stroke; checked: image, blind second reading, decode; they give the e of *en*, the a of *las* and the o of *ordenes*

## Added on 1 January 2027 (issue #5911)

Two telegrams to General Obregón read with the key of this folder by tox5tox5. t6 has the same text as t24 of [murguia1917](../murguia1917/NOTES.md), sent to Carranza on the same day in the other key, so each confirms the other.

**t6.** XI/481.5/76, part 3, PDF pp. 13 to 14. The same text that he sent to Carranza on that day: bandits about the Río Sixtín, a column wanted from Durango, Villa on his way south. Letters of the period stand over the numbers (contributor); they were not compared here. Open: Bernardo, Sixtín, indicados, de, municionados, que, Zapata.

**t7.** XI/481.5/76, part 6, PDF pp. 58 (foot) and 59. He copies General Favela’s report from Namiquipa: Villa has gone south, Salazar and Quevedo are in the sierra of Casas Grandes. First read by Bernardo Montalvo (Zenodo 10.5281/zenodo.25734115, N1040). One number differs from Bernardo Montalvo’s copy (49 here, 43 there). Open: vía, d, sur, Hermanas, con, miembros, merodea, Quevedo, internen, Salazar.

The numbers, the readings and the English are tox5tox5’s, made with an AI model. Here the key was applied again by program, every word was counted again (`verification/words_5911.tsv`) and accents, capitals and punctuation were added to the Spanish. A word is *sure* when every number gives its letter with the key, or when a clear text of the time of the same message gives the word. No person has checked these texts.

## Limits
- The groups were read from the scans by an AI model. Another agent then read the sheets from the scans alone, without the transcription, the key or the reading. Of 1198 groups it differed in two, both faint: t3 run 5 group 16 (80 for 30) and run 25 group 48 (08 for 03). Both readers are models of the same family, so they can share an error. No person has checked the transcriptions or the readings.
- t3 is dated 1916 on the sheet. The year 1917 is taken from its content and from the telegrams beside it.
- t3 is on worn typewriter ribbon, with many faint figures; those that matter are listed above.
- The persons and places are as the texts give them, and were not looked up.
- t6 to t7 (added 1 January 2027): the numbers were copied by the contributor with an AI model and no person has checked them. They were not compared with the scans here.

## Remaining gaps
- enemigo, tardanza (t1); Ozuna, pierde (t2); encontrarse, Bárbara, superintendente (t3) - blocker: no-key-material; one letter each; the figures on the sheets do not give the word
- Bernardo, Sixtín, indicados, de, municionados, que, Zapata (t6) - blocker: no-key-material; the numbers as copied do not give the word
- vía, d, sur, Hermanas, con, miembros, merodea, Quevedo, internen, Salazar (t7) - blocker: no-key-material; the numbers as copied do not give the word

## Escalation
- [x] siblings - five more telegrams in this key were edited and stay out, because each is below the bar: 72 part 1, PDF p. 12 (47 of 54 words); 34 part 1, PDF pp. 219-220 (43 of 46), p. 230 (144 of 153) and p. 237 (107 of 114); 111, PDF pp. 46-49 (22 of 25, three holes)
- [x] clear-pages - about eight pages on each side of every sheet, all of volume 72 part 1, and PDF pp. 200-302 of volume 34 part 1 were looked through for a clear copy; none found
- [x] known-keys - no key folder in the repository has these four starting letters
- [ ] print - printed works were searched in part; Fabela vol. XVII and Narváez 2019 are still to be seen (see Prior work)
- [x] key-rebuild - the table is regular and complete
- [n/a] retry - the open places are slips of the sender or faint figures

## Prior work
The maintainers read t3 on 23 December 2026 from the cipher alone, with this key (research/hunt_2026-12-23/mexico3/held.json), and also the telegram on p. 12 of the same volume. Searched on 25 Dec 2026 in this repository for the other four: the shelfmarks in targets/ and research/; nothing found. Not checked: DECODE and Cryptiana live, HCPortal. Printed works were searched online on 25 Dec 2026. *Isidro Fabela (ed.), Documentos históricos de la Revolución Mexicana*: vols. XIII, XV, XVI and XVIII were queried only through Google Books snippet search. "Murguía" has 10 or 11 pages in XIII, 3 in XV, 1 in XVI and 20 in XVIII; the few snippets shown are not these telegrams, and the other pages were not seen. "Ozuna" and "Carrasco" give no hit in XIII. Vol. XVII, the likeliest place for 1917, and vols. XII, XIV, XIX, XX and the index (XXVIII) could not be consulted. *R. Narváez*: his articles on 1907-1921 (Documenta & Instrumenta 13, 2015) and 1914-1915 (Historia Mexicana 75:2, 2025) were read; they have neither these telegrams nor this key. His book *Criptografía diplomática, política y militar en México (1813-1926)* (2019) was not available. The four-row system itself was already in print with another key (Ángel Ángel and Morales-Luna, Revista Digital Universitaria 9:3, 2008, after Hitt and Kahn). J. Barragán, *Historia del Ejército y de la Revolución Constitucionalista* III, p. 480, narrates the movement on Pilar de Conchos that t3 announces and does not print the telegram there. Nothing was found in what could be searched; this does not show that they are unpublished. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25595075, CC BY 4.0.

t6, t7: tox5tox5, [issue #5911](https://github.com/dbourdeau/cyphersolver/issues/5911), with Claude (Anthropic), CC BY 4.0: transcription, readings and translations. Bernardo Montalvo read t7 first (Zenodo, https://doi.org/10.5281/zenodo.25734115, N1040), and the key is his. The telegrams were on the sweep list of Daniel Bourdeau.
