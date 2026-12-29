# Lt. Col. A. López Manzano (Veracruz) to Lt. Col. A. Quiroga (La Antigua), 21 January 1916

Status: read in part (Andrew Beling, with AI agents, 29 December 2026). 3 of 4 cipher words come straight from `key.tsv` (75.0%; 0 of 4 without settling 5 faint carbon digits via the independently recovered key, 16 of 23 tokens completely sharp on the image), 1 hole (`mañan[a]`), and 22 of 23 cipher groups (95.7%) decode without emendation. Rows M and I were found from the numbers alone, but the key was already known (next paragraph). No person has checked the scan or the reading.

**Key known before (review of PR #4975, 29 December 2026, AI agent).** Rows M and I are those of targets/columbus1916/key_disk_T2.tsv (López Manzano, March 1916; rows M, I, U, K) and of targets/caracas1915/key.tsv (January 1915; rows M, I, V, fourth row unknown), both in this repository before this telegram was read. In the first table 95 = a, which gives mañana. The sender is the same and the dates are seven weeks apart, so the telegram stands in the folder of that key (moved from `targets/quiroga1916`). The count below, 3 of 4 words, leaves 95 open; with 95 = a it is 4 of 4. Rows U and K are not tested here beyond that one number.

## Document

- **Archive:** AHSEDENA (Archivo Histórico de la Secretaría de la Defensa Nacional), Fondo Operaciones Militares, exp. `XI/481.5/317` t. 1, PDF p. 119 (stamped `114`, penciled `106`).
- **Source & pointer:** Memórica México (`sources.tsv`; no image committed). Catalogued as unread (`sin lectura`) in Bernardo Montalvo's Zenodo AHSEDENA cipher index v5, entry `N1987`.
- **The sheet:** Faint violet typed carbon copy dated `H. Veracruz á 21 de Enero de 1916.`, addressed to `C. Tte-Cnel A. Quiroga. Jefe de Estado Mayor. La Antigua.` and signed `El Tte. Cnel Jefe de E.M. A. López Manzano.` (with rubric). Twenty-three two-digit hyphenated cipher numbers sit in the body between clear Spanish sentences (`...esta tarde debió salir Cnel Sánchez.` and `Gral Palacios.- Hasta la fecha sin novedad.`). At the end of cipher line 1, `3217` is typed without an intervening hyphen between `32` and `17`.

## System and key

- **Multi-row 26-letter (no `Ñ`) shifted numerical alphabet** (`key.tsv`):
  - **Row 1 (`01–26`):** starts at `01 = m` (`m n o p q r s t u v w x y z a b c d e f g h i j k l`). Attested by 13 tokens across 9 distinct numbers (`01=m`, `02=n` for `ñ`, `06=r`, `07=s`, `15=a`, `17=c`, `19=e`, `20=f`, `23=i`).
  - **Row 2 (`27–52`):** starts at `27 = i` (`i j k l m n o p q r s t u v w x y z a b c d e f g h`). Attested by 9 tokens across 6 distinct numbers (`32=n`, `33=o`, `37=s`, `38=t`, `45=a`, `47=c`).
  - All 15 distinct attested numbers in `01–52` (22 of 23 tokens = 95.7%) satisfy this 2-parameter shift rule with zero exceptions.
- **Unmapped code `95`:** Position 6 (`95`, sitting at the final `a` of `mañan[a]`) is the only number outside `01–52`. It is either a one-digit typist slip for Row 2 `45 = a` (which occurs immediately before at position 4 and again at position 12) or a singleton Row-4 (`79–104`) code (which would place Row 4 at `79 = k`, not checkable from this telegram alone; it is the row of columbus1916 T2). Left unmapped in `key.tsv` rather than fitting a third parameter to a single token.
- **Distinct from `lopezmanzano1916`:** The repository's existing `targets/lopezmanzano1916` uses `"Clave 43"`, a different key that does not fit this telegram.
- **Worked example (last 9 tokens):**
  ```
  20 06 15 32 17 23 07 47 33
   f  r  a  n  c  i  s  c  o
  ```
  Row 1 (`01=m`): `20=f, 06=r, 15=a, 17=c, 23=i, 07=s`; Row 2 (`27=i`): `32=n, 47=c, 33=o` → *Francisco*.

## Method and controls

1. **Transcription & doubtful carbon digits:** Read from a 2x contrast-enhanced enlargement of the faint violet carbon copy on PDF p. 119 (`transcription.txt`); `3217` at the right margin of line 1 splits cleanly into `32` (`n`) and `17` (`c`). Sixteen of the 23 tokens are crisp and unambiguous (`01, 15, 02, 45, 32, 95, 19, 07, 38, 15, 06, 37, 15, 32, 17, 23, 07, 47` — 17 incl. `95`, 16 mapped); five carbon-copy digits are faint (`#12=[4/1/3]5`, `#14=[3/0/8]2`, `#15=[2/3/8]0`, `#16=[0]6`, `#23=3[3/8/6]`). Crucially, the exhaustive 676-pair search over the **16 unambiguously clear mapped tokens alone** (`manan estar ancisc`) still ranks **`(01=m, 27=i)` #1 of 676 (`z = 3.54`)**, independently establishing the key before settling those 5 faint digits into `estará Sn. Francisco` (main count: **3 of 4 words = 75.0%**; strict image-alone count without the 5 faint tokens: **0 of 4 complete words**, 16 of 23 unambiguous tokens).
2. **Exhaustive keyspace search (`control.py`):** Every `(Row 1 start, Row 2 start)` shift pair in the `26 × 26 = 676` two-row keyspace was scored on the repository's `es-modern` character 4-gram model (`lang/lm.py`):
   - Over all 22 mapped tokens (`manan` + `estarasnfrancisco`): **`(01=m, 27=i)` ranks #1 of 676** at `-2.133` vs #2 `(Z, Z)` at `-3.116` (margin `+0.983`), other 675 mean `-5.785 ± 0.883`, **`z = 4.13`**, 0/675 rivals beating.
   - Over the contiguous 17-letter straight-read tail alone (`estarasnfrancisco`, excluding `mañan[a]` entirely): **`(01=m, 27=i)` ranks #1 of 676** at `-2.516` vs #2 `(M, U)` at `-3.255` (margin `+0.739`), other 675 mean `-6.582 ± 0.960`, **`z = 4.23`**, 0/675 rivals beating.
3. **Random-key null (`control.py`):** 5,000 random 2-row 26-letter keys scored on `es-modern` 4-grams:
   - 22 mapped tokens: real `-2.133` vs null `-5.828 ± 0.897` (max `-2.491`), **`z = 4.12`**, 0/5,000 exceedances (`p = 0.0002`).
   - 17-letter tail alone: real `-2.516` vs null `-6.589 ± 1.018` (max `-2.601`), **`z = 4.00`**, 0/5,000 exceedances (`p = 0.0002`).
   - An informational 5,000-trial shuffle restricted strictly to the 15 already-high-frequency attested Spanish letters gives `z = 2.31` (24/5,000 exceedances, `p = 0.0050`).
4. **Statistical validator (`docs/_validate.py`):** `validation.tsv` has 22 mapped tokens (below the 80-letter floor of `_validate.py`), so its verdict is `too short`; the exhaustive 676-key search and random 2-row controls above carry the statistical check.
5. **Mechanical replay (`docs/_replay.py columbus1916/quiroga_1916-01-21 --check`):** Reproduces `reading.md` with 0.0% unmarked differences (`3/4` cipher words exact, `1` marked hole `mañan[a]`, `22/22` mapped units exact, `1` open code `95`).

## Reading

See `reading.md` and `translation.md`.

> H. Veracruz á 21 de Enero de 1916. C. Tte.-Cnel. A. Quiroga, Jefe de Estado Mayor, La Antigua. Sus telegramas de hoy. Mañana se manda lo que pide V.E.; esta tarde debió salir Cnel. Sánchez. **mañan[a] estará Sn. Francisco** Gral. Palacios. Hasta la fecha sin novedad. Atentamente lo saludo. El Tte. Cnel. Jefe de E.M., A. López Manzano.

`Sn. Francisco` is San Francisco de las Peñas (modern Ciudad Cardel, Veracruz), 7 km inland from La Antigua along the railway from Veracruz, matching the route and offices of the telegram. In January 1916 Constitutionalist forces in Veracruz were conducting coastal garrison operations against Felicista/anti-Carrancista bands in the La Antigua–Cardel–Jalapa corridor.

## Remaining gaps

- `mañan[a]` (position 6, code `95`) - blocker: `no-key-material`; single number outside rows 1–2 (`01–52`), either a one-digit typist slip for `45` (`a`) or an uncheckable singleton Row-4 code (`79 = k`). A second witness is columbus1916 T2 (79 = k, 95 = a); the count was not changed in the review.

## Files

- `transcription.txt`, `key.tsv`, `words.tsv`, `decode.py`, `decryption.txt`, `reading.md`, `translation.md`
- `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `control.py`, `sources.tsv`, `profile.json`, `NOTES.md`
