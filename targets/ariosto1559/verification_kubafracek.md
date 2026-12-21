# Independent blind verification of `ariosto1559` (21 Dec 2026)

Verifier: Jakub Frąckiewicz (`kubafracek`), AI-assisted with **Gemini Helium High** (orchestrated by **Gemini Neon**).
No human palaeographer reviewed these images or readings.

**Conditions of use / MiC & Biblioteca Estense notice.**
Images were inspected directly from the public **Estense Digital Library / MiC — Biblioteca Estense Universitaria (Modena)** IIIF Image API v3 endpoints (listed in `profile.json` as CC BY-NC-SA for research use). **No archive image, crop, or thumbnail is committed to git.**

## 1. Sources inspected

- **Primary blind target — `campori-a-1` (15 July 1559, Milan, c. 1r, catalogue 1566):**
  IIIF manifest [`f3fe3e9c-fffd-4baf-87d9-d5e2d4160635`](https://edl-jarvis.cultura.gov.it/meta/iiif/f3fe3e9c-fffd-4baf-87d9-d5e2d4160635/manifest), canvas 1 (`2590×3683`, service `107b5235-ccea-418a-80ab-53b137e56a9d`) and canvas 2 (verso, checked for clear copy: none visible). Native 1:1 IIIF region crops of the three-line cipher passage were inspected at 2×–4× zoom (`Lanczos` and `Nearest`).
- **Post-freeze corroborating spot check — `campori-e-39-41` (23 April 1559, Ferrara, cc. 39v and 40r, catalogue 2159):**
  IIIF manifest [`8d50f9af-95d8-405e-a3a4-f66933e69af1`](https://edl-jarvis.cultura.gov.it/meta/iiif/8d50f9af-95d8-405e-a3a4-f66933e69af1/manifest), native 1:1 crops of `39v:06` (`d4fea10f-b2f7-4686-9311-927bdd35a3c6`) and `40r:22` (`ed6627c7-3b5b-4053-9128-cb07211c4b71`) to examine the two April occurrences of the hollow square `B`.

## 2. Strict blind protocol & frozen SHA-256

For `campori-a-1` (`c. 1r`), the cipher passage was transcribed from raw native-resolution IIIF crops **before** opening `key.tsv`, `july_transcription.txt`, `july_decryption.txt`, `july_reading.md`, `july_translation.md`, `NOTES.md`, or any April plaintext/transcription file.

- Frozen file: [`blind_transcription_kubafracek_20261221.txt`](blind_transcription_kubafracek_20261221.txt)
- Size: `3,199` bytes (LF line endings)
- Timestamp (local freeze before opening repo reading/key files): `2026-12-21T17:24:20.549105+00:00`
- **SHA-256:** `5b0d0d9b0d2277e40ba424975fabf1791d710b0cf4b6087b47249e16197c98d3`

No SHA-256-pinned file listed in `SHA256SUMS.txt` (`key.tsv`, `transcription.txt`, `decryption.txt`, `reading.md`, `july_transcription.txt`, `july_decryption.txt`, `july_reading.md`, `july_translation.md`) was modified.

## 3. Sign-by-sign comparison (`campori-a-1`, `c. 1r`)

Mapping the blind Greek/descriptive notation strictly to `july_transcription.txt` ASCII tokens (`τ→t`, `θ→q`, `ν/υ→u`, `ε→e`, `γ?(chalice)→Q`, `δ→8`, `ι→i`, `y→y`, `λ→l`, `α→a`, `σ→s`, `φ→f`, `□→B`, `1→1`, `3→3`, `π→p`, `κ→k`, `ω→w`):

- **Raw blind marks recorded:** `60` (excluding the left-margin cancellation on `1r:2`).
- **Repo cipher tokens (`july_transcription.txt`):** `58`.
- **Two non-substantive segmentation differences in the blind raw pass:**
  1. `1r:1` after `^0`: blind pass split the single `œ`-like glyph into `o` + `ε` (explicitly annotated in the frozen file as *“possibly two separate signs (`o + ε`) or one ligated glyph”*). Post-freeze 3× nearest-neighbor inspection confirms it is **one continuous ligated baseline sign** (`e`).
  2. `1r:1` right edge after `ι`: blind pass recorded the high diagonal stroke explicitly as token `^/`. `july_transcription.txt` records the same stroke in its header comment as unvalued (`perhaps an abbreviation stroke or ^1`) and flags `i?`.
- **Aligned 58-token agreement:** **58 / 58 (100.00%)** base tokens match. **0 hard sign disagreements.**
- **Raw unaligned agreement:** **58 / 60 (96.67%)** counting the two segmentation/slash differences above.
- **Uncertainty-flag differences only (6 positions, all base values identical):**

| Pos | Line | Blind (frozen) | Repo (`july_transcription.txt`) | Note |
|---:|---|---|---|---|
| 4 | `1r:1` | `^4?` | `^4` | Closed loop with horizontal right cross-bar; matches `^4` on `1r:2` (`8 ^4`), distinct from `^9` |
| 10 | `1r:1` | `i` (followed by `^/`) | `i?` | Both records note the identical high diagonal slash at the right edge |
| 15 | `1r:2` | `^5?` | `^5` | Flat/slanted S-wave above `λ` |
| 26 | `1r:2` | `^5?` | `^5` | Slanted S-wave above `φ` |
| 44 | `1r:2` | `^6?` | `^6` | Vertical brown hairline is a paper crease passing through `π`/`a`; `^6` loop is clear above it |
| 49 | `1r:2` | `^5?` | `^5` | Flatter U-shaped hook above rounded `υ` |

Note also position 51 (`1r:2`, `p ^5?`): both the blind pass and `july_transcription.txt` flagged `^5?`. On 3× nearest-neighbor comparison side-by-side with `f ^5` (pos 26) and `q ^3` (pos 53), the mark above final `π` matches the single slanted S-wave of `^5`, not the double-humped `3` of `q ^3`.

## 4. Deterministic key replay (`key.tsv`, `value_reading`)

Applying `key.tsv` unchanged to the 58 aligned blind tokens reproduces `july_decryption.txt` identically on every line:

| Line | Blind replay | `july_decryption.txt` (cipher) | Match |
|---|---|---|---|
| `1r:1` | `hadettoils` | `hadettoils` | exact |
| `1r:2` | `alesandrogoneagaalllambassatordimantotamadice` | `alesandrogoneagaalllambassatordimantotamadice` | exact |
| `1r:3` | `che` | `che` | exact |

- **Mechanical word-level agreement on the 12 draft words:** **12 / 12 (100%)**.
- **Unmarked draft words:** still **7 / 12** (`5` marked doubts remain open; `campori-a-1` remains **`decoded, not read`**).
- Clear surrounding Italian confirmed from canvas 1 includes the date (`Di Milano il di xv di luglio 1559 alle xviiij.`), the news of Henry II's death (`la morte di sua M.ta Chr.ma`), and the closing clear clause (`la cap.ni della pace né si intende haver luogo col Re futuro il che no voglia iddio.`).

## 5. Independent verification of July doubts on native pixels

Every anomaly reported in `NOTES.md` was independently observed from the raw image before reading `NOTES.md`:

- **`1r:2` left-margin cancellation:** confirmed crossed out diagonally before `y`.
- **`1r:2` `8 ^0 1 3` (`alll`):** confirmed genuinely present in the ink (not a transcription artifact).
- **`1r:2` `u ^9 u ^5` (`Manto[u]a`):** the blind pass independently noted that pos 46 (`ν`) is pointed while pos 48 (`υ`) is distinctly rounded.
- **`1r:2` `p ^5?` (`ma`/`mi`):** ink stroke matches `f ^5` rather than `q ^3`, confirming mechanical `ma`; whether Ariosto intended `mi` remains an Italian-context hypothesis.
- **`1r:2` `B ^6` (`Gon[z]aga`):** confirmed hollow square `□` with clear `^6` above.
- **`1r:1` `i` + high slash:** confirmed separate raised stroke; still ambiguous between abbreviation mark (`S.r`) and `^1` (`u`).

## 6. Post-freeze April spot check: `B = z` across both letters and `39v:06`

Inspecting the only two occurrences of `B` (`□`) in `campori-e-39-41` at native resolution (`39v:06` and `40r:22`) alongside `campori-a-1` (`1r:2`):

| Location | Sequence in ink | Reading with `B = e` (frozen key) | Proposed `B = z` |
|---|---|---|---|
| `39v:06` | `y x ^0 y s ^7 l B ^6` | `appahesea` (`transcription.txt` has `t ^7`) | `apparesza` / `apparenza` (1 slip: `l` for `a`) |
| `40r:22` | `l ^4 a B ^6 p ^2 l u s ^6 s` | `seneamostrar` | `senza mostrar` (exact) |
| `1r:2` | `f ^2 a B ^6 f ^5` | `goneaga` | `Gonzaga` (exact) |

Two findings from the native 3× crop of `39v:06`:

1. **April transcription discrepancy on `39v:06`:** the sign transcribed `t ^7` in `transcription.txt` (giving `he`) is clearly a curved C-hook with a terminal dot—matching `s` (`σ`, value `r`) rather than the flat-topped diagonal `t` (`τ`) written three signs later in `d'honesto` (`q t ^9`). The following sign really is `l` (`λ`, inverted V), distinct from `a` (`α`) in `a ^4` (`ne`).
2. **Candidate key refinement `B = z` (not applied):** across both manuscripts, **3 / 3** occurrences of `B` (`□`) are followed by `^6` (`a`) in unambiguous Italian `-za` slots (`apparenza`, `senza`, `Gonzaga`). Because `key.tsv` is frozen by `SHA256SUMS.txt` and `39v:06` still contains an apparent scribal `l` for `a`, `B` is left unchanged as `e` in `key.tsv` and recorded here as strong candidate evidence for `B = z`.

## 7. Status & scope

- `campori-a-1` (15 July 1559): blind sign transcription verified (**58/58** aligned, **58/60** raw, **0** hard disagreements); remains **`decoded, not read`** (`7/12` unmarked draft words) pending resolution of the 5 Italian/scribal doubts.
- `campori-e-39-41` (23 April 1559): spot-checked at `39v:06` and `40r:22` only; remains **`read in part`**.
- `reading_review` and all `SHA256SUMS.txt` files are intentionally left unchanged.
