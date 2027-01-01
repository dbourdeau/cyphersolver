# Antonio I. Villarreal to Álvaro Obregón, 28 July 1920: a telegram in the COEN table

**Read.** 1 telegram of Villarreal’s telegram, all in one four-row table, COEN. 34 of 35 cipher words are read (97.1%); the 1 hole is listed with its blocker under Remaining gaps.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5511](telegrams/5511/reading.md) | 1920-07-28 | Antonio I. Villarreal, secretary of Agriculture and Development → Álvaro Obregón | 35 | 1 | 97.1% | [English](telegrams/5511/translation.md) |

## What the telegrams say

- **5511** (1920-07-28, Antonio I. Villarreal, secretary of Agriculture and Development → Álvaro Obregón). The secretary of agriculture asks Obregón to approach small farmers of progressive views to suggest competent personnel for a regional development agency. The corrected signs name Sinaloa. He asks for the same procedure in Nayarit and Colima, both of which read exactly. Rectificado labels the archival copy. The next day's acknowledgment refers to the cipher but does not supply the requested names or this plaintext.

## Places, dates and context

From the vetting of catalogue item 5511 (8 December 2026, dbourdeau with Codex), recorded here because the entry leaves the catalogue; not re-checked against the images for the write-up. The sheet is a pink telegraph slip, No. 1475, headed Mexico, 28 July 1920, with a Guadalajara receipt stamp (PDF p. 18). An acknowledgement of 29 July (p. 19) refers to the previous day's cipher message and says the matter will be discussed in Mexico City. `telegrams/5511/witness.json` records a check on another sheet of the same item: the first twelve signs of a cipher passage on PDF p. 11 decode with COEN as "persistentem", which is how the clear first line on p. 10 reads.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters C O E N. Fitted to the training signs of 5511 alone (130 signs); COEN led the next row starts by 27 nats, and the 86 reserved signs scored 0 of 199 shuffles. 00 is the 100th sign.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/villarreal1920/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5511: procedimielto (procedimiento) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- 31 (5511, run 1, sign 45, formerly 3?) — read: 31 (COEN/31 = s, *progresistas*); checked: image, decode; human visual check on UNM 3291 p. 18 (16 Dec 2026, same-sheet control 31 at r1.131 passed) and internal visual check, decode, sibling witness (UNM 3291 p. 11); other signs were not human-checked. A second AI reader (1 Jan 2027, PR #6005) sees 1 and 5 typed one over the other and would keep 3?. If that doubt is counted, *progresistas* is a hole and the count is 33 of 35 (94.3%); the state does not change.

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/villarreal1920/replay.py
python3 docs/_replay.py villarreal1920 --check
python3 targets/villarreal1920/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [corpora.tsv](corpora.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. The comparison was made with an older copy of this folder. Since 24 December 2026 sign 45 stands as 31, after a visual check by a person on 16 December, and the count is 34 of 35 words with 1 hole; the 3?, the 33 of 35 and the statistics below are those of the older copy. His remark that 1 and 5 are typed over each other there is kept under Transcription doubts. The scan was not opened in the review.)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). This is an AI-assisted check under human direction; no blind human sign check (`sign_check`) or unaided human passage check (`human_check`) is claimed.

- **Blind visual transcription (UNM item 3291, PDF p. 18):** Rendered at 300 DPI with PyMuPDF and transcribed strictly blind from the full page, cropped line strips, and 4x zoomed crops before opening any repository transcription, key, decryption, reading, or notes file. Token-for-token comparison against `telegrams/5511/transcription.txt` gave 216/216 exact matches with zero discrepancies (49 distinct known two-digit groups plus 1 unresolved overtype `3?` at position 45).
- **4x zoom inspection of overtypes, slips, and corrections:**
  - Position 45 (`3?` in `[progresi?tas|progresistas]`): second digit is a genuine overstrike (`1` and `5` superimposed, where `31` decodes to `s`), appropriately retained as `3?` and counted as a hole.
  - Position 168 (`10` in `[procedimielto|procedimiento]`): cleanly printed `10` (`l`), confirming an original transmission or encoding slip rather than a transcription error.
  - Position 174 (`14` at the start of line 11, `p` in `respecto`): slightly overtyped second digit whose primary legible glyph is `4` (`14`).
  - Both entries in `telegrams/5511/corrections.tsv` (position 51: `17` in `Sinaloa`; position 65: `07` in `indiquen`) are crisp and unambiguous on the scan.
- **Witness, key table, and frozen checksums:** Checked `telegrams/5511/witness.json` directly against PDF pp. 10 and 11; the first twelve groups after `Usted recordara que` on p. 11 (`14 43 16 17 47 31 18 53 12 68 96 11`, with contemporary pencil gloss `persistentem`) decode under COEN to `persistentem`, matching the clear opening line on p. 10. Verified all 100 entries of `key.tsv` algebraically against the COEN four-row table (`01–26`, `27–52`, `53–78`, `79–00` with `00` = `i`), reproduced the full 216-character literal string in `telegrams/5511/decryption.tsv`, and confirmed all four SHA-256 digests in `telegrams/5511/frozen/SHA256SUMS` (LF-normalized).
- **Replay and statistical validation:**
  - `docs/_replay.py villarreal1920 --check`: 35 cipher words, 33 exact (94.3%), 2 marked holes, 0 unmarked; 215 decoded units, 214 exact (99.5%), 1 open code (`3?`); result: reproduces.
  - `docs/_validate.py villarreal1920`: 215 tokens (1 unread), 49 types, `es-modern` score -2.139 (claimed -2.139, polyphony 0.0); random keys mean -5.798 (sd 0.468, max -4.545, z 7.8, p 0.005, n=200); shuffled refit mean -2.844 (sd 0.092, max -2.696, z 7.7, p 0.1429, n=6); annealer power -2.299; verdict: pass.

