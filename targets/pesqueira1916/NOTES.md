# Ignacio L. Pesqueira to Álvaro Obregón: two telegrams in the CEED table, May 1916

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part.** 2 telegrams of Pesqueira’s own telegrams, all in one four-row table, CEED. 25 of 30 cipher words are read (83.3%); the 5 holes are listed with their blockers under Remaining gaps.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5759](telegrams/5759/reading.md) | 1916-05-08 | Ignacio L. Pesqueira → Álvaro Obregón | 18 | 3 | 83.3% | [English](telegrams/5759/translation.md) |
| [5770](telegrams/5770/reading.md) | 1916-05-10 | Ignacio L. Pesqueira → Álvaro Obregón | 12 | 2 | 83.3% | [English](telegrams/5770/translation.md) |

## What the telegrams say

- **5759** (1916-05-08, Ignacio L. Pesqueira → Álvaro Obregón). Pesqueira identifies the ammunition requested for General Carlos Tejada as thirty-thirty. He discusses the available stock and tells Obregón he cannot therefore comply with his orders. One occurrence of “thirty” has a wrong letter. Two words use the sparsely attested fourth row. The clear closing identifies the key as one Pesqueira had used with Obregón in the Northwest Army Corps.
- **5770** (1916-05-10, Ignacio L. Pesqueira → Álvaro Obregón). Pesqueira says the stock of .30-30 ammunition had been exhausted. Of the stock held by Supremos Poderes, he says a hundred thousand .30-30 cartridges were sent to General [González]. The repeated seven-sign sequence reads “treinta” twice. The rank, quantity, type and repetition read directly. The surname's last letter is damaged.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters C E E D. Fitted to 5759 and held out on 5770 (78 signs, 0 of 199 shuffles). The fourth row (signs 79–99) occurs twice in training and not in the reserve, so its start (D) is weak; the two words that need it are counted as holes. A second reader (issue 2455, below) notes that under a start at D (79 = d) the signs 80 = e and 90 = o give two complete Spanish words, "dicho elemento" and "por tal motivo", and the second confirms what the first fixes, about a 1 in 26 chance of coincidence; these two words are the whole evidence for the row and no person looked at them, so the argument is recorded and does not count. 00 has no value.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/pesqueira1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5759: treimta (treinta) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5759: elemento (elemento?), motivo (motivo?) - blocker: too-short; the word needs the fourth CEED row (signs 79–99), which occurs only twice, both in the training signs of 5759; too little text to fix that row
- 5770: existenca (existencia), gonzalet (González) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- none: no sign of these transcriptions was left unresolved; uncertain letters of words are marked in the readings and counted as holes

## Independent check (issue 2455, 14-15 Dec 2026)

Brice Dudout, a maintainer, with Claude drafting, compared both telegrams in full with the images (UNM 505 p. 29, the handwritten copy of 5759, and UNM 507 p. 2, the typescript of 5770), images first: all other groups agree with `transcription.txt` (5770 line by line blind, 5759 whole); 25 and 75 are both a. Three holes are slips of the cipherer, not reading errors: `treimta` (5759: the sign is 11 = m, not 12) and `gonzalet` (5770: a plain 18, not a poorly read 48) were put on shape plates with control questions (all right) and stay holes; `existenca` (5770: the i is missing, nothing erased, only a stain) rests on one AI reader. The proposal to count `elemento` and `motivo` as probable (25 of 30 to 27 of 30, 90.0%) is **not applied**: probable words are not counted under the sure-word convention, and the evidence is the two words themselves (see "The key"). The count stays 25 of 30 (83.3%). The scans were not opened here.

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/pesqueira1916/replay.py
python3 docs/_replay.py pesqueira1916 --check
python3 targets/pesqueira1916/verify_controls_1861.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the two disputed places of 5759 were looked up in the same PDF, not blind. The first group of the second cipher line on p. 29 is cut at the left edge of the scan; its stroke at half height is that of a crossed 7, so 75 is the likelier reading. The clear words on p. 30 are "Razones que Vd,", and the transcription now has them. The replay and the counts are as stated below.)

An independent blind verification of both telegrams was carried out on 1 January 2027 by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). No human sign check is claimed. All existing contributor transcription, key, reading, frozen, and replay files are left untouched.

### Images and blind protocol

Both source PDFs were downloaded and the target pages rendered at 300 DPI:

- **5759** (UNM item 505, PDF pages 29–31, `Modelo C-3`, *Telegrama recibido en Juarez*, marked *Copia*, `No. 97 Mexo Sria Guerra 8 Mayo`, `Gral. Div. A. Obregon`).
- **5770** (UNM item 507, PDF page 2, typewritten `Modelo C-3`, `24 MEXICO 10 JUAREZ OFF D 7,10 PM`, `GRAL A OBREGON`).

Blue-channel contrast-enhanced line strips and 2×–3× zooms of subtle digits were inspected, and all 167 cipher groups (`89` in `5759`, `78` in `5770`) were frozen blind before opening any repository transcription, key, or reading file.

### Token-by-token comparison

- **5770 (78/78)**: exact 100% blind match across all six cipher spans (`13 + 21 + 2 + 2 + 21 + 19`). Both slips are cleanly typed and confirmed: `existenca` (`03 22 31 17 42 53 12 01 49`, no missing/erased `i`) and `gonzalet` (final sign is a plain `18` = *t*, not `48` = *z*).
- **5759 (88/89)**: exact match on 88 of 89 groups (`37` on f.29 + `52` on f.30), including `treimta` (`11` = *m*, not `12` = *n*), the two fourth-row signs `80` (f.30 L3#2) and `90` (f.30 L7#2), and the closing `20, 90`. **Visual nuance on f.29 L2#1 (position 3)**: the blind reading recorded **`75`** rather than the repository’s **`25`**. At 3× zoom against `75` (f.29 L5#9) and `25` (f.29 L1#1, L3#8), the first digit at the left margin shows a curved arch, downward diagonal stem, and a clear **mid-height horizontal crossbar** matching the writer’s crossed `7` (whereas `2` loops along the bottom baseline and sweeps up into `5` with no mid-height crossbar). Both `25` and `75` decode to **`a`** under `CEED`, so the literal text (`aparquetreimtatreinta`) and all counts are unaffected.
- Minor clear-text note: on `5759` f.30 L4, the clear words read *Razones que Vd,* (matching `reading.md`), whereas `telegrams/5759/transcription.txt` retains `{Razón es que no?}` in braces.

### Key, hash, and script checks

- `key.tsv` independently verified: all 100 entries follow the four cyclic A–Z rows starting at `C` (01), `E` (27), `E` (53), and `D` (79), with `00` unassigned (`?`). Every literal string in `decryption.tsv` matches `key.tsv` applied to `transcription.txt`.
- Counts independently confirmed: `5759` has 89 tokens, 18 words, 3 holes (`15/18 = 0.8333`); `5770` has 78 tokens, 12 words, 2 holes (`10/12 = 0.8333`); total 167 tokens, 30 words, 5 holes (`25/30 = 0.8333`). Both `frozen/transcriptions/*.txt` match `telegrams/*/transcription.txt` token-for-token.
- `frozen/SHA256SUMS`: all 5 entries match `git HEAD` and LF-normalized disk bytes (`replay.py` exited with a raw-byte mismatch on `frozen/frozen_keys.json` solely because Windows checkout converted 4 of the 5 files to CRLF).
- `docs/_replay.py pesqueira1916 --check` (with `python -B`): reproduces (30 words: 27 exact, 90.0%, 3 marked, 0 unmarked; 167 units: 165 exact, 98.8%, 2 marked, 0 unmarked; exit 0). Regenerated CRLF files `replay.json` and `replay.tsv` were restored via `git checkout --`.
- `docs/_validate.py pesqueira1916` (with `python -B`): 167 read tokens (0 unread), 47 types, 3.55 tokens/type, 164 letters, `es-modern`, reading `-2.316`, random keys `-6.499` (z 8.0, p 0.005), shuffled refit `-2.925` (z 5.0, p 0.1429), annealer power `-2.517`, verdict `pass` (exit 0).
- `verify_controls_1861.py` was not re-run because the three external Project Gutenberg files listed in `sources.tsv` are not present locally; `controls.json` agrees with `CONTROLS.md`.
