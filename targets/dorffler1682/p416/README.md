# dorffler1689 (p416): Simon Dörffler to King Charles XI of Sweden, Warsaw, 7 January 1689, image 416 right (Riksarkivet 19/102, catalogue 1773)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. 224 code groups across 14 physical lines (`R01`–`R14`), 75 cipher words: 73 literal as the key gives them, 1 one-digit slip inside a multi-group word (`R02` `224` for `124` in `anhe[ro]`, counted as read under the README rule), and 1 hole (`R05` `ver[sprochen]e`, where Dörffler wrote clear `sprochen`, crossed it out, and omitted its cipher groups). Read share: **74 of 75 (0.987)**. No digit of the transcription is altered; `decryption_1689-01-07.txt` is the deterministic output of `decode.py`.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 7 January 1689 (`Warschau d 7 Jan: 1689` on `R0003596_00417` left).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), image `00416` (right-hand page; clear closing and dated signature on `00417` left).
  - Image 416: <https://sok.riksarkivet.se/bildvisning/R0003596_00416>
  - Image 417: <https://sok.riksarkivet.se/bildvisning/R0003596_00417>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark 1.0 (no images committed; linked only).
- **Contemporary witness:** A pale Stockholm chancery interlinear decipherment stands above lines `R01`–`R14`. It was not used to decide the digits; compared afterwards, it agrees throughout in sense (glossing `arcana Gallicae machinationis` loosely as *arcana Gallica et machinationes*).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are identical to `targets/dorffler1682/`.

## Prior-Print Check

Searched 15 Dec 2026: web searches for `"Dörffler" OR "Dörfler" "Hacki" "Sarnowski" OR "Cuypercroon" OR "arcana Gallicae" 1689` returned no published edition or transcript of this despatch.

## Comparison with Mike German's one-pass transcription (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`)

After completing the blind transcription from the 3870×2672 Riksarkivet IIIF scan and checking 3× zoomed crops of `R02`, `R03`, and `R05`, we compared all 224 groups against `p5_lines.jsonl`. Both transcriptions agree on `224` at `R02` g08 (*anhe[ro]*) and the missing `sprochen` on `R05`. Our blind reading corrects six one-pass errors in `p5_lines.jsonl`:

| Position | `p5_lines.jsonl` | This transcription | Decoded value |
|---|---|---|---|
| `R02` g01 | `158` | `156` | `der` (*der Reyse*) |
| `R03` g02 | `28` | `58` | `r` (*verspricht*) |
| `R03` g08 | `29"` | `295` | `ekmt` (*E. K. Mt.*) |
| `R08` g11 | `16` | `18` | `e` (*Intriguen*) |
| `R09` g05 | `48` | `40` | `a` (*allem*) |
| `R14` g03 | `157` | `151` | `auss` (*aussrichten*) |

## Contributor & Image Conditions

- Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans.
- Public Riksarkivet IIIF views only (`R0003596_00416`, `R0003596_00417`, Public Domain Mark 1.0); no ordered reproductions or private agreements; no scans committed.
