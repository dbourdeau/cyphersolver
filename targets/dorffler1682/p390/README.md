# dorffler1683 (p390): Simon Dörffler to King Charles XI of Sweden, Warsaw, 25 June 1683, image 390 right (Riksarkivet 19/100, catalogue 1772)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. 121 code groups across 9 physical lines (`R01`–`R09`, two cipher passages), **35 of 35 cipher words (1.000)** literal as the key gives them with zero digit slips and zero holes (34 of 35 = 0.971 if loanword *Negotiante* without German accusative `-n` is counted strictly). 100% self-contained on `00390` right. No digit of the transcription is altered; `decryption_1683-06-25.txt` is the deterministic output of `decode.py`.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 25 June 1683 (`Wars. d. 25. Junij 1683.` on `R0003594_00391` left).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), image `00390` (right-hand page; clear opening on `00390` left, clear closing & signature on `00391` left).
  - Image 390: <https://sok.riksarkivet.se/bildvisning/R0003594_00390>
  - Image 391: <https://sok.riksarkivet.se/bildvisning/R0003594_00391>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003594/manifest>
  - Licence: Riksarkivet Public Domain Mark 1.0 (no images committed; linked only).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are identical to `targets/dorffler1682/`. Note that `223` (`wie`) appears in `R08` (`wiedrigen`), independently confirming `key_corrections.tsv`.

## Prior-Print Check

Searched 15 Dec 2026: web searches for `"Dörffler" OR "Dörfler" "Chwalkowski" "Espion" OR "Welling" 1683` returned no published edition or transcript of this despatch.

## Comparison with Mike German's one-pass transcription (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`)

After completing the blind transcription and 3× ink verification, we compared all 121 groups against `p5_lines.jsonl`, correcting 2 one-pass errors:
- `R02`: `231` (`ein`) → `261` (`brandenburg`) in `Brandenburgschen`
- `R06`: `23` (`i`) → `123` (`ri`) in `verrichtet`

## Contributor & Image Conditions

- Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans.
- Public Riksarkivet IIIF views only (`R0003594_00390`, `R0003594_00391`, Public Domain Mark 1.0); no ordered reproductions or private agreements; no scans committed.
