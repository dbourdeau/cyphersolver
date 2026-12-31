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

## Independent verification (31 December 2026)

(Maintainers' note: this section is the contributor's account. The file `blind_transcription.txt` was not submitted. In the review all 241 groups of fols. 30-31 were compared with the same PDF, not blind: all agree.)

Performed an independent blind verification (kubafracek, with Google Gemini in Antigravity) against the UNM Digital Repository PDF for FAPECFT item 506 (`11,767,312` bytes, 83 pages, SHA-256 `8ef8e9c5fdde9293a59923a1d59c6064577c2de68e233118e7bfc29437a28d5f`, matching `source_pdf_sha256` in `telegrams/5767/control.json`), rendering fols. 30–31 (PDF pp. 30–31) at 300 DPI.

- **Blind transcription freeze & collation:** Transcribed all 241 active 2-digit cipher groups and interspersed cleartext across fols. 30–31 before opening `telegrams/5767/transcription.txt`, `key.tsv`, or `reading.md` (`blind_transcription.txt` SHA-256 `66bc4f1783cfc57eba804003dcecf19639b53a89167c8408ec5ffaabb4468f41`). Comparison confirmed **240/241 exact matches (99.6%)**, with the single discrepancy at token #59 (run 2, `atropellos`, fol. 30 line 6), which the blind read had flagged as `84? [could be 34]`. Applying `OHQT` resolves it unambiguously to `34` (`o`, `atropellos`; `84` would give `y`, `atropyllos`). Both other signs corrected on 15 Dec 2026 (`39` and overstruck `05` on fol. 31 line 1) were read correctly on the blind pass. No change to transcription, key, or reading.
- **Palaeographic observations on the scans (300 DPI + 4x crops):**
  - **Run 2, token #59 (`34`, fol. 30 line 6, `atropellos`):** Rather than simply "clearly typed" as noted above, the left side of the `3` crosses the diagonal edge of the FAPECFT watermark and appears faint, explaining why both the first pass and the unkeyed blind pass flagged `84`/`34`.
  - **Run 5, struck-out group (fol. 30 line 12):** Between `34` and `54` (`inmediato remedio`), an earlier 2-digit group (possibly `54`) is cancelled with two diagonal slashes/parentheses across it; omitted from the active cipher stream.
  - **Run 6, heavily overstruck group (fol. 30 line 13):** Immediately after `de donde` and before `93 13` (`han tenido`), a heavily overstruck 2-digit group (showing flat-bottomed `2`s over rounded `8`/`9` strokes, illegible) precedes the active run.
  - **Run 1, first token `94` (fol. 30 line 2):** The `4` is struck over another digit (resembling `7` or `1`); a faint dot also follows `26` (`26.`).
  - **Fol. 30 cleartext details:** Punch hole partially obscures `de` in `C. Juárez, mayo 9 [de?] 1916.`; aborted mistyped word `[hi/hn]` before `han` in `estos hechos [hn] han` (line 9); overstruck `p` with two dots over `a` in `pära` (line 11).
  - **Fol. 31 line 1:** Small brown foxing speck between `50` and `74` (not a period).
- **Key, decode, replay, and statistical verification:**
  - `key.tsv` matches the pure 4-row wraparound `OHQT` table (`01–26`, `27–52`, `53–78`, `79–99/00`: **100/100** signs). All 8 runs (`241/241` tokens, `71` distinct types, `44/44` cipher words) decode verbatim to `telegrams/5767/decryption.tsv` and `reading.md`.
  - `telegrams/5767/frozen/SHA256SUMS`: both `TRANSCRIPTION.txt` and `FITTED.json` match LF-normalized SHA-256 digests (target `replay.py` trips on its raw hash check because this Windows checkout uses CRLF).
  - `docs/_replay.py murguia1916 --check` passed: `45/45` words (`100.0%`, counting `+s` of `llegada+s` separately from the 44 cipher words), `241/241` units (`100.0%`), `0` marked, `0` unmarked, `0` dropped, `0` unread (`reproduces (every difference marked)`).
  - `docs/_validate.py murguia1916` reproduced **`verdict: pass`**: `241` read tokens (`71` types, `3.39` tokens/type, `238` letters, model `es-modern`), reading `-1.942` (polyphony `0.0`), random keys `-7.050` (`sd 0.360`, `max -6.016`, `z 14.2`, `p 0.005`, `n=200`), shuffled refit `-3.113` (`sd 0.057`, `max -3.018`, `z 20.6`, `p 0.1429`, `n=6`), annealer power `-2.966`.
  - `verify_controls.py` was not re-run here (requires external Project Gutenberg texts); `control.json` confirms `train=155`, `reserve=86`, `OHQT` leading by `91.81` nats, `0/199` choice-adjusted exceedances.
