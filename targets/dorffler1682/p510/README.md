# dorffler1689 (p510): Simon Dörffler to King Charles XI of Sweden, Warsaw, 20 May 1689, image 510 right (Riksarkivet 19/102, catalogue 1773)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. 182 code groups across 10 physical lines (`R01`–`R10`), 59 cipher words: 56 literal as the key gives them, 3 one-digit slips inside multi-group words (`331.18` *eine*, `114.60.92.18` *nothen*, `123.156.214` *wiederumb*). Under the README one-digit-slip rule: **59 of 59 (1.000)**; if `331.18` (*eine* vs. the clerk's *von Pohlen eine*) is counted strictly as a hole: **58 of 59 (0.983)**. No digit of the transcription is altered; `decryption_1689-05-20.txt` is the deterministic output of `decode.py`.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 20 May 1689 (`Warschau d 20. Maji 1689.` on `R0003596_00511` right).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), image `00510` (right-hand page; clear continuation and dated signature on `00511` left and right).
  - Image 510: <https://sok.riksarkivet.se/bildvisning/R0003596_00510>
  - Image 511: <https://sok.riksarkivet.se/bildvisning/R0003596_00511>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark 1.0 (no images committed; linked only).
- **Contemporary witness:** A pale Stockholm chancery interlinear decipherment stands above lines `R01`–`R08` (with the gloss for `R09`–`R10`, *von seiner reijse so lange zuruck gehalten hat*, compressed above `R08` and separated by a horizontal rule). It was not used to decide the digits; compared afterwards, it agrees word for word except at `331.18` (where the clerk read `331` literally as *von Pohlen* and expanded `18` to *eine*) and `317` after `inscio` (where the clerk wrote *Rege* for Dörffler's *König*).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are identical to `targets/dorffler1682/`.

## Prior-Print Check

Searched 15 Dec 2026: web searches for `"Dörffler" OR "Dörfler" "Marienburg" "1689" "inscio" OR "Bahrschaft" OR "Geldmittel" OR "20. Maji"` returned no published edition or transcript.

## Comparison with Mike German's one-pass transcription (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`)

After completing the blind transcription from the 4094×2892 Riksarkivet IIIF scan and checking 3× zoomed crops of the three slip positions, we compared all 182 groups against Mike German's automated/one-pass transcription in `p5_lines.jsonl`. Both transcriptions agree on all three genuine scribal slips in Dörffler's ink (`331` at `R02` end, `18` in `nothee` on `R06`, `123` in `riderumb` on `R08`). Our blind visual reading corrects eight one-pass errors in `p5_lines.jsonl`:

| Position | `p5_lines.jsonl` | This transcription (verified on 2×/3× crop) | Decoded value |
|---|---|---|---|
| `R02` g03 | `200` | `209` | `ver` (*verwichnen*) |
| `R04` g01 | `23` | `22` | `h` (*Bahrschaft*) |
| `R04` g11 | `199` | `195` | `nach` (*nach Marienburg*) |
| `R05` g12 | `16` | `15` | `b` (*Durchtreibung*) |
| `R06` g13 | `104` | `114` | `no` (*nothen*) |
| `R07` g07 | `173` | `73` | `ci` (*inscio*) |
| `R07` g13 | `91` | `21` | `g` (*angegriffen*) |
| `R08` g09–10 | `320.132` | `32.152` | `r.bey` (*herbey*) |

## Contributor & Image Conditions

- Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans.
- Public Riksarkivet IIIF views only (`R0003596_00510`, `R0003596_00511`, Public Domain Mark 1.0); no ordered reproductions or private agreements; no scans committed.
