# reyes1885: Bernardo Reyes to Porfirio Díaz, Nov 1885 – Apr 1886 (catalogue 1446)

Status: Read in part (`DLI.2.299.1`: 26/46 = 56.5% verified 1885-key only, 33/46 = 71.7% with `inferred`; `DLI.2.333.1`: 59/110 = 53.6% strictly held-out from `DLI.2.285.1`, 77/110 = 70.0% with `2.333.1` deduced; `DLI.4.649.1`: 40/40 = 100.0% via 1886 `KEY_FROZEN.tsv`; `DLI.2.283.1`: 11/35 = 31.4%; `DLI.2.292.1`: 6/33 = 18.2%, 7/33 = 21.2% with `inferred`).

## Cipher systems

1. **1885 Reyes–Díaz codebook (*Clave del Sr. Presidente*, Nov–Dec 1885):** Used in `DLI.2.283.1`, `DLI.2.292.1`, and `DLI.2.299.1`. Four-digit dictionary words (`1000..12036`) plus three-digit syllables (`100..420`), `qqs.`/`qq.` plural marker, and `centavos` person/tense/mood suffixes (`un centavo` = 1sg pres., `tres centavos` = 3sg pres., `quince centavos` = 3sg pret./part., `veintisiete centavos` = 3sg fut., `treinta centavos` = 3pl fut., `cuarenta y tres centavos` = subjunctive). **Distinct from the 1886 edition (`diaz1886/KEY_FROZEN.tsv`)**: 23 entries in `key_1885.tsv` conflict with `KEY_FROZEN.tsv` (e.g., `4794` = `orden` in 1885 vs. `que` in 1886; `5489` = `pues` vs. `sin`; `322` = `se` vs. `ob`), confirmed independently across `DLI.2.306.1`, `DLI.2.387.1`, `DLI.2.388.1`, `DLI.3.452.1`, `DLI.3.455.1`, and `DLI.3.535.1`. Because the two editions differ, `scripts/replay_1446.py` never applies `KEY_FROZEN.tsv` to the 1885 documents.
2. **Cervantes two-digit homophonic substitution (`1..86`):** Used in `DLI.2.333.1` (18 Nov 1885) and seeded from `DLI.2.285.1` (10 Nov 1885, Julio M. Cervantes to Bernardo Reyes, with contemporary *Traducción*).
3. **1886 Díaz–Reyes codebook:** `DLI.4.649.1` (15 Apr 1886) uses the 1886 codebook and decodes 40/40 (100.0%) body code groups with `targets/diaz1886/KEY_FROZEN.tsv` (excluding the date header year `1886`).

## Key sources

`key_1885.tsv` separates evidence tiers (`high`, `medium`, `inferred`, `doubtful`). Grounded entries come from contemporary bilingual/translated siblings on CEHM-Carso (`DLI.2.284.1`, `DLI.2.293.1`, `DLI.2.300.1`, `DLI.2.306.1`, `DLI.2.387.1`, `DLI.2.388.1`, `DLI.2.400.1`, `DLI.3.452.1`, `DLI.3.455.1`, `DLI.3.535.1`). `scripts/replay_1446.py` reports 1885-only `high+medium` coverage separately from `+inferred`, and reports `DLI.2.333.1` held-out (`DLI.2.285.1`-only) coverage separately from `+2.333.1 deduced`.

## Remaining gaps

- `DLI.2.283.1` remains at 11/35 (31.4%) on `key_1885.tsv` alone; lacks the syllable proper-name and 5-digit dictionary slots (`11823`, `11448`, `5181`, `5420`, `366-250-310-312-110`).
- `DLI.2.292.1` remains at 6/33 (18.2%) on `key_1885.tsv` alone; key missing tokens are `4713` (3x), `11400`, `11725`, `12036`, `6557`, `6901`, `3119`.
- `DLI.2.299.1` leaves 20 verified-tier tokens open (7 have `inferred` proposals; 13 remain completely open, including `11754`, `4818`, `9503`, `1900`, `2311`, `1144`).
- `DLI.2.333.1` leaves 51/110 digits unmapped by `DLI.2.285.1` alone (33/110 after adding `2.333.1` deductions), and `5` (`l` in `aprehenderlo`) conflicts with `4.38.39.3.30.31.5.28.6` (`informado` vs. `informe de`).

## Transcription doubts

- `DLI.2.299.1`: `Cisneros` is written `137-318-264-315-318` in line 2 and `137-318-164-315-318` in line 3 (`264` vs. `164` is either a clerk's digit slip or a second homophone for `ne`).
- `key_1885.tsv`: `4548` (`lugar`, from earlier reading) is marked `doubtful` because alphabetical neighbours `4467` (`modificado`) and `4526` (`movimiento`) place `4548` in the `m` range.

## Escalation

- Further gains on `DLI.2.283.1` and `DLI.2.292.1` require locating additional Nov–Dec 1885 *Clave del Sr. Presidente* cipher-translation pairs outside `DLI.2.200–400` and `DLI.3.440–544`.
