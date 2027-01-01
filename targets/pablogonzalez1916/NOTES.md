# Pablo González’s reports relayed by Ignacio L. Pesqueira: two telegrams in the JKGM table, 7 May 1916

**Read in part.** 2 telegrams of Pablo González’s reports relayed through Pesqueira, all in one four-row table, JKGM. 18 of 24 cipher words are read (75.0%); the 6 holes are listed with their blockers under Remaining gaps.

The repository's reading verdict for this folder is "not established": the statistical test is underdetermined (152 signs, 24 cipher words), as the contributor also states. The maintainers keep the label "read in part" (decision of 11 Dec 2026): the holes are marked and the Spanish reads as sense, but the key is not independently confirmed by the statistics. For the same reason 5757 (10 of 12 words, 83.3%) stays at "read in part" although it is over the 75% bar of 1 January 2027.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5755](telegrams/5755/reading.md) | 1916-05-07 | Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón | 12 | 4 | 66.7% | [English](telegrams/5755/translation.md) |
| [5757](telegrams/5757/reading.md) | 1916-05-07 | Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón | 12 | 2 | 83.3% | [English](telegrams/5757/translation.md) |

## What the telegrams say

- **5755** (1916-05-07, Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón). Pablo González tells Obregón through Pesqueira that [Topilejo] has yet to be garrisoned despite Obregón's earlier order. He asks that the order be repeated so the place can be garrisoned with four hundred men, to prevent the enemy from attacking their rear. The number reads directly. The place spelling and two verbs need repairs. The last two letters of “hombres” appear in clear at the start of the next line.
- **5757** (1916-05-07, Pablo González, relayed by Ignacio L. Pesqueira → Álvaro Obregón). In a second message through Pesqueira, Pablo González asks for urgent delivery to General Carlos Tejada at Ocuilan via Toluca. The item is [fifty thousand] .30-30 cartridges. The destination, route, recipient's name and rank, “cartuchos” and two occurrences of “treinta” read directly. The two words that give the quantity require repairs.

## The key

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters J K G M. Fitted to 5755 and held out on 5757 (69 signs, 0 of 199 shuffles). The margin over the next row starts on the reserve is small (0.6 nats), so nearby settings are not excluded by the reserve alone; the reading of both telegrams in the table is the evidence. A blind second transcription of 5755 f.33 matched all 83 signs. 00 has no value.

Method: key recovered from ciphertext-only. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/pablogonzalez1916/replay.py` recomputes every count.

## Related folders

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916-fapecft` (BZBK), `gonzalez1916-fapecft` (QJSV). Each folder holds one table.

## Sources and rights

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Remaining gaps

- 5755: tokilejo (Topilejo), guarnecidy (guarnecido?), hombr (hombres), atacdrnos (atacarnos) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5757: cinnuenta (cincuenta), jil (mil) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is

## Escalation

- [x] siblings - compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages - read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys - tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print - searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild - an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry - replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- sign 67 (5757, row 4) - read: 30 rather than 60; checked: image, decode, transcription (the blind copy of PR #5875); the left digit is worn. Both are n, so the reading does not change.
- signs 19, 53 and 58 (5757) - read: 24, 54 and 77; checked: image, decode, transcription (the blind copy of PR #5875); they stood as 21, 34 and 22 until 1 Jan 2027. `frozen/` keeps the old signs, because the fit and the controls used them.

## Prior-art search

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce

```sh
python3 targets/pablogonzalez1916/replay.py
python3 docs/_replay.py pablogonzalez1916 --check
python3 targets/pablogonzalez1916/verify_controls_1861.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts). Responsibility for the readings rests with Craig Vander Galien.

## Write-up notes (11 Dec 2026)

- Images: the University of New Mexico rights record (item 504) gives the scans as CC BY-NC-ND 4.0, rights held by FAPECFT. That licence does not allow adapted copies, so the page publishes no crop and links the scans (decision of the write-up, 11 Dec 2026; the coordinator may decide otherwise).
- Cross-check with a second table: Obregón's wire to Millán of 8 May (5762, in millan1916, table ZFLH) reports González's complaint that Topilejo and other places are still ungarrisoned and asks for them to be garrisoned against an enemy attack on the rear. 5755 (table JKGM) says the same: Topilejo, enemigo, retaguardia. This is agreement of content only, not a statistical test, and both readings are by the same team. It does not change the reading verdict (not established) or the label (read in part).
- The decipher-reveal shows the whole cipher run of 5757 (69 signs).

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account; the file `blind_transcription.txt` was not submitted. In the review all 152 signs were compared with the same PDF, not blind: 5755 agrees in all 83, and the four corrections of 5757 are right. They are now in `telegrams/5757/`, and the counts above include them.)

Performed a true-blind independent verification (kubafracek, with Google Gemini in Antigravity) against the UNM Digital Repository PDF for FAPECFT item 504 (`11,062,385` bytes, 55 pages, SHA-256 `3add9dac8f644bf8be4166a3cced6cfacf3bf57f76e5433ffc0b1f04036a5831`), rendering PDF pp. 33–34 (`5755`) and p. 54 (`5757`) at 300 DPI with contrast-enhanced strips and 4x–5x color/grayscale zooms.

- **Blind transcription freeze & collation:** Transcribed all 83 tokens of `5755` and all 69 tokens of `5757` before opening any transcription, key, or reading file (`blind_transcription.txt` SHA-256 `d50ac2e96e2fa264092dd1f517797e0cb9de3a486c09b5aed948fdbc1b379ab7`).
  - **`5755` (fols. 33–34):** **83/83 exact matches (100.0%)** against `telegrams/5755/transcription.txt`. Overlap on fol. 34 top (`18.45.96.64.60 …` across the masthead and `SUPLICANDOLE A VD. …`) confirmed as non-additional continuation overlap. Remaining holes confirmed as genuinely typed slips on the scan (`28` = `k` in `tokilejo`, `71` = `y` in `guarnecidy`, `73` = `a` in `atacdrnos`); `hombr` is simply followed by `ES` in clear at the start of the next line. Also noted cleartext typos `REITARAME` (for `REITERARME`, p. 33), `AYER.,,`, faint `Q` in `DE [Q]UE` (p. 33), and missing `Q` in `[Q]UE` (p. 34).
  - **`5757` (fol. 54):** **65/69 exact matches (94.2%)** — **4 real transcription errors found** on 5x color and contrast-enhanced zooms in both `telegrams/5757/transcription.txt` and `frozen/transcriptions/5757.txt` (existing contributor/frozen files left untouched here, flagged for a follow-up correction PR):
    1. **Token #19 (row 2):** scan clearly prints **`24`** (`JKGM/24 = g`), not `21` (`d`). Resolves hole `[dral|Gral.]` to exact **`Gral.`**
    2. **Token #53 (row 4):** scan clearly prints **`54`** (`JKGM/54 = h`), not `34` (`r`). Resolves hole `[cartucros|cartuchos]` to exact **`cartuchos`**
    3. **Token #58 (row 4):** scan clearly prints **`77`** (`JKGM/77 = e`), not `22` (`e`). Homophone; plaintext letter unchanged (`e`).
    4. **Token #67 (row 4):** scan clearly prints **`30`** (`JKGM/30 = n`), not `60` (`n`). Homophone; plaintext letter unchanged (`n`).
    - Remaining two holes confirmed as genuinely typed on the scan: `30.30` (`nn` in `cinnuenta`) and `01` (`j` in `jil`). Also noted cleartext `ORDENARX` and `CONTODO`.
    - **Impact once corrected:** `5757` rises from `8/12` (`66.7%`) to **`10/12` (`83.3%`)** exact words; combined `pablogonzalez1916` rises from `16/24` (`66.7%`) to **`18/24` (`75.0%`)** exact words (`145/152` → **`147/152`**, `96.7%` exact units).
- **Key, frozen hashes, replay & statistical validation (`python -B`):**
  - `key.tsv` matches the pure 4-row wraparound `JKGM` table (`01–99`, `00=?`: **100/100** signs).
  - `frozen/SHA256SUMS`: all 5/5 files match LF-normalized SHA-256 digests.
  - `docs/_replay.py pablogonzalez1916 --check` (on untouched files): `16/24` words (`66.7%`), `145/152` units (`95.4%`), `8` marked words, `0` unmarked, `0` dropped, `0` unread (`reproduces (every difference marked)`).
  - `docs/_validate.py pablogonzalez1916` (on untouched files) reproduced **`verdict: underdetermined`** verbatim: `152` read tokens (`53` types, `2.87` tokens/type, `149` letters, model `es-modern`), reading `-2.776` (polyphony `0.0`), random keys `-5.963` (`sd 0.476`, `max -4.640`, `z 6.7`, `p 0.005`, `n=200`), shuffled refit `-2.610` (`sd 0.063`, `max -2.538`, `z -2.6`, `p 1.0`, `n=6`), annealer power `-2.582`.
  - `verify_controls_1861.py` was not re-run here (requires external Project Gutenberg texts).
