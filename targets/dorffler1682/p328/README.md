# dorffler1688 (p328): Simon Dörffler to King Charles XI of Sweden, Warsaw, 9 July 1688, image 328 right (Riksarkivet 19/102, catalogue 1773)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. 156 code groups across 10 physical lines (`R01`–`R10`), **51 of 51 cipher words (1.000)** literal as the key gives them, with zero enciphering slips and zero holes. No digit of the transcription is altered; `decryption_1688-07-09.txt` is the deterministic output of `decode.py`.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 9 July 1688 (`Warschau d 9 Julij 1688` on `R0003596_00329` right).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), image `00328` (right-hand page; clear continuation and dated signature on `00329` left and right).
  - Image 328: <https://sok.riksarkivet.se/bildvisning/R0003596_00328>
  - Image 329: <https://sok.riksarkivet.se/bildvisning/R0003596_00329>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark 1.0 (no images committed; linked only).
- **Contemporary witness:** A pale Stockholm chancery interlinear decipherment stands above lines `R01`–`R06` (with the gloss for `R07`–`R10` compressed above `R05`–`R06` and separated by horizontal rules). It was not used to decide the digits and agrees word for word.

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are identical to `targets/dorffler1682/`. Note that `223` (`wie`) appears in `R09` (`wie weit`), independently confirming `key_corrections.tsv`.

## Prior-Print Check

Searched 15 Dec 2026: web searches for `"Dörffler" OR "Dörfler" "Curland" OR "Kurland" "Lehnsherrn" "recognosciren" 1688 OR 1689` returned no published edition or transcript of this despatch.

## Comparison with Mike German's one-pass transcription (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`)

After completing the blind transcription from the 3976×2692 Riksarkivet IIIF scan (all 156 groups decoding literally on the very first pass), we compared it against `p5_lines.jsonl`. Our blind reading corrects 12 one-pass errors in `p5_lines.jsonl` (spurious `96` on `R01`; `102`→`188` on `R03`; `37`→`87`, `177`→`17`, `309`→`209`, `201`→`101` on `R04`; `105`→`185` on `R05`; `170.10.2"28`→`178.18.28` on `R08`; `20.170`→`28.178` on `R10`).

## Contributor & Image Conditions

- Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans.
- Public Riksarkivet IIIF views only (`R0003596_00328`, `R0003596_00329`, Public Domain Mark 1.0); no ordered reproductions or private agreements; no scans committed.
