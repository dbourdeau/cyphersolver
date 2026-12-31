# bayonne1937 — Two Basque Government Clave Bayon Telegrams of January 1937

Two bare January 1937 telegrams in *Clave Bayon* (two-figure homophonic substitution) preserved in the Archivo Histórico de Euskadi (AHE), Bilbao, read by matching **Mikel García Larragan's** published 83-pair *Clave Bayon* table ([post CDXXXVI](https://mikelgarcialarragan.blogspot.com/2026/11/criptografia-cdxxxvi-guerra-civil.html), 18 November 2026) and correcting `87 = C` across six words.

## Summary of documents

| Document | AHE address & date | Enciphered pairs | Strict words (`MGL + 87=C`) | Unmodified MGL (`87=R`) | `027942` f. 48–49 + cross (`B ∩ C`) | `027942` f. 48–49 alone | State |
|---|---|---:|---:|---:|---:|---:|---|
| [`027942_f50`](texts/027942_f50/reading.md) | `0001/027942` f. 50 (`23.6 (1)`, Badator `3431673`), 13 Jan 1937 | 155 | **25 / 28 (89.29%)** | 20 / 28 (71.43%) | 13 / 28 (46.43%) | 4 / 28 (14.29%) | `read in part` |
| [`034_05237_f1`](texts/034_05237_f1/reading.md) | `034/05237` f. 1 (`LEG 302 DOC 109 ARCH 23`, Badator `3456743`), 19–20 Jan 1937 | 79 (+2 `0` pads) | **11 / 11 (100.0%)** | 11 / 11 (100.0%) | 8 / 11 (72.73%) | 1 / 11 (9.09%) | `read` |
| **Combined** | | **234** | **36 / 39 (92.31%)** | **31 / 39 (79.49%)** | **21 / 39 (53.85%)** | **5 / 39 (12.82%)** | **`read in part`** |

## Files

- [`key.tsv`](key.tsv) and [`key.json`](key.json): Strict 84-pair *Clave Bayon* table (83 valid cells from Mikel García Larragan `CDXXXVI` plus `87 = C` established here; single-word proposals `84 = H` and `30 = Q`, unresolved `74`, and 13 unused blanks kept outside the strict map).
- `texts/027942_f50/` and `texts/034_05237_f1/`: Blind transcriptions (`transcription.txt`), unedited key outputs (`decryption.txt`), strict Spanish readings (`reading.md`), and English translations (`translation_en.md`).
- [`words.tsv`](words.tsv): Contiguous 39-word mechanical audit across all key tiers.
- [`gaps.tsv`](gaps.tsv): Scan audit of all 3 holes on `027942_f50` (`[?cuchillas]`, `[?máquina]`, `IB[74]`).
- [`replay.py`](replay.py), [`replay.json`](replay.json), [`replay.tsv`](replay.tsv), [`controls.py`](controls.py), [`controls.tsv`](controls.tsv), [`validation.tsv`](validation.tsv).
- [`NOTES.md`](NOTES.md), [`PRIOR_ART.md`](PRIOR_ART.md), [`profile.json`](profile.json), [`SHA256SUMS.txt`](SHA256SUMS.txt).

## Verification

```sh
PYTHONDONTWRITEBYTECODE=1 python3 replay.py --check
PYTHONDONTWRITEBYTECODE=1 python3 controls.py --check
```

## Credits and disclosure

- **Key (83 valid pairs):** Mikel García Larragan ([post CDXXXVI](https://mikelgarcialarragan.blogspot.com/2026/11/criptografia-cdxxxvi-guerra-civil.html), 18 November 2026).
- **Archive & contemporary clear check:** Archivo Histórico de Euskadi (`0001/027942` ff. 48–50, `034/05237` f. 1; scans cited by frame address for private study, not copied).
- **Transcriptions, `87 = C` correction, controls, and readings:** Craig Vander Galien.
- **AI disclosure:** AI models (Google Gemini, Anthropic Claude) performed the blind native-scan transcriptions, key matching, statistical controls, internal review, and packaging under Craig Vander Galien's direction. All model reviews are internal; no person has checked the figures or the readings.
