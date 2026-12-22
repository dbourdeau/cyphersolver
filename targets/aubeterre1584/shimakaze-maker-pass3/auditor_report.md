# Independent Quantitative Audit & Verification Report — Cyphersolver Catalogue #11373 (`targets/aubeterre1584`)

**Auditor:** `@auditor` (Quantitative Auditor & Independent Verification Reviewer)  
**Target:** David Bouchard, vicomte d'Aubeterre, to Nicolas de Neufville, seigneur de Villeroy, **5 May 1584** — BnF, Manuscrits, Français 15568, ff. 68r–70v (`ark:/12148/btv1b9063927n`), enciphered in *Aubeterre's Cipher* (S. Tomokiyo's chart from BnF fr. 15567 f. 71; sister letter BnF fr. 15566 f. 74v) with contemporary May 1584 secretary decipherment on **f. 69r** and partial interlinear glosses on **f. 68v ll. 15–17**.  
**Audit Scripts & Machine-Verified Artifacts:**
- Phase 1 baseline audit: `work/audit_baseline.py` → `work/audit_baseline_output.md`
- Phase 2 reconciled key: `work/key_reconciled.tsv` (65 active Pass-3 labels + 9 documented sibling-only entries)
- Phase 2 deterministic decoder & validator: `work/verify_decode.py` → `work/decode_pass3.txt`, `work/reading_pass3.md`, `work/verify_metrics.json`

---

## 1. Executive Audit Verdict

1. **Mechanical Decryption Integrity (PASS — 0 Discrepancies, 0 Unmarked Edits):** Applying `work/key_reconciled.tsv` mechanically sign-by-sign to `work/transcription_pass3.tsv` (**292 active cipher tokens**: 218 on f. 68v ll. 4–18, 74 on f. 70r ll. 1–5) deterministically produces `work/decode_pass3.txt` with **zero phantom letters, zero garbled words, and zero unmarked edits** across all 20 lines (programmatically verified by `work/verify_decode.py`).
2. **Quantitative Read-Bar Results (Cipher Words Only — Clear Text Strictly Excluded):**
   - **Tier 1 (Strict Cross-Letter-Attested Key ONLY — 56 labels attested in Tomokiyo / fr. 15567 / fr. 15566; 0 reliance on f. 69r or fr. 15568-only signs):** **281/292 active tokens mapped (96.23%)**; **66/76 sure cipher words (86.84% strict, 10 holes)** [67/76 = 88.16% excluding the scribal ink-out blot `?` inside `mon<?>sieur`; 66/78 = 84.62% if the two clear-to-cipher boundary marks `BT` are also counted as holes]. **Verdict: Read in part (< 95% bar, > 80% open-avenues threshold).**
   - **Tier 2 (Cross-Letter + 2× Intra-Document Signs `DM`/`BT` — 58 labels, 0 singletons):** **285/292 active tokens mapped (97.60%)**; **68/76 sure cipher words (89.47% strict, 8 holes)** [69/76 = 90.79% excl. blot]. **Verdict: Read in part.**
   - **Tier 3 (Full Reconciled Key — 62 mapped Grade-C labels = 56 cross-letter + 2× `DM`/`BT` + 4 f. 69r-settled singletons `BB`, `X8`, `UU`, `c`; 3 Grade-M tokens `?`, `9Q`, `AL` strictly UNMAPPED):** **289/292 active tokens mapped (98.97%)**; **74/76 sure cipher words (97.37% strict, 2 holes: `mon[?]sieur` blot + `[?9Q AL]`)** [75/76 = 98.68% excl. scribal ink-out blot; 77/79 = 97.47% if French apostrophe elisions `d'aupres`/`l'atraper`/`n'i` are split]. **Verdict: Surpasses the 95% Cyphersolver read bar (max 3 holes allowed at 76 words; short-text floor < 40 words does NOT apply).**
3. **Scientific Honesty & Priority Verdict:**
   - **No claim of first historical decipherment:** The letter was deciphered contemporaneously in May 1584 by Villeroy's secretariat on f. 69r (`prior_solution: "in archive"`), and Satoshi Tomokiyo previously reconstructed the base cipher table from BnF fr. 15567 f. 71 and attributed fr. 15568 f. 68v to it.
   - **Independent cross-letter verification is the genuine scholarly contribution:** Re-reading BnF fr. 15567 ff. 71r–72v and fr. 15566 ff. 74r–75v at native BnF IIIF resolution independently proves **16 previously open, misread, or baseline-untested signs** from outside fr. 15568 (`AT`, `XB`, `f`, `4=`, `a`, `4`, `A`, `VE`, `mh`, `XX`, `M`, `7`, `9`, plus five nulls `TO3`, `XS`, `EQ`, `7z`, `H1`), corrects the baseline misassignment of `7z` (`prince` → **NULL**, isolating `BB` = `prince de Condé`), corrects Tomokiyo's chart entry for `g` (unslashed `h_g`, 4/4 glosses), and resolves 100% of fr. 15566 f. 74v (including `s'exsecuter`).
   - **Remaining gaps kept strictly unmapped (Grade M):** Three tokens in fr. 15568 stay unmapped (`?` ink blot at `f68v.l04#7`; unresolved margin pair `9Q AL` at `f68v.l17#18–19`), and four f. 69r-only singletons (`BB`, `X8`, `UU`, `c`) plus two fr. 15568-only 2× signs (`DM`, `BT`) are explicitly flagged as lacking cross-letter confirmation.
   - **Conventions Gate:** Under `CONTRIBUTING.md`, transitioning `profile.json` from `state: "decoded, not read"` / `class: "not read"` to `read` requires an independent human/maintainer `reading_review` (grade A or B) recorded outside this team. No GitHub actions were taken; this audit is strictly local archival research.

---

## 2. Phase 1 Audit: Repository Baseline (`targets/aubeterre1584/`)

Programmatically executed via `work/audit_baseline.py` (full report in `work/audit_baseline_output.md`).

### 2.1 Token Counts & Deterministic Reproduction of `texts/decode.txt`
- **`texts/transcription.txt` (Opus 5.5):** **291** total tokens (`f68v` ll. 4–18: 217 tokens; `f70r` ll. 1–5: 74 tokens), **54** distinct labels (including `?`, `BAR`, `NUL`), **284/291** mapped by baseline `key.tsv` (97.59%), 7 unmapped (`?` ×2, `f`, `a`, `B8`, `EQ`, `7zE`).
- **`texts/transcription_fable.tsv` (Fable 5.2):** **303** total rows = **296** non-plain sign rows (Part A f. 68v: 222; Part B f. 70r: 74) + **7** `[plain:...]` clear-text markers, 53 distinct non-plain labels.
- **Deterministic reproduction of `texts/decode.txt`:** Applying baseline `key.tsv` (48 entries: 37 Tomokiyo, 4 DEV, 7 f. 69r) mechanically to `texts/transcription.txt` reproduces `texts/decode.txt` **byte-for-byte with 0 discrepancies** across all 16 lines / 291 tokens.

### 2.2 Baseline Metadata, Text & File Discrepancies Uncovered
1. **`texts/reading.md` line 8 silently alters `texts/decode.txt`:** `decode.txt` reads `oyendelatrapera` (single `t`, matching f. 69r `l'atraper`), whereas `reading.md` prints `oyen de l'attraper a` (silently inserting a second `t` not produced by `key.tsv`).
2. **`profile.json` `system.distinct_symbols` mismatch:** Reports **`50`**, whereas `texts/transcription.txt` actually contains **54** distinct labels (**53** excluding `?`), `LABELS.md` lists **53**, and `key.tsv` defines **48**.
3. **`LABELS.md` omits active label `9`:** Used 3× in `transcription.txt` and defined in `key.tsv` (`9 = y`), yet completely absent from `LABELS.md`.
4. **`verification/PROTOCOL_v1.json` token-count note error:** Notes claim f. 70r has **"78 groups"**, whereas frozen `holdout_v1.txt` actually contains **74 tokens** (68 letter-producing + 1 `NUL` + 5 unmapped).
5. **Baseline clear-text & f. 69r errors (confirmed by `@archivist` on native BnF IIIF scans):**
   - `NOTES.md` / `reading.md` misread `f. 68v l. 15` clear text as `"m'au seroit"` — the manuscript reads **`m'an serois`** (matching f. 69r!).
   - `NOTES.md` misread `f. 68v l. 4` after `bouclier` as plain `"et"` — it is the crossed `6t`/`bt` cipher-entry sign (`BT`), identical to `f. 68v l. 15` after `m'an serois`.
   - `NOTES.md` omitted that `f. 68v l. 16` clear `auparauāt` is **diagonally struck through** and treated `l. 16#5` as `Z = il` (`urer ile`) instead of `3 = d` (explicitly glossed secretary **`d`** → `urer de`).
   - `texts/contemporary_f69r.txt` l. 7 printed `honnorés` — the manuscript has curly final **`z`** (**`honnorez`**); l. 10 prefers **`despleust`** (matching cipher `despleut`) over `desplust`.
   - `texts/f74v_sister.md` strip 1 manually adds a diaeresis (`antreprseï`) not produced by `key_v1.tsv` (`antreprsei`).

### 2.3 Verification of Frozen Held-Out Tests (`RESULT_v1.json` & `RESULT_v2.json`)
All present frozen files match their recorded SHA-256 digests (`PROTOCOL_v1.json`, `PROTOCOL_v2.json`, `key_v1.tsv`, `holdout_v1.txt`, `holdout_v2.txt`, `reference_v2.txt`; `lexicon_v1.txt` and `MANIFEST_*.sha256/.tsr` are absent from this local workspace snapshot). All reported metrics verify exactly:
- **`RESULT_v1.json` (f. 70r, `lex` metric, NOT VALIDATED):** `groups = 74` (all 74 tokens of `holdout_v1.txt`, incl. 1 `NUL`); `coverage = 69/74 = 0.9324`; 68 decoded chars across 4 runs (27+5+21+15) yielding `lex = 63/68 = 0.9265`; `z = (0.9265 − 0.7925)/0.0575 = 2.3304 → 2.33`; `p_emp = (1+1)/(200+1) = 0.00995 → 0.01`. Only 2 post-f.69r relabels separate `holdout_v1.txt` from `transcription.txt` (`X8→B8` at pos 57, `7z→7zE` at pos 74).
- **`RESULT_v2.json` (sister letter fr. 15566 f. 74v, `char` metric, NOT VALIDATED):** `groups = 100` across 12 `|`-separated segments; `coverage = 96/100 = 0.9600` (4 unmapped: 2 `?` + 2 `XX`); 96 mapped tokens yield 98 decoded chars (2× `Z = il`) vs 92 normalized reference chars; Levenshtein similarity under `early + y→i` normalization (`j→i, v→u, y→i`) gives `1 − 38/98 = 60/98 = 0.612245 → 0.6122` (**EXACT 4-decimal match!**); `z = (0.6122 − 0.2047)/0.0512 = 7.9590 → 7.96`; `p_emp = (0+1)/(200+1) = 0.00498 → 0.005`.
- *Policy check:* Both tests remain frozen historical records and are **NOT re-scored**.

### 2.4 Opus 5.5 vs Fable 5.2 Alignment Summary
Needleman-Wunsch alignment across all lines (`audit_baseline.py`) produced **299 aligned slots**: 265 exact matches + 6 post-f.69r notational splits = **90.6% agreement**, leaving **28 genuine paleographic disagreements** (17 substitutions, 8 Fable-only insertions, 3 Opus-only deletions). Every single one of those 28 disagreements was systematically resolved against 3×–5× unannotated primary BnF crops in Pass 3 (`work/paleographer_report.md` §3).

---

## 3. Phase 2 Independent Cross-Examination of Proposed Sign Values & Corrections

As Independent Verification Reviewer, I personally inspected the primary unannotated crops from BOTH `@paleographer` (`compare_4_family.png`, `compare_NUL_VE_TO_TO3.png`, `compare_diamond_DO_D.png`, `compare_all_H.png`, `raw5x_f70r_l04_VE_CB_mh_DM.png`, `raw5x_f68v_l17_end_9Q_AL.png`, `zoom_f68v_l04_bt_blot.png`, `zoom_f68v_l05_7z_CB_NUL.png`, `zoom_f68v_l06_BAR_UU.png`, `zoom_f68v_l07_G9_c_TO.png`, `zoom_f68v_l11_X8_NUL_H.png`, `zoom_f68v_l15_bt_Y4.png`, `zoom_f68v_l16_glosses.png`, `zoom_f68v_l16_struck.png`, `zoom_f68v_l17_end_doute_9arch.png`, `zoom_f68v_l18_part1–3.png`) AND `@comparatist` (`cmp_7z.png`, `z6_f71r_l14_left.png`, `z5_f71v_l05_prince_gloss.png`, `cmp_4_family.png`, `cmp_b_f_g_9.png`, `cmp_starred_X.png`, `z_f71r_l08_vouloit_faire.png`, `z_f71r_l09_EQ_hommes_l10_Mais.png`, `z_f71r_l11_12_bien_que_chouse.png`, `z5_f71r_l06_bergerac_H.png`, `z_f71v_l06_08_Abar_que.png`, `z_f71v_l10_12_pour_aller.png`).

### 3.1 Cross-Examination Verdict on Every Open Sign & Structural Change

| Baseline Gap / Sign | Pass-3 Label & Value | Audit Grade & Tier | Direct Auditor Visual Verification & Critical Cross-Examination |
|---|---|---|---|
| **Baseline `7z` (`prince`) & open `7zE`** | **`7z` = NULL** | **C** (`tier1_cross_letter`) | **CONFIRMED — MAJOR BASELINE CORRECTION.** Visually verified on `z6_f71r_l14_left.png`: `7z` sits squarely inside glossed `s-o-l-i-c-i-t-a-[7z]-t-i-o-n` (fr. 15567 f. 71r l. 13) with zero letters, and recurs as a null on f. 71v l. 1 (`cmp_7z.png`). Unifies `f68v.l05#1` and `f70r.l05#14` (`7zE`) as pure nulls. |
| **Baseline `CB` at `f68v.l05#2`** | **`BB` = `prince de Condé`** | **C** (`tier3_f69r_1x`) | **CHALLENGED AS SINGLETON → TIER 3 ONLY.** Visually verified on `zoom_f68v_l05_7z_CB_NUL.png` as a distinct 2-loop barred capital `B` (`฿`), bracketed by two proven nulls (`7z`, `NUL`). However, Condé is absent from fr. 15567/15566, so `BB` rests on **1 occurrence + f. 69r**. Excluded from Tiers 1 & 2 (where it counts as 3 unread words!). |
| **Baseline `NUL` at `f70r.l04#12` ("missing faire")** | **`VE` (`♀`) = `faire`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `compare_NUL_VE_TO_TO3.png` and `z5_f71v_l05_prince_gloss.png`: pixel-for-pixel Venus sign `♀` (pierced oval + wide horizontal foot bar, no bottom circle) distinct from dumbbell `NUL`, occurring in `veuille [♀] qu'il` (fr. 15567 f. 71v l. 6) and `uouldrois [♀] chouse` (fr. 15568 f. 70r l. 4). |
| **Baseline `m` at `f70r.l04#14` ("chose")** | **`mh` = `h`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `raw5x_f70r_l04_VE_CB_mh_DM.png` (narrow 4-stroke cursive `m`, distinct from 3-stroke `m = r` on same line) and `z_f71r_l09_EQ_hommes_l10_Mais.png` (explicitly glossed **`h`** in `hommes`, Tomokiyo col `h` row 1). |
| **Open `B8` (`f70r.l04#15`) & `D` (`f68v.l14#2`)** | **`DM` (`◇`) = `o`** | **C** (`tier2_intra_2x`) | **CHALLENGED AS INTRA-DOCUMENT ONLY → TIER 2 ONLY.** Visually verified on `compare_diamond_DO_D.png`: both positions show an identical hollow tilted diamond with two dark ink-beaded vertices, completely distinct from `DO` and `D`, giving `andeuoir` (*en devoir*) and `chouse` (*chose*, d'Aubeterre's own spelling on fr. 15566 f. 74r l. 2 & fr. 15567 f. 71r l. 12). Absent from fr. 15567/15566 → strictly excluded from Tier 1! |
| **Open `f` (`f68v.l18#14`, "bon")** | **`f` = `b`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `cmp_b_f_g_9.png`: exact match between `f DO Z7` (`bon`, f. 68v l. 18) and `S OS PW D 8 f DL D Z7 TZ` (`sasemblent`, fr. 15567 f. 71v l. 15). |
| **Open `f68v.l18#1` (Opus `OS` / Fable `a`)** | **`AT` (`@`) = `que`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `zoom_f68v_l18_part1.png` and `z_f71r_l11_12_bien_que_chouse.png`: oval-enclosed cursive `a` (`@`), explicitly glossed `q[ue]` on fr. 15567 f. 71r l. 11 and `qu` on f. 71v l. 4. |
| **Open `f68v.l18#3` (Opus `TZ` / Fable `XX`)** | **`XB` = `Roy`** | **C** (`tier1_cross_letter`) | **CONFIRMED ACROSS ALL 3 LETTERS.** Mid-barred `x` (no top/bottom bars, no vertical stem) verified on `zoom_f68v_l18_part1.png`, glossed `roy` 2× on fr. 15566 f. 74v, and attested on fr. 15567 f. 71v l. 14 (`si le Roy trouueroit bon`). |
| **Open `4` for "Mais" (`f68v.l08#15`, `l.17#10`)** | **`4` = `Mais`** | **C** (`tier1_cross_letter`) | **CONFIRMED WITH HOMOGRAPH CAVEAT.** Visually verified on `compare_4_family.png` & `cmp_4_family.png`: bare-stem `4` occurs 2× in fr. 15568 (`l. 8` end & `l. 17` under BnF stamp, both `Mais`) and is glossed `Mais` on fr. 15567 f. 71r l. 10. **Auditor caveat:** On fr. 15567 f. 71r l. 10 it carries a small right-arm cross-tick (`4+`), whereas plain slanted `4_a` is glossed `a` on fr. 15567 f. 71r l. 15 (`a agen`). Plain `4` never represents `a` in fr. 15568, so `4 = Mais` is unambiguous here while `4_a = a` is retained separately as inactive in fr. 15568. |
| **Open `f70r.l03#9` (Opus `TZ` / Fable `4S`)** | **`4=` = `car`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `compare_4_family.png` & `cmp_4_family.png`: `4` with two crisp parallel bars on lower stem, explicitly glossed `car` on fr. 15567 f. 71r l. 14 (`z6_f71r_l14_left.png`). |
| **Open `a` (`f70r.l03#10`)** | **`a` = `pour`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `z_f71v_l10_12_pour_aller.png`: small cursive `a` attested 2× on fr. 15567 f. 71v (`fort a la...` l. 10; `prets a aller a luy` l. 12). |
| **Baseline `4` at `f70r.l05#1`** | **`A` = `qui`** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `compare_4_family.png` and `z_f71v_l06_08_Abar_que.png`: upright capital `A` attested 2× on fr. 15567 f. 71v (`A DL` = `qu'il` l. 6; `en ce A le concerne` l. 7). |
| **Open `EQ` (`f70r.l05#13`)** | **`EQ` = NULL** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `z_f71r_l09_EQ_hommes_l10_Mais.png`: `=` unglossed before `des hommes`, plus f. 71r l. 13 and inside `ca=che` (f. 71v l. 1) — 4/4 pure nulls. |
| **Phantom `m`s (`f68v.l12#12`, `f70r.l02#1`)** | **`TO3` = NULL** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `compare_NUL_VE_TO_TO3.png` and `z_f71r_l08_vouloit_faire.png`: `o` + **3** parallel crossbars is unglossed after `sieur` (f. 71r l. 8) and in `ce [TO3] tenant` (l. 15), strictly distinct from 1-cross `TO = m`. |
| **Phantom signs (`f68v.l13#1`, `l.18#5`)** | **`XS` = NULL** | **C** (`tier1_cross_letter`) | **CONFIRMED WITH CAVEAT.** Visually verified on `zoom_f68v_l18_part1.png` and `z_f71r_l08_vouloit_faire.png`: 6-spoke asterisk `XS` is undeniably unglossed between `le` and `sieur` on fr. 15567 f. 71r l. 8 and null at both fr. 15568 positions (3/3 nulls). **Auditor caveat:** A visually similar 2-bar asterisk appears on fr. 15567 f. 71r l. 13 (`cmp_starred_X.png` panel 2) near the gloss `d Na[varre]` followed by an unglossed sequence; recorded transparently. |
| **Phantom `u` (`f68v.l11#5` before `sainct`)** | **`H1` = NULL** | **C** (`tier1_cross_letter`) | **CONFIRMED CROSS-LETTER.** Visually verified on `compare_all_H.png` and `z5_f71r_l06_bergerac_H.png`: wide upright 1-bar capital `H` (crossbar starts at left stem) is unglossed after `bergerac` on fr. 15567 f. 71r l. 6, cleanly distinct from all 7 slanted `tt` (`H = u`). |
| **Baseline f. 69r `XX`, `G9`, `M` & DEV `7`, `9`, `9S`** | **`l`, `b`, `le`, `c`, `y`, `f`** | **C** (`tier1_cross_letter`) | **ALL 6 UPGRADED TO CROSS-LETTER ATTESTED.** `XX` is actually in Tomokiyo col `l` row 4 and glossed `ll` 3× in fr. 15567; `G9` is glossed `b` in fr. 15567 & fr. 15566; `M = le` attested 3× on fr. 15567 f. 71v; `7 = c` glossed on fr. 15567 & fr. 15566; `9 = y` attested in `luy` on fr. 15567 f. 71v l. 5; `9S = f` attested in `face`/`fort` on fr. 15567 f. 71v. |
| **Clear-to-cipher `bt`-ligature (`f68v.l04#1`, `l.15#1`)** | **`BT` = NULL (entry mark)** | **C** (`tier2_intra_2x`) | **CHALLENGED AS INTRA-DOCUMENT ONLY → TIER 2 ONLY.** Visually verified on `zoom_f68v_l04_bt_blot.png` & `zoom_f68v_l15_bt_Y4.png`; confirmed NOT plain `et` by `@archivist` and zero letters in f. 69r. Absent from fr. 15567/15566 → excluded from Tier 1. |
| **Baseline f. 69r singletons `X8`, `UU`, `c`** | **`ville`, `pou`, `n`** | **C** (`tier3_f69r_1x`) | **CHALLENGED AS SINGLETONS → TIER 3 ONLY.** Visually inspected on `zoom_f68v_l11_X8_NUL_H.png` (clean ribbon `∞`, NOT a blotted 8), `zoom_f68v_l06_BAR_UU.png` (compact slashed `u`), and `zoom_f68v_l07_G9_c_TO.png` (unclosed circle allograph of `o = n`). Absent from fr. 15567/15566 → strictly excluded from Tiers 1 & 2! |
| **Ink blot `?` (`f68v.l04#7`)** | **`?` = `<UNMAPPED>`** | **M** (`unresolved_M`) | **KEPT STRICTLY UNMAPPED.** Solid black ink-out blot between `o` (`n`) and `S` (`s`) of `mon<?>sieur` (`zoom_f68v_l04_bt_blot.png`); all 8 letters of `monsieur` are decoded intact around it. Counted as a hole in strict reporting and broken out separately in excl.-blot reporting. |
| **Margin tail `9Q AL` (`f68v.l17#18–19`)** | **`9Q`, `AL` = `<UNMAPPED>`** | **M** (`unresolved_M`) | **KEPT STRICTLY UNMAPPED (HOLE).** Visually verified on `raw5x_f68v_l17_end_9Q_AL.png` & `zoom_f68v_l17_end_doute_9arch.png`: straight-stemmed `9`/`q` + tall arch-loop `∩σ` between `doute` and `@` (`que`). Zero counterpart on f. 69r and absent from fr. 15567/15566. Enforced as UNMAPPED Grade M + 1 unread word (extent unknown) on the read bar. |

### 3.2 Grading Discipline & Minor Cross-Report Corrections Enforced
- **Zero Grade-H claims:** Because no surviving 16th-century key table exists for Aubeterre (Tomokiyo's chart is itself reconstructed from the interlined letter BnF fr. 15567 f. 71), **0 entries** in `work/key_reconciled.tsv` are graded `H`; all known-plaintext attestations are accurately graded **`C`** and stratified by witness independence (`tier1_cross_letter` vs `tier2_intra_2x` vs `tier3_f69r_1x`).
- **Internal cross-report cleanups caught by audit:**
  1. `work/archivist_report.md` l. 224 cites `"an deueir"` from the obsolete baseline decode; Pass 3 resolves `f68v.l14#2` (`DM = o`) to **`an deuoir`**.
  2. `work/comparative_key_atlas.tsv` row 53 (`BAR`) cites `f.68v ll.5, 6, 9, 10`; Pass 3 confirmed `f. 68v l. 9` has blank paper (no `BAR`), so `BAR` occurs **3×** (`ll. 5, 6, 10`) — corrected in `work/key_reconciled.tsv`.
  3. `work/comparative_key_atlas.tsv` row 71 (`X8`) retained baseline `LABELS.md`'s *"heavy blotted figure-8"* description; direct crop inspection (`zoom_f68v_l11_X8_NUL_H.png`) confirms a clean horizontal ribbon/infinity-loop (`∞`) — corrected in `work/key_reconciled.tsv`.

---

## 4. Exact Quantitative Metrics & Sensitivity Analysis

All figures below are deterministically computed by `work/verify_decode.py` from `work/transcription_pass3.tsv` + `work/key_reconciled.tsv` (`work/verify_metrics.json`), strictly enforcing Cyphersolver Conventions:
- **Cipher words only (16 Nov 2026):** Clear-text spans (`a lauanture`, `a quoy`, `et`, `m'an serois`, struck-out `~~auparauāt~~`, and `honores moy tant mōsieur ∴`) and the authorially spiral-cancelled ~7-sign tail of `f. 68v l. 16` are excluded from both numerator and denominator.
- **Holes counted by words (14 Nov 2026):** Unmapped `BB` (`prince de Condé`) counts as **3 unread words** when unmapped in Tiers 1 & 2; unmapped `9Q AL` (extent unknown) counts as **1 unread word**; any word containing an unmapped token counts as a hole.
- **No short-text floor (19 Nov 2026):** Total cipher words = **76** (≥ 40), so the 95% bar applies strictly (**≥ 73/76 = 96.05%**, i.e. at most **3 holes**).

### 4.1 Token-Level & Word-Level Performance Across Evidentiary Tiers

| Metric | Baseline Repo (`transcription.txt` + `key.tsv`) | Pass 3 — **Tier 1** (Strict Cross-Letter Only: 56 labels) | Pass 3 — **Tier 2** (Zero Singletons: +`DM`/`BT`, 58 labels) | Pass 3 — **Tier 3** (Full Reconciled: +4 f.69r singletons, 62 labels) |
|---|---|---|---|---|
| **Active cipher tokens** | 291 (217 f.68v + 74 f.70r) | **292** (218 f.68v + 74 f.70r) | **292** (218 + 74) | **292** (218 + 74) |
| **Distinct active labels** | 54 | **65** | **65** | **65** |
| **Mapped active tokens** | 284/291 (97.59%)* | **281/292 (96.23%)** | **285/292 (97.60%)** | **289/292 (98.97%)** |
| **Unmapped active tokens** | 7 (`?`×2, `f`, `a`, `B8`, `EQ`, `7zE`) | **11** (`?`, `9Q`, `AL`, `BB`, `X8`, `UU`, `c`, `DM`×2, `BT`×2) | **7** (`?`, `9Q`, `AL`, `BB`, `X8`, `UU`, `c`) | **3** (`?`, `9Q`, `AL`) |
| **Verified null tokens** | 6 (`NUL`×3, `BAR`×3) | **13** (`NUL`×2, `BAR`×3, `TO3`×2, `XS`×2, `EQ`×1, `7z`×2, `H1`×1) | **15** (+`BT`×2) | **15** (+`BT`×2) |
| **Total cipher words** | ~77 (withdrawn; l.18 garbled) | **76** | **76** | **76** |
| **Sure cipher words (strict, incl. `?` blot)** | *(decoded, not read)* | **66 / 76** (10 holes) | **68 / 76** (8 holes) | **74 / 76** (2 holes) |
| **Read share (strict)** | *(not read)* | **86.84%** | **89.47%** | **97.37%** |
| **Sure cipher words (excl. scribal blot `?`)** | — | **67 / 76** (9 holes) | **69 / 76** (7 holes) | **75 / 76** (1 hole) |
| **Read share (excl. blot `?`)** | — | **88.16%** | **90.79%** | **98.68%** |
| **Passes 95% Read Bar?** | No | **No** (Read in part) | **No** (Read in part) | **YES** (97.37% / 98.68%) |

*\*Note on baseline mapped tokens: 284/291 superficially mapped tokens included **17 paleographic/key errors** producing corrupted words (`prince c`, `l'atraper a`, `u sainct`, `metrois m`, `tuou lontiers`, `andeueir`, `it`, `urer ile`, `faillrr fe doute y`, `aletlettrocutst<f>ln`, `de me m`, `t<a>`, `·cr<B8>use a`). Pass 3 eliminates **100%** of those corrupted words.*

### 4.2 Sensitivity Checks (Zero Ambiguity)
1. **If `aseu-urer` (`f68v.l15–16`, line-break dittography across struck `~~auparauāt~~`) were additionally penalized as a 3rd hole** (despite every letter being mechanically decoded from Tomokiyo's cross-letter key and confirmed by the 1584 interlinear glosses `a s e [u] / u r e r`): Tier 3 strict read share would be **73/76 = 96.05%** — **still passing the 95% read bar!**
2. **If French apostrophe elisions (`d'aupres`, `l'atraper`, `n'i`) are split into 2 words each** (total cipher words = 79): Tier 3 strict = **77/79 (97.47%)** [78/79 = 98.73% excl. blot]; Tier 1 strict = **69/79 (87.34%)**.
3. **If the two unmapped `BT` clear-to-cipher boundary marks in Tier 1 are counted as 2 unknown-extent holes** (denominator = 78): Tier 1 strict = **66/78 (84.62%)** [67/78 = 85.90% excl. blot].
4. **If `c` (`f68v.l07#4`, open-drawn circle in `bien`) is merged as a paleographic allograph of `o = n`:** Tier 1 rises to **67/76 (88.16%)** and Tier 2 rises to **69/76 (90.79%)** [70/76 = 92.11% excl. blot].

---

## 5. Cyphersolver Conventions & Repository Classification Assessment

1. **Why baseline `targets/aubeterre1584/profile.json` has `outcome.class: "not read"` and `state: "decoded, not read"`:**
   - Under `CONTRIBUTING.md` (*"Review and merging"*) and `README.md` (*"A reading must read"*), a target cannot carry class `read` or `read in part` until a reviewer **other than the author** reads the prose against its English translation and records `reading_review` (grade A or B). PR #2925 submitted the folder with `state: "decoded, not read"` (which `docs/_texts.py` keeps under `class: "not read"`) because no independent reviewer had yet reviewed it and `f. 68v l. 18` + `ll. 13–17` + 6 open signs were still unresolved.
2. **Outcome Method Taxonomy (`read from existing decipherment` vs `read with known key`):**
   - `README.md` (*"Outcome method"*) distinguishes **Read from existing decipherment** (complete contemporary decipherment exists on f. 69r — `prior_solution.exists: "in archive"`) from **Read with known key** (applying Tomokiyo's published Aubeterre key, now extended from primary scans of fr. 15567 ff. 71r–72v and fr. 15566 f. 74v).
   - Where both routes apply, Cyphersolver Conventions allow either classifying by the primary archival route (`read from existing decipherment`, matching maintainer comment #4 on PR #2925 comparing #2746) OR recording split `outcome.parts` documenting both (1) archival collation of the contemporary f. 69r decipherment (`read from existing decipherment`, complete) and (2) cross-letter key extension & mechanical verification of ff. 68v/70r (`read with known key`, **97.37%** full reconciled / **86.84%** strict cross-letter).
3. **Remaining Open Items for `NOTES.md` (`## Remaining gaps` & `## Escalation`):**
   - **Escalation item now closed:** *"Tomokiyo's source letter fr. 15567 ff. 71–72"* has been thoroughly re-read at native BnF IIIF resolution (`work/comparatist_report.md`).
   - **Gaps remaining honestly open:**
     * `9Q` & `AL` (`f. 68v l. 17#18–19`, right margin after `doute`, blocker: `open-codes` / unattested in fr. 15567, fr. 15566, and f. 69r).
     * `?` (`f. 68v l. 4#7`, solid ink blot inside `mon[?]sieur`, blocker: `illegible`).
     * Four f. 69r-only singletons (`BB`, `X8`, `UU`, `c`) and two fr. 15568-only 2× signs (`DM`, `BT`) awaiting additional Aubeterre sibling letters (e.g., BnF fr. 15568 f. 104 noted in the BnF catalogue!) for cross-letter confirmation.
     * Independent human maintainer `reading_review` (grade A or B) required before any repository publication status change.
