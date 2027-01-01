# dieguez1916: General Enrique Estrada and General Manuel M. Diéguez, two telegrams, 20 and 22 June 1916

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/98, vol. 1, and XI/481.5/73. Not catalogue entries. The scans are linked, not copied.

**Read.** 28 of 30 cipher words are sure (93.3 %), in two telegrams with one key. t2 has every word; t1 passes by the short-text floor (fewer than 40 cipher words, at most two holes).

| | Telegram | Groups | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| t1 | 20 June 1916, Gen. E. Estrada, Empalme, Sonora, to Gen. M. M. Diéguez, Guadalajara, no. 2, XI/481.5/98, vol. 1, PDF p. 211 | 51 | 10 | 8 | 2 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_98_1.pdf#page=211) |
| t2 | 22 June 1916, Gen. M. M. Diéguez, Guadalajara, to Gen. Enrique Estrada, Empalme, Sonora, XI/481.5/73, PDF p. 47 | 84 | 20 | 20 | 0 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_73.pdf#page=47) |

A word is *sure* when every group in it gives the word with the letter in key.tsv. t2 was in [ahsedena1914](../ahsedena1914/NOTES.md) as 73-p047 until 27 December 2026; its numbers, key and text are unchanged.

## The sheets
**t1.** Telegraph form in pencil, as received: number 2, Empalme, 20 June 1916, marked "urgente", with the stamp of the Guadalajara telegraph office of the same day. Hours: handed in at 4, received at 7.15 p.m. The sheet does not name the key. A short stroke in ink stands on, over or under nearly every group, as if someone had counted them. **No letters are written over or under the numbers.**

**t2.** A typed copy with an initial, dated Guadalajara, 22 June 1916, addressed to "General Enrique Estrada, Jefe de las C. del Yaqui, Empalme, Son.", marked URGENTE. The sheet does not name the key. After the group 10 in the fifth line of numbers a group is struck out in ink (it looks like 24) and is not counted; a pencil stroke stands beside the 00 of the third line. **No letters are written over or under the numbers.**

## Key
Four runs of the alphabet a to z, k and w included, over the numbers 1 to 100 (00 = 100). Full list in [key.tsv](key.tsv).

| Numbers | Letters |
|---|---|
| 01-26 | vwxyzabcdefghijklmnopqrstu |
| 27-52 | opqrstuvwxyzabcdefghijklmn |
| 53-78 | efghijklmnopqrstuvwxyzabcd |
| 79-00 | stuvwxyzabcdefghijklmn |

The four rows are used by 17, 14, 12 and 8 groups of t1 and by 27, 29, 15 and 13 of t2. It is the same table as in carranza1915, aguilar1915, aguilar1915b and galindo1915, with other starting letters. Estrada's telegram of 11 May 1916 to Obregón ([estrada1916](../estrada1916/NOTES.md)), headed "Clave Diéguez", is in the same table too, with the letters R, D, T, U.

## How it was found
Bernardo Montalvo searched for the starting letters of the four rows on each telegram, scoring the output with Spanish letter sequences. The two were found to share the four letters, and are together here for that reason.

## Test
- All 456,976 keys were tried on each telegram alone. V, O, E, S is the best for both: t1 -3.003 (next V, O, E, W, -3.777), t2 -1.889 (next V, O, E, W, -3.199). So each telegram gives the key without the other.
- Score of the two with the key: -2.287. Best of 2000 keys with random starting letters: -5.690. Best of 2000 shuffled keys: -6.998. Details in [verification/MEASURE.txt](verification/MEASURE.txt).
- **The two texts fit each other.** t2 begins in clear "Su mensaje" ("Your message") and says in cipher that Diéguez will command the forces "en ese Estado", where Estrada was. t1, two days earlier, ends in cipher with the likelihood that someone comes. The sheets do not say that t2 answers t1, and other messages may have passed between them.
- To repeat it: `python verification/key_test.py quijote.txt` (Python with numpy, a few seconds).

## Transcription doubts
- t1: 45 (first run, group 1) - read: 45, an open 4, could be 15; checked: image, blind second reading, decode; it gives the g of *guerra*
- t1: 14 (second run, group 10) - read: 14, the first figure beside a hole in the paper, could be 24; checked: image, blind second reading, decode; it gives the i of *probabilidades*
- t1: 10 (second run, group 16) - read: 10, the second figure faint; checked: image, blind second reading, decode; it gives the e of *probabilidades*
- t1: 54 (second run, group 19) - read: 54, clear on the sheet; checked: image, blind second reading, decode; it gives f where *de* wants e (53); the word is counted as restored
- t1: 91 (second run, group 29) - read: 91, the first figure written over another, could be 41; checked: image, blind second reading, decode; it gives the e of *venga*
- t1: 26 62 32 43 68 (second run, groups 23 to 27) - read: as given, clear on the sheet; checked: image, blind second reading, decode; they give *untet*. **Taken as *usted*, with two wrong figures:** 62 for 67 (s) and 68 for 78 (d), one figure in each number. *Intervenga* for *untetvenga* also needs two wrong letters (i for u, r for t), but no number for i shares a figure in its place with 26. *Usted venga* also fits t2. The Zenodo record gives the letters without a choice. The word is counted as restored
- t1: *acabaran salir* and *movilizacion nuestra continuacion* (clear text) - read: as on the sheet; checked: image, decode (clear words, so the key does not bear on them); *de* is missing in the first, and the second seems to stand for *continúa*
- t2: 91 (fifth line, the group before 00 10) - read: 91, the first figure badly printed, could be 21 or 81; checked: image, second reading, decode; it gives the e of *en* (the earlier note said *ese*)
- t2: 00 (third line) - read: 00, clear, with a pencil stroke beside it; checked: image, second reading, decode; it gives the n of *mando*

## Context
On 20 June 1916 a column of the Punitive Expedition was in Chihuahua, and on 21 June Mexican troops fought it at Carrizal. Diéguez commanded the Western Division from Guadalajara; Estrada, by the address of t2, the columns of the Yaqui. PDF p. 50 of volume 73 is a reserved circular of the Minister of War, General Obregón, of 22 June, in clear, on the arrest of priests and former "científicos" if war came; it is another text, not a translation of t2.

## Limits
- An AI model read the groups from the scans for the Zenodo record. On 27 Dec 2026 a model of the same family copied the 135 groups again from the scans and saved the copy before opening the transcriptions. None differs. For t1 it had seen neither the numbers nor the text. For t2 it had just read these notes in their earlier form, which give the doubtful 91 and 00 and the subject of the telegram, so it was not fully blind there. Two models of one family can share an error.
- On 23 Dec 2026 the author compared every group of t2 with the scan and changed none; this was not a blind reading (the sheet showed the transcription beside the image). The maintainers compared the 84 groups of t2 with the scan in the review of issue #3298. No person has checked the transcription of t1, or either reading.
- The restored *usted* rests on the sense and on the distance between the numbers, not on the key.

## Remaining gaps
- de, usted (t1) - blocker: no-key-material; one and two letters; the figures are clear on the sheet and do not give the word

## Escalation
- [x] siblings - no other telegram of the Zenodo record 10.5281/zenodo.25595075 has the letters V, O, E, S
- [x] clear-pages - t1: PDF pp. 203 to 221 of the volume were looked through for a draft or a translation, none found (p. 212 is another cipher telegram of the same day, from Obregón to Diéguez, in another key). t2: the whole volume (66 pages), none found. On 26 Dec 2026 both texts were also searched for by program in the OCR text of other volumes of the series; no clear copy was found
- [x] known-keys - same table as carranza1915, aguilar1915 and estrada1916, other starting letters
- [ ] print - printed works were searched in part (see Prior work)
- [x] key-rebuild - the four rows are regular and all of them are used
- [x] retry - the open groups were seen again on an enlarged image on 27 Dec 2026

## Prior work
Searched on 27 Dec 2026 in the whole repository: the shelfmarks, "Empalme", the letters V, O, E, S and the first words of t1. t2 was here already, from issue #3298. t1 was found only as the sibling named in ahsedena1914; the sweep of 23 December 2026 (research/hunt_2026-12-23/mexico/held.json) lists other pages of the same volume, not p. 211. Not checked: DECODE and Cryptiana live, HCPortal, www.ww1ciphers.com.

Print: on 25 Dec 2026 the Spanish texts of the Zenodo collection were compared by program with the full text of, among others, Á. Obregón, *Ocho mil kilómetros en campaña*, J. Barragán, *Historia del Ejército y de la Revolución Constitucionalista*, vols. I to III, and *Papers Relating to the Foreign Relations of the United States*, 1914 to 1918, and with 90 newspaper pages of 1914 to 1919. Neither telegram was found. Most of these texts are OCR of poor quality. Isidro Fabela's *Documentos históricos de la Revolución Mexicana*, vol. XII (Punitive Expedition), the likeliest place for telegrams of June 1916, could not be consulted; of its index (vol. XXVIII) only Google Books snippets were seen, five of the eight pages for "Diéguez", and they name neither telegram. R. Narváez's articles of 2015 and 2025 were read and that of 2013 was searched by program; neither the telegrams nor this key was found there. His book of 2019 was not available. This does not show that they are unpublished. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3298: found the telegrams, transcription, key and readings, made with Claude (Anthropic). Zenodo, https://doi.org/10.5281/zenodo.25549248 (t2) and https://doi.org/10.5281/zenodo.25595075 (t1), CC BY 4.0.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. It is about t2. The contributor wrote it for [ahsedena1914](../ahsedena1914/NOTES.md), where t2 stood as 73-p047 until 27 December 2026, and the paths below are those of that time: `keys/73-p047.tsv` is now `key.tsv`, and `73-p047` in the names of the text files is now `t2`. In the review the 84 groups and the key of that copy were found equal to the present ones. The 91 before 00 10 is the e of *en*, not of *ese*. The scan was not opened in the review, and the key search was not repeated.)

Performed by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). No human has independently checked the symbols or transcription against the scan; this verification was carried out by an AI model inspecting cropped scans.

- **Blind transcription:** The primary scan (`SEDENA_AH_XI_481_5_73.pdf`, p. 47) was rendered at 300 DPI, sliced into six line strips with 3x crops on close digits, and transcribed blind before inspecting any repository transcription, key, or reading. Token-for-token comparison against `transcriptions/73-p047.txt` gave an exact 84/84 match (0 discrepancies, 38 distinct two-digit groups, all 6 line breaks matching).
- **Scan details checked:** Line 5 shows `24` typed directly after `10` without a space, struck through with two ink slashes, and retyped as `24` after a space (omitted from the 84-group count). Line 5 `91` (before `00 10`) has a lightly printed first digit whose upper loop and curved tail match `9` at 3x zoom (`e` in *ese*). Line 3 `00` has a faint diagonal pencil stroke touching the second `0`. Flanking clear text matches the scan.
- **Key, decryption, and reading:** All 100 entries of `keys/73-p047.tsv` match the four shifted a-z alphabets (`1-26` from `v`, `27-52` from `o`, `53-78` from `e`, `79-100` with `00 = 100` from `s`), and all 38 `used in the text` / 62 `from the table` status tags match the cipher text exactly. Decrypting the blind transcription with `keys/73-p047.tsv` reproduces the exact 84-letter string in `texts/73-p047_decryption.txt` and all 20/20 sure cipher words in `texts/73-p047_reading.md`.
- **Independent key search:** An exhaustive search over all 456,976 (`26^4`) four-shift keys on all 84 blind groups, scored with character trigrams from `lang/lexicons/es.json.gz`, places `VOES` at rank 1 (`-7.7027` vs second-best `VOEW` at `-8.4009`, gap `0.6982` nats/trigram).
- **Row 79-00:** t2 uses it 13 times with four different groups (79 twice, 90 once, 91 seven times, 00 three times). The older check file, no longer in the folder, had counted 10, without 00.
