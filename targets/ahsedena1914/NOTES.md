# ahsedena1914: Mexican Army telegrams in four shifted alphabets, each key used by one telegram, 1914-1919

Status: read in part; every gap is blocked from outside.

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, series XI/481.5.
A shared folder for telegrams that use the same kind of table, each with starting letters found in no other telegram read so far.
A key that reads several telegrams gets a folder of its own. File names begin with the volume and the PDF page. Scans are linked, not copied.

| Telegram | Date | From, to | Starting letters | Groups | Cipher words | Sure | Texts |
|---|---|---|---|---|---|---|---|
| XI/481.5/73, PDF p. 47 | 22 June 1916 | Diéguez, Guadalajara, to Estrada, Empalme | V O E S | 84 | 20 | 20 | [reading](texts/73-p047_reading.md), [English](texts/73-p047_translation.md), [key](keys/73-p047.tsv) |
| XI/481.5/316, vol. I, PDF p. 81 | 15 February 1916 | Túxpam to López M., Veracruz | V W L R | 78 | 12 | 9 | [reading](texts/316_1-p081_reading.md), [English](texts/316_1-p081_translation.md), [key](keys/316_1-p081.tsv) |

# XI/481.5/73, PDF p. 47: General M. M. Diéguez, Guadalajara, to General Enrique Estrada, Empalme, 22 June 1916

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/73, PDF p. 47. Not a catalogue entry. The scan is linked, not copied.

**Read.** 20 of 20 cipher words are sure (100 %).

[Reading](texts/73-p047_reading.md) ([English](texts/73-p047_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_73.pdf#page=47))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Telegram, PDF p. 47 | 84 and one struck out | 20 | 20 | 0 | 0 |

A word is *sure* when every letter comes from the key as typed.

## The sheet
A typed copy with an initial, dated Guadalajara, 22 June 1916, addressed to "General Enrique Estrada, Jefe de las C. del Yaqui, Empalme, Son.", marked URGENTE. One run of 84 two-figure groups stands between clear text. **No letters or words are written over or under the numbers.** After the group 10 in the fifth line a group is struck out in ink (it looks like 24) and is not counted; a pencil stroke stands beside the 00 of the third line.

## Key
Four runs of the alphabet a to z over the numbers 1-26, 27-52, 53-78 and 79-100 (00 = 100), starting at 1 = v, 27 = o, 53 = e, 79 = s. The last run has 22 numbers. Full list in [keys/73-p047.tsv](keys/73-p047.tsv). It is the same table as in carranza1915, aguilar1915, aguilar1915b and galindo1915, with other starting letters.

Bernardo Montalvo found it with a search over the four starting letters, scored with Spanish letter sequences.

## Test
Made by the contributor for this folder: an exhaustive search on the first 42 groups alone gives the same four letters. The other 42 groups, not used in the search, score -1.632 per letter; the best of 2000 keys with random starting letters scores -5.831 and the best of 2000 shuffled keys -6.399. Details in [verification/73-p047_MEASURE.txt](verification/73-p047_MEASURE.txt). The maintainers ran the key with their own script and compared the 84 groups with the scan in the review of issue #3298.

## Transcription doubts
- 91 (line 5, the group before 00 10) - read: 91, the first figure badly printed, could be 21 or 81; checked: image, decode; 91 gives the e of *ese*
- 00 (line 3) - read: 00, clear, with a pencil stroke beside it; checked: image, decode; it gives the n of *mando*

## Context
The telegram is of the day after the fight at Carrizal (21 June 1916) between Mexican troops and a column of the Punitive Expedition. Sonora was under General P. Elías Calles; Diéguez commanded the Western Division from Guadalajara. PDF p. 50 of the same volume is a reserved circular of the Minister of War, General Obregón, of the same day, in clear, on the arrest of priests and former "científicos" if war came; it is another text, not a translation of this telegram.

## Limits
- The groups were read from the scan and compared with it by AI models. No person has checked the transcription or the reading.
- "Su mensaje": the message of Estrada that this answers was not found in the volume (66 pages, all looked through).

## Remaining gaps
Both telegrams of the folder. In 73-p047 nothing is open.
- 316_1-p081, {villistas} and {urge} - blocker: no-key-material; one number gives s for l, and the groups for *rg* stand twice; a slip of the time cannot be settled from the key
- 316_1-p081, the cut word *gobi*, the end and the signature - blocker: needs-physical-access; the sheet ends there and the next page of the volume is another document

## Escalation
- [x] siblings - no other telegram with the starting letters V O E S among the 159 documents of the Zenodo record; the key of 316_1-p081 reads no other telegram found so far
- [x] clear-pages - 73-p047: the whole volume (66 pages) was looked through for a draft or translation, none found; 316_1-p081: the letters under the lines were copied and compared, the next page is another document
- [x] known-keys - same table as carranza1915 and aguilar1915, other starting letters
- [x] print - no printed copy found in the works named under Prior work; Fabela's Documentos históricos, the most likely place for the telegrams of June 1916, was not consulted
- [x] key-rebuild - both tables are regular; in 316_1-p081 the fourth run rests on one group, 88
- [x] retry - 316_1-p081: the 78 groups compared with the scan again by the contributor and by an AI agent in the review of PR #3509

## Prior work
Not found on 23 Dec 2026 in this repository as cloned that day (every targets/*/profile.json and catalogue.json searched for the shelfmark) or in its issues and pull requests through #3261 (copy of 22 Dec), in the online catalogue records of CEHM-Carso, or by keyword in the OCR text of a short list of printed works (the Libro Rojo on Columbus, Barragán's Historia del Ejército y de la Revolución Constitucionalista, Matute, Ulloa). Not checked: DECODE and Cryptiana live, HCPortal, Isidro Fabela's Documentos históricos de la Revolución Mexicana, R. Narváez's articles and book on Mexican keys. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegram, transcription, key and reading, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25549248, CC BY 4.0.

# XI/481.5/316, vol. I, PDF p. 81: Túxpam to Lieutenant Colonel A. López M., Veracruz, 15 February 1916

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/316, vol. I, PDF p. 81. Not a catalogue entry. The scan is linked, not copied.

**Read in part.** 9 of 12 cipher words are sure (75 %); two are restored by sense and the last is cut at the foot of the sheet.

[Reading](texts/316_1-p081_reading.md) ([English](texts/316_1-p081_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=81))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Telegram, PDF p. 81 | 78 | 12 | 9 | 3 | 0 |

## The sheet
Pencil on a telegraph form. **There are letters under the numbers**, many of them faint or run into the figures. The end is missing: the text stops at *gobi* at the foot of the sheet, and the next page of the volume is another document. The sender's name is lost with it.

**Date.** The writer put 1915. The form was printed on 11 November 1915 and the stamp of the Veracruz office is of February 1916, so the date is 15 February 1916.

## Key
Four runs of the alphabet over 1-26, 27-52, 53-78 and 79-100, starting at 1 = v, 27 = w, 53 = l, 79 = r. Full list in [keys/316_1-p081.tsv](keys/316_1-p081.tsv). The first two rows rest on many groups; the third on 56, 60 and 68, and the fourth on one group, 88.

## Test
The letters under the lines were copied from the image and compared with the table: [verification/316_1-p081_WITNESS.txt](verification/316_1-p081_WITNESS.txt). They remove a group that the first transcription had wrongly (in *desagradables*) and bear on a doubtful one (in *urge*).

## Transcription doubts
- 60 (*villistas*) - read: 60, also by the author; checked: image, decode; it gives s, the word needs l
- 23 (end of line 6, *urge*) - read: 23; checked: image, decode; the author reads 25; the shape admits both; the period letter on it looks like r, which is what 23 gives (25 gives t)
- 12 23 12 10 (*urge*) - read: as written, after 26 23; checked: image, decode; the groups for *rg* stand twice, as *urgrge*
- 09 (before 88) - read: 09, with a long pen stroke before it that is not a group; checked: image, decode

## Limits
- The groups and the letters were read from the scan by AI models. On 24 Dec 2026 the author compared the 78 groups with the scan, from a list of the numbers (not a blind reading), and differed in one: the last of line 6, read there as 25. No person has checked the reading, or the period letters except the one under 44.
- *Gobierno* is a guess for the cut word *gobi*.

## Prior work
Searched on 24 Dec 2026: the shelfmark in every targets/*/profile.json of this repository and its open pull requests; nothing on these telegrams besides issue #3265. Not checked: DECODE and Cryptiana live, HCPortal, Isidro Fabela's Documentos históricos de la Revolución Mexicana, R. Narváez's articles and book on Mexican keys. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3265: found the telegram, transcription, key and reading, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25546103, CC BY 4.0. The maintainers noticed the letters under the lines and the year.
