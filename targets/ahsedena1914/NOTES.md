# ahsedena1914: Mexican Army telegrams in four shifted alphabets, each key used by one telegram, 1914-1919

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, series XI/481.5.
A shared folder for telegrams that use the same kind of table, each with starting letters found in no other telegram read so far.
A key that reads several telegrams gets a folder of its own. File names begin with the volume and the PDF page. Scans are linked, not copied.

| Telegram | Date | From, to | Starting letters | Groups | Cipher words | Sure | Texts |
|---|---|---|---|---|---|---|---|
| XI/481.5/73, PDF p. 47 | 22 June 1916 | Diéguez, Guadalajara, to Estrada, Empalme | V O E S | 84 | 20 | 20 | [reading](texts/73-p047_reading.md), [English](texts/73-p047_translation.md), [key](keys/73-p047.tsv) |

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
- none

## Escalation
- [x] siblings - no other telegram with these starting letters among the 159 documents of the Zenodo record
- [x] clear-pages - the whole volume (66 pages) was looked through for a draft or translation; none found
- [x] known-keys - same table as carranza1915 and aguilar1915, other starting letters
- [x] print - no printed copy found in the works named under Prior work; Fabela's Documentos históricos, the most likely place for the telegrams of June 1916, was not consulted
- [x] key-rebuild - the table is regular and complete
- [n/a] retry - nothing is open

## Prior work
Not found on 23 Dec 2026 in this repository as cloned that day (every targets/*/profile.json and catalogue.json searched for the shelfmark) or in its issues and pull requests through #3261 (copy of 22 Dec), in the online catalogue records of CEHM-Carso, or by keyword in the OCR text of a short list of printed works (the Libro Rojo on Columbus, Barragán's Historia del Ejército y de la Revolución Constitucionalista, Matute, Ulloa). Not checked: DECODE and Cryptiana live, HCPortal, Isidro Fabela's Documentos históricos de la Revolución Mexicana, R. Narváez's articles and book on Mexican keys. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegram, transcription, key and reading, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25549248, CC BY 4.0.

## Independent verification (1 January 2027)
Performed by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). No human has independently checked the symbols or transcription against the scan; this verification was carried out by an AI model inspecting cropped scans.

- **Blind transcription:** The primary scan (`SEDENA_AH_XI_481_5_73.pdf`, p. 47) was rendered at 300 DPI, sliced into six line strips with 3x crops on close digits, and transcribed blind before inspecting any repository transcription, key, or reading. Token-for-token comparison against `transcriptions/73-p047.txt` gave an exact 84/84 match (0 discrepancies, 38 distinct two-digit groups, all 6 line breaks matching).
- **Scan details checked:** Line 5 shows `24` typed directly after `10` without a space, struck through with two ink slashes, and retyped as `24` after a space (omitted from the 84-group count). Line 5 `91` (before `00 10`) has a lightly printed first digit whose upper loop and curved tail match `9` at 3x zoom (`e` in *ese*). Line 3 `00` has a faint diagonal pencil stroke touching the second `0`. Flanking clear text matches the scan.
- **Key, decryption, and reading:** All 100 entries of `keys/73-p047.tsv` match the four shifted a-z alphabets (`1-26` from `v`, `27-52` from `o`, `53-78` from `e`, `79-100` with `00 = 100` from `s`), and all 38 `used in the text` / 62 `from the table` status tags match the cipher text exactly. Decrypting the blind transcription with `keys/73-p047.tsv` reproduces the exact 84-letter string in `texts/73-p047_decryption.txt` and all 20/20 sure cipher words in `texts/73-p047_reading.md`.
- **Independent key search:** An exhaustive search over all 456,976 (`26^4`) four-shift keys on all 84 blind groups, scored with character trigrams from `lang/lexicons/es.json.gz`, places `VOES` at rank 1 (`-7.7027` vs second-best `VOEW` at `-8.4009`, gap `0.6982` nats/trigram).
- **Folder audit:** Minor count note in `verification/73-p047_MEASURE.txt`: row `79-100` is listed there as 10 groups (`79, 90, 91`), omitting `00` (= 100, 3 occurrences); including `00`, row `79-100` has 13 occurrences across 4 distinct groups (`79`: 2, `90`: 1, `91`: 7, `00`: 3). No `replay.py`, `validation.tsv`, or `frozen/SHA256SUMS` file is present in this folder.
