# The original Dörffler key (Riksarkivet, Chifferklaver vol. 3, III:20), transcribed by Mike German

`key_original.json` is Mike German's transcription of the original key of Simon Dörffler's despatches,
"Clavis Positiva et Resolutiva mit Resident Dörfler", Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20
("1680- S. Dörfler (a=14)"), 2 pages, from an ordered copy (Riksarkivet RA-FF 2026/100525, 24 Nov 2026), transcribed by
eye from 300 dpi scans.

- **Source and licence.** Transcribed by Mike German (Steps Ventures), https://github.com/steps-re/dorffler-cipher,
  `data/key_original.json` at commit 5916c9a (24 Nov 2026), CC BY 4.0 (that repository's `LICENSE-DATA.md`). Copied
  here unchanged with his permission (PR #742, comment of 1 Dec 2026), credit "Mike German (Steps Ventures)".
- **Integrity.** sha256 `c75edf5c2b34e9442dfdc3bd050c8b578627dc32816f8923372ee134999b7db2`, the value he gave (prefix
  `c75edf5c2b34e944`) and the one of the file fetched at 5916c9a on 2 Dec 2026.
- **Content.** 334 values for the numbers 14-348 (two letter sets 14-39 and 40-65, syllables, words and names), plus
  `_source` and `_nulls` ("Mutae sunt a No. 1 usque ad 13 incl., et No. 155, deinde a Num. 349 usque ad infinitum").
  One value is marked uncertain: 344 "wester?". No image is included; the key belongs to Riksarkivet.
- **Not checked here.** No person or agent of this project has compared the transcription with the key itself (we hold
  no image of it).

## His figures, rerun here (2 Dec 2026)

`evaluation_2026-12-02.txt` is the output of his `../german2026/scripts/evaluate.py` run here on the transcription
merged with PR #742 (read-only):

```
cd research/dudout_dorffler1773/german2026
CIPHER_DATA=$PWD/transcription python3 scripts/evaluate.py ../table/TABLE-C04.json proposal/ADDITIONS.tsv ../original_key/key_original.json
```

Share of the clerk's decryption letters reproduced in order (runs of 3+ letters), against 200 shuffled keys:

| Portion | TABLE-C04 | C04 + ADDITIONS | original key | shuffled original key, mean (best) |
|---|---:|---:|---:|---:|
| test half (415 lines, 14,482 letters) | 0.716 | 0.739 | **0.758** | 0.142 (0.174) |
| fit half (828 lines) | 0.668 | 0.689 | 0.703 | 0.139 (0.174) |
| fresh lines (813 lines) | 0.730 | 0.756 | 0.775 | 0.144 (0.183) |

So his 75.8% against 73.9% on the held-out half reproduces exactly. His later re-read of the digits (75.85% to 76.32%,
244 changes) is on a newer transcription that is not in this repository and was not rerun.

## What it means for the catalogue

Catalogue 1772 (19/100, 1680-1683) and 1773 (19/102, 1686-1689) record this key in `vetting.key_held`. With the key held,
19/100-103 become candidates for a reading with the known key; no target has been opened (decision by Daniel Bourdeau,
2 Dec 2026). TABLE-C04 and the pre-registered measures C03-C06 stay as they are.
