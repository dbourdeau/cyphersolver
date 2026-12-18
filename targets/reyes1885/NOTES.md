# reyes1885: Bernardo Reyes to Porfirio Díaz, Nov 1885 (catalogue 1446)

Status: in progress (`DLI.2.283.1`: 27/35 = 77.1% verified via `key_1885.tsv` + parallel clear minute `DLI.2.283.2`; `DLI.2.299.1`: 26/46 = 56.5% verified, 33/46 = 71.7% with `inferred`; `DLI.2.292.1`: 6/33 = 18.2% verified; `DLI.2.333.1` separate Cervantes 2-digit key: 2 cipher words read, 59/110 digits held out; `DLI.4.649.1` excluded as an 1886 `diaz1886` training pair with clear draft `DLI.4.648.1`).

## Cipher systems

1. **1885 Reyes–Díaz codebook (*Clave del Sr. Presidente*, Nov–Dec 1885):** Used in `DLI.2.283.1`, `DLI.2.292.1`, and `DLI.2.299.1`. Four- and five-digit dictionary/proper-name codes (`1000..12036`) plus three-digit syllables (`100..420`), `qqs.`/`qq.` plural marker, and `centavos` person/tense/mood suffixes (`un centavo` = 1sg pres., `tres centavos` = 3sg pres., `quince centavos` = 3sg pret./part., `veintisiete centavos` = 3sg fut., `treinta centavos` = 3pl fut., `cuarenta y tres centavos` = subjunctive). **Distinct from the 1886 edition (`diaz1886/KEY_FROZEN.tsv`)**: 23 entries in `key_1885.tsv` conflict with `KEY_FROZEN.tsv` (e.g., `4794` = `orden` in 1885 vs. `que` in 1886; `5489` = `pues` vs. `sin`; `322` = `se` vs. `ob`), confirmed independently across `DLI.2.306.1`, `DLI.2.387.1`, `DLI.2.388.1`, `DLI.3.452.1`, `DLI.3.455.1`, and `DLI.3.535.1`. `scripts/replay_1446.py` never applies `KEY_FROZEN.tsv` to the 1885 documents.
2. **Cervantes two-digit homophonic substitution (`1..86`, separate key):** Used in `DLI.2.333.1` (18 Nov 1885, Julio M. Cervantes to Reyes) and seeded from `DLI.2.285.1` (10 Nov 1885, Cervantes to Reyes, with contemporary *Traducción*). Kept as a separate document with word-level counts (currently 2 cipher words read: *aprehendasele*, *aprehenderlo*).
3. **Excluded 1886 item (`DLI.4.649.1`):** Uses the 1886 codebook and has an existing word-for-word clear draft in `DLI.4.648.1` (15 Apr 1886), which was already used to build `targets/diaz1886/KEY_FROZEN.tsv`. It is cited in `sources.tsv` and `PRIOR_ART.md` and excluded from `reyes1885` counts.

## Key sources and neighbouring-record checks

- Grounded 1885 entries in `key_1885.tsv` come from contemporary bilingual/translated siblings on CEHM-Carso (`DLI.2.283.2`, `DLI.2.284.1`, `DLI.2.293.1`, `DLI.2.300.1`, `DLI.2.306.1`, `DLI.2.387.1`, `DLI.2.388.1`, `DLI.2.400.1`, `DLI.3.452.1`, `DLI.3.455.1`, `DLI.3.535.1`).
- **Parallel clear version of `DLI.2.283.1`:** `DLI.2.283.2` (`http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/2/283/2/DLI.2.283.2.0001.jpg`) is a clear Spanish version of the main paragraph (*Treviño*, *Villarreal* = `366-250-310-312-110`, *política* = `5181`, *proponer* = `5420`, *elementos* = `2330`, *guardar* = `3173`, *detrás* = `2049`, *interino* = `3689`, *simpatía* = `6369`, *conferencia* = `1446`), raising `DLI.2.283.1` from 11/35 (31.4%) to 27/35 (77.1%).
- **Neighbouring records checked for `DLI.2.292.1` and `DLI.2.299.1`:** Probed `DLI.2.292.2`, `DLI.2.292.3`, `DLI.2.299.2`, and `DLI.2.299.3` on CEHM — all return 404 (no `.2`/`.3` sub-records exist). Adjacent records `DLI.2.291.1`, `2.293.1`, `2.298.1`, `2.300.1` were also inspected (`2.293.1` and `2.300.1` are used in `key_1885.tsv`; `2.291.1` is a 2-digit cipher; `2.298.1` is a brief clear receipt).

## Remaining gaps

- `DLI.2.283.1`: 8/35 tokens remain open (`251`, `144`, `297`, `311` in line 1; `337`, `112` in *á todo costa/trance*; `11448`; `454`). Blocker: `open-codes`.
- `DLI.2.292.1`: 27/33 tokens remain open (`4713` 3x, `11400`, `11725`, `12036`, `6557`, `6901`, `3119`, etc.). Blocker: `open-codes`.
- `DLI.2.299.1`: 20/46 verified-tier tokens remain open (7 have `inferred` proposals; 13 remain open, including `11754`, `4818`, `9503`, `1900`, `2311`, `1144`). Blocker: `open-codes`.
- `DLI.2.333.1`: 6 of 8 cipher groups (75 digits) remain unread under Cervantes's 2-digit homophonic key, and `5` (`l` in `aprehenderlo`) conflicts with `4.38.39.3.30.31.5.28.6`. Blocker: `insufficient-ciphertext`.

## Transcription doubts

- `DLI.2.299.1`: `Cisneros` is written `137-318-264-315-318` in line 2 and `137-318-164-315-318` in line 3 (`264` vs. `164` is either a clerk's digit slip or a second homophone for `ne`).
- `DLI.2.299.1`: Margin note *"acabará"* sits above `1024.- 4783` (`oposición`), leaving the exact syntax of that clause uncertain.
- `key_1885.tsv`: `4548` (`lugar`, from earlier reading) is marked `doubtful` because alphabetical neighbours `4467` (`modificado`) and `4526` (`movimiento`) place `4548` in the `m` range.

## Escalation

- [x] siblings: swept CEHM `DLI.2.200–400` and `DLI.3.440–544` (~190 scans) plus `.2`/`.3` sub-records (`2.283.2` found; `2.292.2`/`2.299.2` returned 404).
- [x] clear-pages: used `DLI.2.283.2`, `2.284.1`, `2.293.1`, `2.300.1`, `2.306.1`, `2.387.1`, `2.388.1`, `2.400.1`, `3.452.1`, `3.455.1`, `3.535.1` (and `2.285.1` for Cervantes's 2-digit key).
- [x] known-keys: tested `targets/diaz1886/KEY_FROZEN.tsv`; confirmed 23 conflicts proving the 1885 codebook is a distinct edition.
- [ ] physical: locating the 1885 edition of the *Clave del Sr. Presidente* or additional Nov–Dec 1885 cipher-translation pairs outside `DLI.2.200–400` / `DLI.3.440–544` is needed to close the remaining codes in `2.292.1` and `2.299.1`.
