# `diaz1886` Extension (Catalogue 1460): 25 Additional Telegrams (1889–1909) & 61 New Key Entries

This folder extends `targets/diaz1886` (DECODE Catalogue 1460, CEHM-Carso Fondo DLI — *Archivo del General Bernardo Reyes*) beyond the nine 1886 telegrams in `../NOTES.md`.

## Key Findings

1. **23-Year Key Continuity (1886–1909)**: Applying `../KEY_FROZEN.tsv` (673 entries) directly to **25** previously unread Díaz / Chousal → Reyes telegrams marked *"Sin traducción"* spanning **1889–1909** (including the July 1909 Reyes political crisis) decodes **`1,234 / 1,495` code tokens (`82.5%`)** with zero modifications.
2. **61 Alphabetically Verified New Key Entries (`new_keys.tsv`)**: Context + strict alphabetical bounds against `../KEY_FROZEN.tsv` recover **61 new dictionary and syllable entries** (`0` monotonicity violations, verified by `scripts/decode_and_verify.py`), raising mechanical coverage across all 25 telegrams to **`1,321 / 1,495` (`88.4%`)**.
3. **4 Secondary-Key Telegrams Catalogued Separately (`alt_keys_catalog.md`)**: Four inspected telegrams (`DLI.25.4925.1`, `28.5406.1`, `34.6603.1`, `34.6727.1`) use separate 2-digit or 3-digit cipher systems and are documented separately as unsolved.

## Contents

- [`sources.tsv`](sources.tsv): Archive metadata and direct CEHM-Carso `visor.cehm.org.mx` URLs for all 29 catalogued telegrams (no archive images are committed).
- [`new_keys.tsv`](new_keys.tsv): 61 proposed new *Clave del Sr. Presidente* entries with source telegrams, context, and alphabetical bounds.
- [`texts/`](texts/): Complete raw transcriptions (`*_transcription.txt`) and unedited mechanical decryptions (`*_decryption.txt`, showing both `KEY_FROZEN.tsv` alone and `+ new_keys.tsv`) for all 25 *Clave del Sr. Presidente* telegrams.
- [`readings_es_en.md`](readings_es_en.md): Coherent Spanish plaintexts, English translations, and brief historical context for all 25 telegrams, with all unresolved gaps marked honestly in place.
- [`alt_keys_catalog.md`](alt_keys_catalog.md): Raw transcriptions and statistical profiles of the 4 secondary-key (unsolved) telegrams.
- [`scripts/decode_and_verify.py`](scripts/decode_and_verify.py): Standalone verification script checking `0` monotonicity violations against `../KEY_FROZEN.tsv` and reproducing all 25 coverage figures.

## Summary Table (25 *Clave del Sr. Presidente* Telegrams)

| DLI | Date | Correspondents | `KEY_FROZEN` | `+ new_keys` | Notes |
| :--- | :--- | :--- |---:|---:| :--- |
| `DLI.10.1881.1` | 1889-06-07 | Chousal → Reyes | 3/4 (75.0%) | 4/4 (100.0%) | Personal/official request |
| `DLI.10.1904.1` | 1889-06-22 | Díaz → Reyes | 69/81 (85.2%) | 74/81 (91.4%) | 300-peso allowance & Pepe Valle |
| `DLI.10.1945.1` | 1889-08-28 | Díaz → Reyes | 58/61 (95.1%) | 59/61 (96.7%) | Basaldúa & Garza Ayala loyalty |
| `DLI.11.2057.1` | 1889-12-12 | Chousal → Reyes | 2/3 (66.7%) | 3/3 (100.0%) | Official presidential acceptance |
| `DLI.12.2279.1` | 1890-06-10 | Díaz → Reyes | 81/110 (73.6%) | 84/110 (76.4%) | Legal proceedings under state law |
| `DLI.12.2349.1` | 1890-06-30 | Díaz → Reyes | 31/36 (86.1%) | 32/36 (88.9%) | Sandoval case & Pierce expenses |
| `DLI.12.2355.1` | 1890-07-02 | Díaz → Reyes | 37/44 (84.1%) | 39/44 (88.6%) | Martínez associates & firmness |
| `DLI.12.2364.1` | 1890-07-04 | Díaz → Reyes | 141/168 (83.9%) | 150/168 (89.3%) | 3-page Ruiz Sandoval / Ulúa federal jurisdiction |
| `DLI.12.2380.1` | 1890-07-08 | Chousal → Reyes | 5/5 (100.0%) | 5/5 (100.0%) | Awaiting confidential dispatch |
| `DLI.12.2399.1` | 1890-07-14 | Díaz → Reyes | 7/10 (70.0%) | 10/10 (100.0%) | Apprehension of smugglers |
| `DLI.13.2446.1` | 1890-07-31 | Díaz → Reyes | 37/47 (78.7%) | 37/47 (78.7%) | Coachman pecuniary compensation |
| `DLI.13.2466.1` | 1890-08-18 | Díaz → Reyes | 11/12 (91.7%) | 12/12 (100.0%) | Néstor Jiménez definitive result |
| `DLI.14.2648.1` | 1891-03-11 | Díaz → Reyes | 119/148 (80.4%) | 130/148 (87.8%) | U.S. Sec. Blaine & M. Romero on Texas extradition |
| `DLI.15.2807.1` | 1891-10-24 | Díaz → Reyes | 5/5 (100.0%) | 5/5 (100.0%) | Iglesias / churches notice |
| `DLI.15.2821.1` | 1891-10-31 | Díaz → Reyes | 6/6 (100.0%) | 6/6 (100.0%) | Approval of Reyes's measures |
| `DLI.19.3627.1` | 1893-XX-25 | Díaz → Reyes | 255/322 (79.2%) | 273/322 (84.8%) | 4-page Coahuila crisis (Garza Galán, Naranjo, Madero) |
| `DLI.24.4649.1` | 1895-11-11 | Díaz → Reyes | 62/72 (86.1%) | 68/72 (94.4%) | Abolition of *alcabalas* (July 1896) |
| `DLI.26.5126.1` | 1897-09-19 | Chousal → Reyes | 10/13 (76.9%) | 11/13 (84.6%) | Presidential approval |
| `DLI.27.5326.1` | 1898-XX-01 | Díaz → Reyes | 55/61 (90.2%) | 57/61 (93.4%) | District judgeship (Lombardo, Fenochio, Roel) |
| `DLI.28.5445.1` | 1898-12-21 | Díaz → Reyes | 31/37 (83.8%) | 36/37 (97.3%) | Mailing *tridigistina* medicine box |
| `DLI.29.5621.1` | 1899-10-02 | Chousal → Reyes | 16/22 (72.7%) | 18/22 (81.8%) | Battalion relocation |
| `DLI.35.6948.1` | 1904-08-22 | Díaz → Reyes | 20/21 (95.2%) | 21/21 (100.0%) | Missing 2nd & 5th district electoral files |
| `DLI.35.6966.1` | 1904-09-26 | Díaz → Reyes | 39/52 (75.0%) | 40/52 (76.9%) | Official record on federal matter |
| `DLI.39.7706.1` | 1909-07-02 | Díaz → Reyes | 81/92 (88.0%) | 86/92 (93.5%) | 1909 Reyes Crisis (González Cosío, *El Imparcial*) |
| `DLI.39.7720.1` | 1909-07-XX | Díaz → Reyes | 53/63 (84.1%) | 61/63 (96.8%) | 1909 Reyes Crisis (clubs, press commentary) |
| **Total (25)** | **1889–1909** | — | **1,234/1,495 (82.5%)** | **1,321/1,495 (88.4%)** | **61 new keys, 0 order violations** |

## Honest Caveats
- None of the 61 proposed entries in `new_keys.tsv` has yet been cross-checked against contemporary plaintext drafts in CEHM-Carso; they are proposed reconstructions from alphabetical bounds + Spanish syntax (`decode_and_verify.py` verifies strict alphabetical monotonicity).
- All unresolved tokens and doubtful pencil digits (notably in 4-page `DLI.19.3627.1`) remain marked as holes in `texts/` and `readings_es_en.md`.
