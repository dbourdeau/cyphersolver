# reyes1885: Bernardo Reyes to Porfirio Díaz, Nov 1885 (catalogue 1446)

Status: in progress (word-level verified counts via `key_1885.tsv`: `DLI.2.283.1` 10/19 = 52.6%, 9 holes; `DLI.2.299.1` 15/33 = 45.5%, 18 holes; `DLI.2.292.1` 6/33 = 18.2%, 27 holes; total 31/85 = 36.5% across the three 1885 codebook telegrams; `DLI.2.333.1` separate Cervantes 2-digit key: 2 cipher words read, 59/110 digits held out; `DLI.4.649.1` excluded as an 1886 `diaz1886` training pair with clear draft `DLI.4.648.1`).

## Cipher systems

1. **1885 Reyes–Díaz codebook (*Clave del Sr. Presidente*, Nov–Dec 1885):** Used in `DLI.2.283.1`, `DLI.2.292.1`, and `DLI.2.299.1`. Four- and five-digit dictionary/proper-name codes (`1000..12036`) plus three-digit syllables (`100..420`, joined into single words when spelling names or words), `qqs.`/`qq.` plural marker, and `centavos` person/tense/mood suffixes (`un centavo` = 1sg pres., `tres centavos` = 3sg pres., `quince centavos` = 3sg pret./part., `veintisiete centavos` = 3sg fut., `treinta centavos` = 3pl fut., `cuarenta y tres centavos` = subjunctive). **Distinct from the 1886 edition (`diaz1886/KEY_FROZEN.tsv`)**: 23 entries in `key_1885.tsv` conflict with `KEY_FROZEN.tsv` (e.g., `4794` = `orden` in 1885 vs. `que` in 1886; `5489` = `pues` vs. `sin`; `322` = `se` vs. `ob`). Neither `replay.py` nor `scripts/replay_1446.py` applies `KEY_FROZEN.tsv` to the 1885 documents.
2. **Cervantes two-digit homophonic substitution (`1..86`, separate key):** Used in `DLI.2.333.1` (18 Nov 1885, Julio M. Cervantes to Reyes) and seeded from `DLI.2.285.1` (10 Nov 1885, Cervantes to Reyes, with contemporary *Traducción*). Kept as a separate document with word-level counts (currently 2 cipher words read: *aprehendasele*, *aprehenderlo*).
3. **Excluded 1886 item (`DLI.4.649.1`):** Uses the 1886 codebook and has an existing word-for-word clear draft in `DLI.4.648.1` (15 Apr 1886), which was already used to build `targets/diaz1886/KEY_FROZEN.tsv`. It is cited in `sources.tsv` and `PRIOR_ART.md` and excluded from `reyes1885` counts.

## Key sources and neighbouring-record checks

- Grounded 1885 entries in `key_1885.tsv` come from contemporary bilingual/translated siblings on CEHM-Carso (`DLI.2.283.2`, `DLI.2.284.1`, `DLI.2.293.1`, `DLI.2.300.1`, `DLI.2.306.1`, `DLI.2.387.1`, `DLI.2.388.1`, `DLI.2.400.1`, `DLI.3.452.1`, `DLI.3.455.1`, `DLI.3.535.1`).
- **Parallel clear version of `DLI.2.283.1`:** `DLI.2.283.2` (`http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/2/283/2/DLI.2.283.2.0001.jpg`) is a clear Spanish version of the main paragraph confirming `11823` (*Treviño*), `366-250-310-312-110` (*Villarreal*), `5181` (*política*), `5420` (*proponer*), `2330` (*elementos*), and `2049` (*detrás*). Five nearby codes whose exact wording differs from `DLI.2.283.2` (`1446` `{conferencia}`, `3173` `{guardar}` vs. clear *conservar*, `3689` `{interino}`, `6369` `{simpatía}`, and `4945` `{parapeto}` after *en*) are marked `inferred` in `key_1885.tsv` and counted as holes.
- **Neighbouring records checked for `DLI.2.292.1` and `DLI.2.299.1`:** Probed `DLI.2.292.2`, `DLI.2.292.3`, `DLI.2.299.2`, and `DLI.2.299.3` on CEHM — all return 404 (no `.2`/`.3` sub-records exist). Adjacent records `DLI.2.291.1`, `2.293.1`, `2.298.1`, `2.300.1` were also inspected.

## Verification

- `python docs/_replay.py reyes1885 --check` against unedited `decryption.txt`: `units 54: exact 54 (100.0%), unmarked 0 (0.0%), result: reproduces (every difference marked)`.
- `python targets/reyes1885/scripts/replay_1446.py`: reproduces exact word-level counts (`10/19`, `6/33`, `15/33`, total `31/85 = 36.5%`) and `DLI.2.333.1` word/digit counts.

## Remaining gaps

- `DLI.2.283.1`: 9/19 cipher words remain open (`251-364-N-144-366-243-297-311`, `337-112-135`, `11448`, `454`, plus the 5 `inferred` proposals `1446`, `3173`, `3689`, `6369`, `4945`). Blocker: `open-codes`.
- `DLI.2.292.1`: 27/33 cipher words remain open (`4713` 3x, `11400`, `11725`, `12036`, `6557`, `6901`, `3119`, etc.). Blocker: `open-codes`.
- `DLI.2.299.1`: 18/33 cipher words remain open (including `11754`, `4818`, `9503`, `1900`, `2311`, `1144`, `137-318-164-315-318`, `251-266`, `243-255-297-395-318`, plus `inferred` proposals). Blocker: `open-codes`.
- `DLI.2.333.1`: 6 of 8 cipher words (75 digits) remain unread under Cervantes's 2-digit homophonic key, and `5` (`l` in `aprehenderlo`) conflicts with `4.38.39.3.30.31.5.28.6`. Blocker: `too-short`.

## Transcription doubts

- `DLI.2.283.1`: The first `Villarreal` syllable chain on the scan shows a struck-through/corrected numeral sequence before resolving to `366-250-310-312-110` (matching the clean second occurrence of `366-250-310-312-110` later in the same paragraph).
- `DLI.2.299.1`: `Cisneros` is written `137-318-264-315-318` in line 2 and `137-318-164-315-318` in line 3 (`264` vs. `164` is either a clerk's digit slip or a second homophone for `ne`).
- `DLI.2.299.1`: Margin note *"acabará"* sits above `1024.- 4783` (`oposición`), leaving the exact syntax of that clause uncertain.
- `key_1885.tsv`: `4548` (`lugar`, from earlier reading) is marked `doubtful` because alphabetical neighbours `4467` (`modificado`) and `4526` (`movimiento`) place `4548` in the `m` range.

## Escalation

- [x] siblings: swept CEHM `DLI.2.200–400` and `DLI.3.440–544` (~190 scans) plus `.2`/`.3` sub-records (`2.283.2` found; `2.292.2`/`2.299.2` returned 404).
- [x] clear-pages: used `DLI.2.283.2`, `DLI.2.284.1`, `DLI.2.293.1`, `DLI.2.300.1`, `DLI.2.306.1`, `DLI.2.387.1`, `DLI.2.388.1`, `DLI.2.400.1`, `DLI.3.452.1`, `DLI.3.455.1`, `DLI.3.535.1` (and `2.285.1` for Cervantes's 2-digit key).
- [x] known-keys: tested `targets/diaz1886/KEY_FROZEN.tsv`; confirmed 23 conflicts proving the 1885 codebook is a distinct edition.
- [ ] physical: locating the 1885 edition of the *Clave del Sr. Presidente* or additional Nov–Dec 1885 cipher-translation pairs outside `DLI.2.200–400` / `DLI.3.440–544` is needed to close the remaining codes in `2.292.1` and `2.299.1`.
