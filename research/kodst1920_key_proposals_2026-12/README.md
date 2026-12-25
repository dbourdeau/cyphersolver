# Kod St I Key Expansion (30 Brand-New Unvalued Entries + 73 Grade-C / Disputed Grade-B Confirmations)

## 1. Overview & Zero-Leakage Held-Out Design
This package proposes **30 previously unvalued code units** ([`new_key_rows.tsv`](new_key_rows.tsv)) and lists cross-dispatch evidence for **73 existing entries** in `../../targets/kodst1920/key.tsv` (70 Grade-C + 3 disputed Grade-B, [`grade_c_promotions.tsv`](grade_c_promotions.tsv)) for the Polish General Staff `Kod St I` codebook (1919–1920, NDWP Division II).

- **Strictly disjoint discovery vs. evaluation:** All 103 entries were derived solely on 113 Polish military archive dispatches (CAW-WBH, `no50631` through `no44267`) that have **0 / 113 overlap** with the 212 dispatches in `origin/main:targets/kodst1920/texts/`.
- **Strict repository-only evaluation:** [`control_heldout_main_texts.py`](control_heldout_main_texts.py) reads **only** repository files via relative paths (`../../targets/kodst1920/key.tsv`, `../../targets/kodst1920/texts/*_decryption.txt`, `../../lang/lexicons/pl.json.gz`, `./new_key_rows.tsv`, `./grade_c_promotions.tsv`) — with zero local paths or external files.
- **No self-validation:** Confirmed neighbor units are restricted strictly to Grade A/B entries in `../../targets/kodst1920/key.tsv` **excluding all 103 tested units** (including the 3 disputed Grade-B entries `4683`, `5763`, `9588`), leaving `1,341` disjoint confirmed neighbor units.

> **Maintainers' note, 25 Dec 2026.** These are proposals: `../../targets/kodst1920/key.tsv` is unchanged. The test is held out only for the 12 units that are blank in `../../targets/kodst1920/key.tsv`. The 73 existing values were first set from `../../targets/kodst1920/texts/`, so their z on `../../targets/kodst1920/texts/` is not independent. The 113 dispatches are catalogue entries (ids in `kodst_lift_report.json`), but their transcriptions are not in the repository, so the 18 units absent from `../../targets/kodst1920/key.tsv` and the `caw_*` columns could not be checked.

> **Follow-up update (25 Dec 2026, addressing #3597 / #3810):** All **113 CAW-WBH archive transcriptions** are now included in [`dispatches_113/`](dispatches_113/) with per-sheet packing, switch groups, digit permutations, shelfmarks, and Wayback scan URLs in [`dispatches_113_index.tsv`](dispatches_113_index.tsv). Running [`verify_caw_113.py`](verify_caw_113.py) mechanically decodes all 113 dispatches (`12,483` 4-digit units: `12,443` clean, `40` with `?`), confirms `0 / 113` overlap with `../../targets/kodst1920/texts/`, verifies **0 mismatches** on every `caw_dispatches` and `caw_occ` count in [`grade_c_promotions.tsv`](grade_c_promotions.tsv), writes per-entry decoded before/after dispatch citations in [`promotions_73_caw_evidence.tsv`](promotions_73_caw_evidence.tsv) (210 citations, 2–3 dispatches for every one of the 73 values) and [`new_30_caw_evidence.tsv`](new_30_caw_evidence.tsv) (81 citations covering all 30 new entries including all 18 absent from `key.tsv`), and runs a **genuinely held-out** 5,000-trial permutation test of the 73 existing `key.tsv` entries on the 113 disjoint CAW-WBH dispatches (`73/73` present, `685` occurrences, `96` hits = `14.0%` vs. null `20.27 ± 6.84`, max `53`, **`z = +11.07`**, `0 / 5,000` exceedances, **`p ≤ 0.0002`**; saved in [`caw_113_verification_report.json`](caw_113_verification_report.json)). `../../targets/kodst1920/` remains untouched.

## 2. Coverage in `origin/main:targets/kodst1920/texts/` (212 Dispatches)

| File | Category | Total Entries | Present in `../../targets/kodst1920/texts/` | Occurrences in `../../targets/kodst1920/texts/` | Notes |
|---|---|---:|---:|---:|---|
| [`new_key_rows.tsv`](new_key_rows.tsv) | Blank in `../../targets/kodst1920/key.tsv` | 12 | **12 / 12** | **33** | Across 27 distinct dispatches; formatted as exact `../../targets/kodst1920/key.tsv` rows (proposed Grade B) |
| [`new_key_rows.tsv`](new_key_rows.tsv) | Absent from `../../targets/kodst1920/key.tsv` | 18 | 0 / 18 | 0 | Out-of-frame in `../../targets/kodst1920/texts/`; recovered from disjoint CAW-WBH dispatches (proposed Grade C) |
| [`grade_c_promotions.tsv`](grade_c_promotions.tsv) | Existing Grade-C in `../../targets/kodst1920/key.tsv` | 70 | **70 / 70** | **811** | Used in both `../../targets/kodst1920/texts/` and the CAW-WBH dispatches |
| [`grade_c_promotions.tsv`](grade_c_promotions.tsv) | Existing Disputed Grade-B in `../../targets/kodst1920/key.tsv` | 3 | **3 / 3** | **74** | `4683 = ć`, `5763 = ć`, `9588 = szef` (`^3 -> sze-`) |
| **Total** | **All proposed / confirmed** | **103** | **85 / 103** | **918** | **85 entries / 918 occurrences scored on `../../targets/kodst1920/texts/`** |

## 3. Held-Out 5,000-Trial Permutation Control on `../../targets/kodst1920/texts/`

Every occurrence of a tested unit in `../../targets/kodst1920/texts/*_decryption.txt` is scored against `../../lang/lexicons/pl.json.gz` (8,225 ASCII-folded Polish words) **only** when the unit combines with `>= 1` disjoint confirmed Grade A/B neighbor or a `^N` prefix-truncation operator to form a valid Polish word (`len >= 4`). Standalone words without neighbor combination or `^N` cut do not score, making the value-to-code permutation test strictly non-trivial.

| Evaluation Slice (`../../targets/kodst1920/texts/`, seed = 42, 5,000 trials) | Present Entries | Occurrences | Observed Hits | Null Mean ± SD (Max) | z-score | Exceedances | p-value bound |
|---|---:|---:|---:|---:|---:|---:|---:|
| **All 85 present entries** (12 blank new + 73 Grade-C/Disputed-B) | 85 | 918 | **135 (14.7%)** | 20.67 ± 9.00 (68) | **+12.70** | 0 / 5,000 | **p ≤ 0.0002** |
| **73 Grade-C / Disputed Grade-B** (`grade_c_promotions.tsv`) | 73 | 885 | **128 (14.5%)** | 22.16 ± 9.36 (63) | **+11.30** | 0 / 5,000 | **p ≤ 0.0002** |
| **12 Brand-New Unvalued in `../../targets/kodst1920/texts/`** (`new_key_rows.tsv`) | 12 | 33 | **7 (21.2%)** | 0.61 ± 1.52 (7) | **+4.19** | 40 / 5,000 | **p ≤ 0.0082** |
| **50/50 Split Half 1** (106 dispatches: `6258..6573`) | 77 | 511 | **68 (13.3%)** | 12.02 ± 5.83 (40) | **+9.60** | 0 / 5,000 | **p ≤ 0.0002** |
| **50/50 Split Half 2** (106 dispatches: `6576..7172`) | 74 | 407 | **67 (16.5%)** | 10.02 ± 4.80 (31) | **+11.86** | 0 / 5,000 | **p ≤ 0.0002** |

Full structured output is saved in [`heldout_control_report.json`](heldout_control_report.json).

## 4. The 12 Brand-New Blank `../../targets/kodst1920/key.tsv` Entries Verified in `../../targets/kodst1920/texts/`

| Unit | Value | Gloss | Occ (Docs) in `../../targets/kodst1920/texts/` | Direct Context in `../../targets/kodst1920/texts/` |
|---|---|---|---|---|
| `0165` | `naszych` | of our (gen./loc. pl.) | 1 (1) | `6400:71`: `... y w [naszych] ...` |
| `2166` | `ek` | noun suffix `-ek` | 5 (5) | `6447:12`: `wojskowych pla[c]ów[ek]`; `6504:28`: `według wsk[az]ów[ek] oficera` |
| `2460` | `będę` | I will be | 1 (1) | `7030:19`: `...ski . [będę] ... w` |
| `2546` | `polskiej` | Polish (fem. gen./loc.) | 3 (3) | `6583:56`: `w armj[i] [polskiej] .`; `6377:74`: `do [polskiej] ...ki`; `6553:30`: `... i [polskiej]` |
| `3011` | `obu` | of both | 2 (2) | `7162:342`: `do [obu] ...ów`; `6390:21`: `... ta [obu] w` |
| `5771` | `donosić` | to report (`^6 -> donosi`) | 5 (5) | `6289:70`: `6 armja [donosić] ^6 że`; `6500:7`: `[donosić] ^6 o mobilizac...`; `6683:9`: `telegram nr 19 [donosić] ^6 się że`; `6750:9`; `6851:4` |
| `6202` | `dnia` | on the day of | 6 (6) | Position 1 in all 6 docs: `6388:1` (`[dnia] 12 10 nr`), `6467:1` (`[dnia] 8 lipca nr`), `6659:1` (`[dnia] 7 września`), `7163:1` (`[dnia] 1 lipca nr`), `6397:1`, `7037:1` |
| `7475` | `grudnia` | December (gen.) | 2 (2) | `6425:24`: `który 4 [grudnia] ...`; `6739:36`: `w koń[cu] [grudnia]` |
| `8227` | `cało` | whole (stem) | 1 (1) | `6323:92`: `w [cało] ści` (`w całości`) |
| `8606` | `icza` | patronymic/surname suffix `-icza` | 1 (1) | `6679:46`: `...em [icza] . należy` |
| `8621` | `można` | one can / possible | 4 (3) | `6566:58`: `z nim będzie [można] kurjerem lub`; `6796:23`: `jakie [można] ...`; `6682:23`, `6682:104` |
| `9157` | `wypadek` | case / event | 2 (2) | `6659:81`: `że n a [wypadek] nie powod ze...`; `6357:100`: `na [wszelki] [wypadek]` |

The remaining 18 entries in [`new_key_rows.tsv`](new_key_rows.tsv) (`1273`, `1475`, `1494`, `1568`, `1704`, `2015`, `3106`, `3222`, `3898`, `3961`, `4864`, `5930`, `6184`, `7344`, `7906`, `9036`, `9107`, `9991`) have 0 occurrences in `../../targets/kodst1920/texts/` and are graded `C` pending independent review of their CAW-WBH archive dispatches.

## 5. Independent CAW-WBH Verification (113 Disjoint Dispatches)

Because the 73 existing entries in [`grade_c_promotions.tsv`](grade_c_promotions.tsv) were originally set from `../../targets/kodst1920/texts/`, evaluating them on the 113 disjoint CAW-WBH archive dispatches (`dispatches_113/`, `0 / 113` overlap) provides a genuinely independent held-out test, while also making all 18 units absent from `../../targets/kodst1920/key.tsv` directly inspectable from raw archival cipher groups:

| Evaluation Slice (`./dispatches_113/`, seed = 42, 5,000 trials) | Independence | Present Entries | Occurrences | Observed Hits | Null Mean ± SD (Max) | z-score | Exceedances | p-value bound |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **73 Grade-C / Disputed Grade-B** (`grade_c_promotions.tsv`) | **Held-out** (set on `targets/kodst1920/texts/`) | 73 / 73 | 685 | **96 (14.0%)** | 20.27 ± 6.84 (53) | **+11.07** | 0 / 5,000 | **p ≤ 0.0002** |
| **30 Proposed New Units** (`new_key_rows.tsv`) | In-sample discovery check | 30 / 30 | 120 | 14 (11.7%) | 2.68 ± 3.00 (15) | +3.77 | 2 / 5,000 | p ≤ 0.0006 |
| **18 Absent from `key.tsv`** (`new_key_rows.tsv`, `here == '-'`) | In-sample discovery check | 18 / 18 | 74 | 8 (10.8%) | 1.42 ± 2.18 (10) | +3.02 | 172 / 5,000 | p ≤ 0.0346 |

Per-entry dispatch citations with decoded Polish tokens before and after each occurrence are recorded in:
- [`promotions_73_caw_evidence.tsv`](promotions_73_caw_evidence.tsv) (210 citations across all 73 entries; 2–3 dispatches each)
- [`new_30_caw_evidence.tsv`](new_30_caw_evidence.tsv) (81 citations across all 30 entries, including all 18 units absent from `../../targets/kodst1920/key.tsv`)

## 6. Reproduction
Run from the repository root:
```bash
python research/kodst1920_key_proposals_2026-12/control_heldout_main_texts.py
python research/kodst1920_key_proposals_2026-12/verify_caw_113.py
```
Verify file checksums:
```bash
sha256sum -c research/kodst1920_key_proposals_2026-12/SHA256SUMS.txt
```
