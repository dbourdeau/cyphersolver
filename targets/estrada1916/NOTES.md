# Enrique Estrada to Álvaro Obregón, 11 May 1916: a telegram in the RDTU table

**Read in part.** 1 telegram from Estrada to Obregón, all in one four-row table, RDTU. 16 of 26 cipher words are exact under the table (61.5%); the 10 holes are listed with their blockers under Remaining gaps.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5784](telegrams/5784/reading.md) | 1916-05-11 | Enrique Estrada → Álvaro Obregón | 26 | 10 | 61.5% | [English](telegrams/5784/translation.md) |

## What the telegrams say

- **5784** (1916-05-11, Enrique Estrada → Álvaro Obregón). The message is headed in clear *Clave Diéguez, columnas del Yaqui compuestas*. In cipher: twenty-five battalions and eight regiments, which passed in review with 142 *jefes*, 1,130 officers and 11,585 troops (several of these words rest on restored letters). In clear: the 10th Infantry Brigade, the Mayo regional forces and two battalions are not counted, a general strength return follows, and the same message went to Calles. *Clave Diéguez* is the name the telegram gives its key; it is not the 1914 grid of `dieguez1914`, a different system.

## Re-read of 15 December 2026

The write-up session (Claude) re-read every digit from the native page image (1275 × 976 px, PDF page 42 of item 508, SHA-256 as frozen). It had seen the first transcription and knew the expected sense, so the re-read is not blind. The first pass had 145 signs; the first of them, 13, is the letters AS of the clear word COMPUESTAS. The new transcription has 144 signs, three of them with a doubtful digit (after resolving `4?` to `45` on 24 Dec 2026). The frozen transcription and the controls under `telegrams/5784/frozen/` and `control.json` are unchanged and refer to the first pass, on which the key was fitted.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters R D T U. Fitted to the training signs of 5784 alone (87 signs); RDTU led the next row starts by 8 nats, and the 58 reserved signs scored 0 of 199 shuffles. The carbon is faint. 00 has no value.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/estrada1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5784: z (y), ochn (ocho), cjento (ciento), trdinta (treinta), ontce (once), quinientns (quinientos), cuarensa (cuarenta) - blocker: needs-physical-access; the digit as read gives a wrong letter; only another copy (the sent form or the copy to Calles) could show whose slip it is
- 5784: bat?llones (batallones), regimientos?os (regimientos), b? (de) - blocker: illegible; one digit too faint to read, or signs repeated, on the only copy

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of this telegram was found among the scans.
- [x] clear-pages - read the clear passages round the cipher run and the archival abstracts; none gives the cipher passage.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the table needs no change under the re-read.
- [x] retry - 15 Dec 2026: every digit re-read from the page image; the run now reads continuously (see above).

## Transcription doubts

- ?5 (sign 15, in *batallones*) - read: ?; checked: image, decode; 55 or 85, and 85 would give the a the word needs
- ?3 (in *regimientos*, second repeated group) - read: ?; checked: image, decode; 53 or 63, inside a repeated *-os* group
- 45 (in *revista*, formerly 4?) - read: 45 (RDTU/45 = v); checked: internal green-channel image check (24 Dec 2026, 4/4 controls matched), decode
- 08 (for *y* after *cuarensa*, formerly 68) - read: 08 (RDTU/08 = y); checked: internal green-channel image check (24 Dec 2026), decode
- 19 (sign 85, in *ciento*) - read: 19 (RDTU/19 = j, giving *cjento*, marked `[ciento]` as a hole); checked: image, decode; enlarged side-by-side crop (24 Dec 2026) against clear 18 (sign 113) and clear 19 (sign 76) matches the typewriter's 9 (closed upper bowl, straight right descender hooking left at baseline, open lower-left quadrant), reverting an earlier 18 reading
- 9? (first sign of the last typed line, in *de*) - read: ?; checked: image, decode; smudged
- 09 (for *y*) - read: 09; checked: image, decode, transcription; 09 or 08 (the first pass read 08, which would give the *y* the sense needs); read as 09, which gives *z*
- 21 (in *batallones*) - read: 21; checked: image, decode, transcription; first digit faint (2 or 3), the first pass left it unread
- 58 (after "43 10", for *y*) - read: 58; checked: image, decode; could be 68 on the image; 58 gives the *y* the sense needs
- 48 (for *y*) - read: 48; checked: image, decode, transcription; faint second digit
- 13 (first sign of the first pass) - read: clear text; checked: image, decode, transcription; the letters AS of COMPUESTAS

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the scripts gave the figures below. The scan was not opened in the review. The remark on `distinct` is right; profile.json now has 55. The count of 16 of 26 words is unchanged.)

Independent blind verification performed by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). The primary scan (UNM item 508, PDF p. 42) was rendered at 300 DPI with PyMuPDF and transcribed blindly from raw and green-channel line crops before inspecting any repository transcription, key, decryption, reading, or notes files. The visual sign-by-sign inspection was performed by the model; no separate human sign-by-sign check is claimed.

- **Blind transcription match:** 138 of 144 code groups matched `telegrams/5784/transcription.txt` exactly (95.8%), and 138 of 141 non-`?` groups matched (97.9%). The blind pass independently confirmed the three 24 Dec 2026 image updates: sign 50 (`45` in *revista*), sign 72 (`08` for *y* after *cuarensa*), and sign 85 (`19` in *cjento* `[ciento]`, matching the typewriter's `9` rather than `8`).
- **4x zoom audit of the 6 blind-pass differences:** Three fall on the repository's three `?` groups: sign 15 (`?5`, blind `85`, blurred first digit), sign 38 (`?3`, blind `53`, watermark diagonal across first digit, consistent with dittography `53 99 78 53 99 78`), and sign 139 (`9?`, blind `90`, bottom edge clipped/smudged on both digits); leaving `?` at all three positions is visually conservative and appropriate. The other three were blind-pass misreadings on faint or watermarked digits where 4x zoom alongside clear reference digits from the same page confirms the repository transcription: sign 20 (blind `09` vs repo `89` in *batallones*, faint central pinch of `8` visible at 4x), sign 125 (blind `09` vs repo `99` in *ochenta*, upper bowl and open lower-left match clear `99` on line 3), and sign 143 (blind `35` vs repo `25` in *tropa*, curved top without middle cusp matches clear `25` on line 3).
- **Artifact, replay, and validation checks:** `key.tsv` matches the 100-entry RDTU four-row rule (`00 = ?`); both hashes in `telegrams/5784/frozen/SHA256SUMS` (`TRANSCRIPTION.txt`, `FITTED.json`) verify; `targets/estrada1916/replay.py` reproduces 144 signs, 16 of 26 cipher words exact, 10 holes (61.5%); `docs/_replay.py estrada1916 --check` reproduces with every difference marked (19/26 words exact under `i=j` folding, 7 marked, 132/141 units exact, 3 open codes); `docs/_validate.py estrada1916` reproduces the published statistics (141 read tokens, 3 unread, 52 types, score -2.879, random keys -6.275 z 8.1, shuffled refit mean -2.652 z -2.0, verdict `underdetermined`).
- **Metadata note:** `profile.json` still lists `documents[0].length.distinct` as 54, whereas `docs/_check_profile.py --measure` counts 55 distinct tokens in `telegrams/5784/transcription.txt` (52 non-`?` types plus `?5`, `?3`, `9?`) after the 24 Dec 2026 change of sign 72 from `68` to `08` (`08` occurs once while `68` still occurs twice).

## Reproduce

```sh
python3 targets/estrada1916/replay.py
python3 docs/_replay.py estrada1916 --check
python3 targets/estrada1916/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [corpora.tsv](corpora.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.
