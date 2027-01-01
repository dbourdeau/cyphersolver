# aguilar1915b: General Cándido Aguilar, Veracruz, to General Agustín M. Galindo, Túxpam, 30 January 1915

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/316, vol. I, PDF p. 68. Not a catalogue entry. The scan is linked, not copied.

**Read.** 37 of 39 cipher words are sure (94.9 %). The text has fewer than 40 cipher words and 2 holes, so the short-text floor of the README is used.

[Reading](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=68))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Telegram, PDF p. 68 | 213 and one that cannot be read | 39 | 37 | 2 | 0 |

A word is *sure* when every letter comes from the key as typed.

## Key
Four runs of the alphabet a to z over the numbers 1-26, 27-52, 53-78 and 79-100 (00 = 100), starting at 1 = r, 27 = z, 53 = o, 79 = j. The last run has 22 numbers. Full list in [key.tsv](key.tsv). It is the same table as in carranza1915 (Prabal Gupta, 8 Nov 2026), aguilar1915, galindo1915 and barragan1920, with other starting letters.

Bernardo Montalvo found it with a search over the four starting letters, scored with Spanish letter sequences.

## Test
Made in the review, on another program and another language model: the search on the first run alone (44 groups) gives the same four letters. The other 169 groups, not used in the search, score -1.677 per letter; the best of 2000 shuffled keys scores -4.726. Details in [verification/MEASURE.txt](verification/MEASURE.txt).

## Transcription doubts
- first group of *enviaré* - read: overtyped, not readable (`??`); checked: image, decode; the next groups give *nviaré*, so the sense wants e
- last group of *sí* - read: 31, clear on the scan; checked: image, decode; it gives *sd*, the sense wants 36 (i)

## Limits
- The groups were compared with the scan by an AI model in review. No person has checked the transcription or the reading.
- The telegram of the day before that Aguilar confirms was not found in the pages opened.

## Remaining gaps
- enviaré, sí (one letter each) - blocker: no-key-material; the figures on the form do not give the letter

## Other documents of the volume (issue #3265)

These concern other documents of the same volume, not this telegram. All three points were answered by Bernardo Montalvo:

- pp. 60 and 78 are in [caracas1915](../caracas1915/NOTES.md), on main since 24 December 2026.
- p. 81 is in [ahsedena1914](../ahsedena1914/NOTES.md) (files `316_1-p081`), on main since 24 December 2026.
- the other cipher documents, by page, type and translation in the file: list of 28 December 2026 in issue #3265. By that list
  pp. 15-17, 29-34, 36-38, 94, 101, 133, 146, 149 and 184 have an office translation, complete or nearly so except p. 146 (in
  part); pp. 61-62, 95-96 and 159 are in galindo1915, aguilar1915 and carranza1915. The pages were not opened in the review.

## Escalation
- [x] siblings - the cipher telegrams of the same volume that Montalvo lists (pp. 60, 61, 78, 81, 95) use other starting letters
- [x] clear-pages - no clear text of this telegram in the volume, by Montalvo's survey of its 259 pages; not repeated here
- [x] known-keys - same table as aguilar1915, other starting letters
- [x] print - no printed copy found by Montalvo; Fabela's Documentos históricos was not consulted
- [x] key-rebuild - the table is regular and complete
- [n/a] retry - only two letters are open and both are on the form

## Prior work
This repository (targets, catalogue, leads) and HCPortal's register, 23 Dec 2026: nothing on this telegram. Not checked: DECODE and Cryptiana live, R. Narváez's articles and book on the Constitutionalist keys. No claim of a first reading.

## Credit
Bernardo Montalvo (0xmontalvo), issue #3265: found the telegram, transcription, key and reading, made with Claude. The transcription, key and first reading are taken from Bernardo Montalvo, Zenodo, https://doi.org/10.5281/zenodo.25546103, CC BY 4.0. Review: comparison with the scan, held-out check, translation.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the 213 groups and 58 different ones were recounted from the transcription. The scan was not opened in the review.)

Checked by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity) from the primary AHSEDENA scan (`SEDENA_AH_XI_481_5_316_1.pdf`, p. 68, rendered at 300 DPI with 600 DPI crops).

- **Blind transcription:** all 214 cipher slots (213 two-digit groups, 58 distinct values, plus 1 overtyped group `??` after *Próximamente*) were transcribed blind before opening repository files. Token-for-token comparison against `transcription.txt` gave 214/214 agreement (0 discrepancies).
- **Key and decryption:** `key.tsv` verified as four regular alphabetical runs (01-26 from `r`, 27-52 from `z`, 53-78 from `o`, 79-99 and `00` = 100 from `j`; 100 rows, all 58 `used in the text` and 42 `from the table` labels exact). Applying `key.tsv` to `transcription.txt` reproduces `texts/t1_decryption.txt` character for character (44 numeric groups in the first cipher run, 169 in the remaining 11 runs).
- **Source anomalies and clear text:** the overtyped group before `41` in *enviaré* is illegible on the 600 DPI crop (`??`); the final group of *sí* is clearly typed `31` (`d`, a slip for `36` = `i`); *reveldes* is clearly enciphered with `05` (`v`). Header, date (30 January 1915), route (Veracruz to Túxpam), signature, and interspersed clear text match the scan; 37 of 39 cipher words are sure (94.9 %, 2 restored: `{enviaré}`, `{sí}`).
- **Checks and limits:** no `replay.py`, `validation.tsv`, or `frozen/` files are present in this target; `docs/_check_profile.py`, `docs/_check_reading.py`, and `docs/_check_terms.py` pass. This was a model-assisted visual check only; no human sign check was performed.
