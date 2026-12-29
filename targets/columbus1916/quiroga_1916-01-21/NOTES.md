# Lt. Col. A. López Manzano (Veracruz) to Lt. Col. A. Quiroga (La Antigua), 21 January 1916

Status: **read** (Andrew Beling, with AI agents, 29 December 2026). **4 of 4 cipher words come straight from `key.tsv` (100.0%)**, 0 holes, and **23 of 23 cipher groups (100.0%)** decode without emendation (`mañana estará Sn. Francisco`). From the image alone without settling the 5 faint carbon digits via the independently known key, **1 of 4 complete words (25.0%, *mañana*, 6/6 groups legible)** and **18 of 23 crisp tokens** are read directly on the scan. Rows M and I were found from the numbers alone, and applying the already-known `columbus1916` T2 table (`95 = a`, attested 5 times in `../key_disk_T2.tsv`) closes the final letter of *mañana*. No person has checked the scan or the reading.

**Key known before (review of PR #4975, 29 December 2026, AI agent; confirmed and applied 29 December 2026).** Rows M and I are those of `targets/columbus1916/key_disk_T2.tsv` (López Manzano, March 1916; rows M, I, U, K) and of `targets/caracas1915/key.tsv` (January 1915; rows M, I, V, fourth row unknown), both in this repository before this telegram was read. In `../key_disk_T2.tsv`, Row 4 starts at `79 = k` and **`95 = a`** (5 occurrences), which matches position 6 (`95`, legible on an enlargement of the carbon copy) and gives *mañana* cleanly, raising the count from 3 of 4 (75.0%) to **4 of 4 (100.0%)**. The sender is the same and the dates are seven weeks apart, so the telegram stands in the folder of that key (moved from `targets/quiroga1916`). Row 3 (`53–78`, starting at `U`) does not occur in this 23-group telegram, and Row 4 (`79–00`, starting at `K`) is attested here by `95 = a`.

## Document

- **Archive:** AHSEDENA (Archivo Histórico de la Secretaría de la Defensa Nacional), Fondo Operaciones Militares, exp. `XI/481.5/317` t. 1, PDF p. 119 (stamped `114`, penciled `106`).
- **Source & pointer:** Memórica México (`sources.tsv`; no image committed). Catalogued as unread (`sin lectura`) in Bernardo Montalvo's Zenodo AHSEDENA cipher index v5, entry `N1987`; no earlier reading found.
- **The sheet:** Faint violet typed carbon copy dated `H. Veracruz á 21 de Enero de 1916.`, addressed to `C. Tte-Cnel A. Quiroga. Jefe de Estado Mayor. La Antigua.` and signed `El Tte. Cnel Jefe de E.M. A. López Manzano.` (with rubric). Twenty-three two-digit hyphenated cipher numbers sit in the body between clear Spanish sentences (`...esta tarde debió salir Cnel Sánchez.` and `Gral Palacios.- Hasta la fecha sin novedad.`). At the end of cipher line 1, `3217` is typed without an intervening hyphen between `32` and `17`.

## How the cipher works

- **Four-row 26-letter (no `Ñ`; `ñ` written `n`) shifted numerical alphabet** (`key.tsv`, identical to `../key_disk_T2.tsv`, rows **M, I, U, K**):
  - **Row 1 (`01–26`):** starts at `01 = m` (`m n o p q r s t u v w x y z a b c d e f g h i j k l`). Attested by 13 tokens across 9 distinct numbers (`01=m`, `02=n` for `ñ`, `06=r`, `07=s`, `15=a`, `17=c`, `19=e`, `20=f`, `23=i`).
  - **Row 2 (`27–52`):** starts at `27 = i` (`i j k l m n o p q r s t u v w x y z a b c d e f g h`). Attested by 9 tokens across 6 distinct numbers (`32=n`, `33=o`, `37=s`, `38=t`, `45=a`, `47=c`).
  - **Row 3 (`53–78`):** starts at `53 = u` (unused in this 23-group telegram; attested in `../key_disk_T2.tsv`).
  - **Row 4 (`79–100`, `00 = 100`):** starts at `79 = k` (attested here by `95 = a` at position 6, the final `a` of `mañana`, and 5 times in `../key_disk_T2.tsv`).
  - All 16 distinct numbers appearing in this telegram (23 of 23 tokens = 100.0%) satisfy the `columbus1916` T2 disk (`M, I, U, K`) with zero exceptions.
- **Distinct from `lopezmanzano1916`:** The repository's existing `targets/lopezmanzano1916` uses `"Clave 43"`, a different key that does not fit this telegram.
- **Worked example (first word `mañana` and last word `Francisco`):**
  ```
  01 15 02 45 32 95      20 06 15 32 17 23 07 47 33
   m  a  n  a  n  a       f  r  a  n  c  i  s  c  o
  ```
  Row 1 (`01=m`): `01=m, 15=a, 02=n` (for `ñ`), `20=f, 06=r, 17=c, 23=i, 07=s`; Row 2 (`27=i`): `45=a, 32=n, 47=c, 33=o`; Row 4 (`79=k`): `95=a` → *mañana*, *Francisco*.

## Method and controls

1. **Transcription & doubtful carbon digits:** Read from a 2x contrast-enhanced enlargement of the faint violet carbon copy on PDF p. 119 (`transcription.txt`); `3217` at the right margin of line 1 splits cleanly into `32` (`n`) and `17` (`c`). Eighteen of the 23 tokens are legible (all 6 tokens of `mañana`, including `95 = a`, plus 12 tokens in `estará Sn. Francisco`); five carbon-copy digits are faint (`#12=[4/1/3]5`, `#14=[3/0/8]2`, `#15=[2/3/8]0`, `#16=[0]6`, `#23=3[3/8/6]`). The exhaustive 676-pair search over the unambiguously clear Row 1–2 tokens alone ranks `(01=m, 27=i)` #1 of 676 (`z = 3.54`), and `../key_disk_T2.tsv` independently gives the full `(M, I, U, K)` table before settling those 5 faint digits into `estará Sn. Francisco` (main count: **4 of 4 words = 100.0%**; strict image-alone count without settling the 5 faint tokens: **1 of 4 complete words = 25.0%**, *mañana*, with 18 of 23 crisp tokens).
2. **Exhaustive keyspace search (`control.py`):** Every `(Row 1 start, Row 2 start)` shift pair in the `26 × 26 = 676` two-row keyspace was scored on the repository's `es-modern` character 4-gram model (`lang/lm.py`):
   - Over the 22 Row 1–2 tokens (`manan` + `estarasnfrancisco`): **`(01=m, 27=i)` ranks #1 of 676** at `-2.133` vs #2 `(Z, Z)` at `-3.116` (margin `+0.983`), other 675 mean `-5.785 ± 0.883`, **`z = 4.13`**, 0/675 rivals beating.
   - Over the contiguous 17-letter straight-read tail alone (`estarasnfrancisco`, excluding `mañana` entirely): **`(01=m, 27=i)` ranks #1 of 676** at `-2.516` vs #2 `(M, U)` at `-3.255` (margin `+0.739`), other 675 mean `-6.582 ± 0.960`, **`z = 4.23`**, 0/675 rivals beating.
3. **Random-key null (`control.py`):** 5,000 random shifted-row keys scored on `es-modern` 4-grams (run and verified by `python3 control.py`):
   - All 23 tokens (`mananaestarasnfrancisco`, with `95 = a`): real `-2.332` vs null `-6.953 ± 0.943` (max `-2.874`), **`z = 4.90`**, 0/5,000 exceedances (`p = 0.0002`).
   - 22 Row 1–2 tokens: real `-2.133` vs null `-5.818 ± 0.900` (max `-2.667`), **`z = 4.09`**, 0/5,000 exceedances (`p = 0.0002`).
   - 17-letter tail alone: real `-2.516` vs null `-6.601 ± 1.037` (max `-2.577`), **`z = 3.94`**, 0/5,000 exceedances (`p = 0.0002`).
4. **Statistical validator (`docs/_validate.py`):** `validation.tsv` has 23 mapped tokens (below the 80-letter floor of `_validate.py`), so its verdict is `too short`; the exhaustive 676-key search, the 5,000-trial random-key controls in `control.py`, and the independent attestation of `(M, I, U, K)` in `../key_disk_T2.tsv` carry the statistical check.
5. **Mechanical replay (`docs/_replay.py columbus1916/quiroga_1916-01-21 --check`):** Reproduces `reading.md` with 0.0% unmarked differences (`4/4` cipher words exact = 100.0%, `0` marked holes, `23/23` units exact = 100.0%).

## What was happening

See `reading.md` and `translation.md`.

> H. Veracruz á 21 de Enero de 1916. C. Tte.-Cnel. A. Quiroga, Jefe de Estado Mayor, La Antigua. Sus telegramas de hoy. Mañana se manda lo que pide V.E.; esta tarde debió salir Cnel. Sánchez. **mañana estará Sn. Francisco** Gral. Palacios. Hasta la fecha sin novedad. Atentamente lo saludo. El Tte. Cnel. Jefe de E.M., A. López Manzano.

`Sn. Francisco` is San Francisco de las Peñas (modern Ciudad Cardel, Veracruz), 7 km inland from La Antigua along the railway from Veracruz, matching the route and offices of the telegram. In January 1916 Constitutionalist forces in Veracruz were conducting coastal garrison operations against Felicista/anti-Carrancista bands in the La Antigua–Cardel–Jalapa corridor; seven weeks later López Manzano used the same four-row `M, I, U, K` disk table (`../key_disk_T2.tsv`) to relay Carranza's emergency orders after the Columbus raid.

## Transcription doubts

- Five carbon-copy digits are faint on PDF p. 119: `#12 = [4/1/3]5`, `#14 = [3/0/8]2`, `#15 = [2/3/8]0`, `#16 = [0]6`, `#23 = 3[3/8/6]`. Each is settled by the independently established `(M, I, U, K)` key (`45=a`, `32=n`, `20=f`, `06=r`, `33=o`). All 6 digits of `01-15-02-45-32-95` (*mañana*) — including `95 = a` — are legible on an enlargement of the scan. Image-only count without settling the 5 faint digits: **1 of 4 complete cipher words (25.0%)**, 18 of 23 crisp tokens.

## Remaining gaps

- No open cipher gaps remain (`4/4` cipher words = 100.0%, `23/23` tokens = 100.0% exact from `key.tsv`).
- Five faint carbon digits (`#12, #14, #15, #16, #23`) settled by the known key (`M, I, U, K`) — blocker: `illegible` (a higher-resolution scan or the original ribbon copy in AHSEDENA would confirm those 5 faint digits without the key).

## Files

- `transcription.txt`, `key.tsv`, `words.tsv`, `decode.py`, `decryption.txt`, `reading.md`, `translation.md`
- `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `control.py`, `sources.tsv`, `profile.json`, `NOTES.md`
