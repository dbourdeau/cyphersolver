# aguilar1915: General Cándido Aguilar, Veracruz, to Colonel M. M. Murrieta, Jalapa, March 1915

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/316, vol. I (catalogue 11495). The scans are linked, not copied.

**Read** (short-text floor). 17 of 18 cipher words are sure (94 %). Each document has fewer than 40 cipher words and at most 2 holes (holes: t1 0 of 11, t2 1 of 7), so each counts as read under README Conventions of 19 November 2026. The holes stay as listed below; no word is newly read.

[First sheet, PDF p. 95](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=95)) · [Second sheet, PDF p. 96 (held out)](texts/t2_reading.md) ([English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_316_1.pdf#page=96))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| First sheet, PDF p. 95 | 51 | 11 | 11 | 0 | 0 |
| Second sheet, PDF p. 96 (held out) | 60 | 7 | 6 | 1 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key
Four bands of 26 numbers (1-26, 27-52, 53-78, 79-99), each the alphabet a to z in order, starting at 1 = e, 27 = n, 53 = u, 79 = i. Full list in [key.tsv](key.tsv).

Found by machine on the first sheet: search over the starting letter of each band, for several alphabets and band lengths, scored with Spanish five-letter sequences.

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 60 (60) |
| Score with the frozen key | -2.084 |
| Best of 2000 shuffled keys | -5.649 |
| Shuffled keys at or above | 0 |
| Words read strictly | 6 of 7 (bar 60 %) |

The test passed. Details in [verification/README.md](verification/README.md).

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- The first eleven groups of the second sheet repeat the end of the first, so 49 of its 60 groups are really new.
- The day is written 20 or 30.
- The second sheet repeats eleven groups of the first; they are read once.
- The second reader read 41 or 91 for the last group of the first sheet, where the paper has a hole. The repetition on the second sheet has 41.
- *batiros* may also stand for *a tiros*.

## Transcription doubts
- *batirlos* (second sheet) - read: gives *batiros*; checked: image, decode
- last group of the first sheet - read: 41, the paper has a hole; checked: image, decode, the repeat on the second sheet

## Remaining gaps
- batirlos (second sheet) - blocker: no-key-material; the figures on the form do not give the letter; the sender's draft is not in the file

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican folders named under Prior work; none is the same
- [n/a] clear-pages - not recorded by the contributor
- [x] known-keys - same comparison; no key fits
- [x] print - see Prior work
- [x] key-rebuild - the table is regular and complete
- [x] retry - a second blind transcription by the same model

## Independent reading
Bernardo Montalvo (0xmontalvo, issue #3249, 22 Dec 2026) read the telegram separately, with the same key. Transcription: 100 of 100 groups agree (the eleven repeated ones counted once). Montalvo gives the priority to pull request #3208.

## Prior work
None found on 22 Dec 2026: catalogue 11495 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review 12 of the 14 checksums agreed, as stated; those of NOTES.md and profile.json were then renewed. The scan was not opened in the review.)

Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity) performed an independent blind transcription from the primary AHSEDENA PDF scans (`SEDENA_AH_XI_481_5_316_1.pdf`, pp. 95–96, rendered at 300 DPI and transcribed from line crops prior to inspecting any repository transcription, key, reading, or notes).

- **Blind transcription:** 111 of 111 two-digit cipher groups match `transcription.txt` token-for-token (51 of 51 on p. 95, 29 distinct; 60 of 60 on p. 96, 33 distinct; 43 distinct groups overall; 100 of 100 counting the 11 repeated groups across the sheet break once).
- **Zoom checks on doubtful places:** high-magnification crops confirm the final group on p. 95 as `41` (the `4` is pierced by a small vertical paper perforation and matches the clean repeat `41` on p. 96, line 1), confirm group 8 on p. 96 line 3 as `67` (clear crossbar on the `7`, resolving the `67{69}` note in `verification/second-reading.txt`), and confirm the closing sequence `24 97 16 05 / 31 11 77` (`batiros`) has no omitted or obscured group on the form.
- **Key, decryptions, and digests:** `key.tsv` matches `verification/key_frozen.tsv` byte-for-byte, adheres to the four alphabetical bands (`01–26` from `e`, `27–52` from `n`, `53–78` from `u`, `79–99` from `i`) with exact `attested in the training text` / `from the table` labels across all 99 rows, and reproduces `texts/t1_decryption.txt` and `texts/t2_decryption.txt` verbatim. All 12 data and verification files listed in `SHA256SUMS` match their recorded SHA-256 digests (`NOTES.md` and `profile.json` reflect later editorial updates). `docs/_replay.py` and `docs/_validate.py` do not apply because this target has no `replay.py` or `validation.tsv` (using its own held-out test recorded in `verification/MEASURE.txt`).
- **Scope:** model-assisted verification only; no human sign check or human transcription check is claimed.
