# dorffler1689 (p421): Simon Dörffler to King Charles XI of Sweden, Warsaw, 21 January 1689, images 421 right & 422 left–right (Riksarkivet 19/102, catalogue 1773)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. Covers **both** cipher blocks of the entire despatch: 190 code groups across 13 physical lines (`421R01`–`421R08`, `422L01`, `422R01`–`422R04`), 63 cipher words: 60 literal, 2 one-digit slips inside multi-group words (`421R04` `14` for `19` in `o[f]ficia`, `421R07` `92` for `91` in `Sch[a]nde`, both counted as read under the README rule), and **1 hole** (`421R02` `15.40.60` = `Bat` transposed for `40.15.60` = `Abt` in `[Abt] Hacki`). Read share: **62 of 63 (0.984)** (Block 1: 35/36; Block 2: 27/27 = 1.000). No digit of the transcription is altered; `decryption_1689-01-21.txt` is the deterministic output of `decode.py`.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 21 January 1689 (`Warschau d. 21 Jan: 1689` on `R0003596_00423` left).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), images `00421` right, `00422` left–right, and `00423` left (closing & signature).
  - Image 421: <https://sok.riksarkivet.se/bildvisning/R0003596_00421>
  - Image 422: <https://sok.riksarkivet.se/bildvisning/R0003596_00422>
  - Image 423: <https://sok.riksarkivet.se/bildvisning/R0003596_00423>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark 1.0 (no images committed; linked only).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are identical to `targets/dorffler1682/`.

## Prior-Print Check

Searched 15 Dec 2026: web searches for `"Dörffler" OR "Dörfler" "Baldachin" "Öhle" OR "Feuer" "1689" OR "21 Jan"` returned no published edition or transcript of this despatch.

## Comparison with Mike German's one-pass transcription (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`)

After completing the blind transcription from 1.5×–3× crops of the Riksarkivet IIIF scans, we compared all 190 groups against `p5_lines.jsonl`, correcting **7** one-pass errors:
- `421R02`: `90` → `98` (`ki` in `Hacki`)
- `421R06`: `39` → `59` (`s` in `Promessen`), `191` → `197` (`noch`)
- `421R07`: `95` → `15` (`b` in `bleiben`)
- `422L01`: `91` → `39` (`z` in `Sitz`)
- `422R01`: `43` → `42` (`c` in `Baldachin`)
- `422R03`: `101` → `18` (`e` in `Materie`)

## Contributor & Image Conditions

- Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans.
- Public Riksarkivet IIIF views only (`R0003596_00421`–`00423`, Public Domain Mark 1.0); no ordered reproductions or private agreements; no scans committed.
