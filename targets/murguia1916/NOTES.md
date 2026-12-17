# Álvaro Obregón to Francisco Murguía, 9 May 1916: a telegram in the OHQT table

**Read.** 1 telegram of the Obregón–Murguía line, all in one four-row table, OHQT. All 44 cipher words come out of the table (100%), after three transcription errors were corrected against the page images on 15 December 2026.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5767](telegrams/5767/reading.md) | 1916-05-09 | Álvaro Obregón → Francisco Murguía | 44 | 0 | 100.0% | [English](telegrams/5767/translation.md) |

## What the telegrams say

- **5767** (1916-05-09, Álvaro Obregón → Francisco Murguía). Obregón says he is receiving frequent complaints about men of Murguía's division, especially near Villa de Ocampo. He reports that in one place they had hanged local civil authorities. He asks Murguía to put a stop to the abuses and says peaceful residents had to leave Villa de Ocampo. The hanging is an allegation in the telegram. Its precise location and the fate of the officials are not independently established.

## Check of 15 December 2026

The write-up session (Claude) checked the four unread words against the page images (1275 px, PDF pages 30-31 of item 506). Page 30 has 34 where the first transcription had 84; page 31 has 39 where it had 89, and 05 (a 5 struck over another digit) where it had 06. These give *atropellos* twice and *las*. The fragment *sa* is the plural *s* of the clear word *llegada* and the word *a*: *las fuerzas llegadas a aquel lugar*. The frozen transcription and the controls under `telegrams/5767/frozen/` and `control.json` are unchanged and refer to the first pass, on which the key was fitted.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters O H Q T. Fitted to the training signs of 5767 alone (155 signs) by an exhaustive search of all 456,976 row starts; OHQT led the next row starts by 91 nats, and the 86 reserved signs scored 0 of 199 shuffles. 00 is the 100th sign.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/murguia1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- none: every cipher word is the table's output

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers; no second copy of this telegram was found among the scans.
- [x] clear-pages - read the clear passages round each cipher run and the archival abstracts; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the table needs no change.
- [x] retry - 15 Dec 2026: the four unread words checked against the page images; all resolve.

## Transcription doubts

- 05 (page 31, in *las*) - read: 05; checked: image, decode, transcription; a 5 struck over another digit; the first pass had 06
- 34 (page 30, in *atropellos*) - read: 34; checked: image, decode, transcription; clearly typed, the first pass had 84
- 39 (page 31, in *atropellos*) - read: 39; checked: image, decode, transcription; clearly typed, the first pass had 89

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/murguia1916/replay.py
python3 docs/_replay.py murguia1916 --check
python3 targets/murguia1916/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [corpora.tsv](corpora.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.
