# Track U3: Kod St I Pooled 113-Dispatch Key Expansion Report

## 1. Corpus Inventory & Codebook Structure
- **Local corpus pooled:** **113** `*kodst1920*` dispatches (`227_kodst1920no50631_id6256` through `345_kodst1920no44267_id6689`), totaling **12,484** four-digit code units (`12,444` clean + `40` damaged) and **8,417** total cipher words.
- **`origin/main` overlap check:** `origin/main` contains `targets/kodst1920` (212 telegrams) and `targets/kodst1920b`. Cross-checking catalogue IDs shows **0 / 113 overlap** — all 113 local dispatches are strictly local-only.
- **Language & cipher family:** **Polish** (Polish General Staff `Kod St I`, 1919–1920, NDWP Division II), NOT Russian Red Army. Each telegram is a 4-digit syllabic/lexical code superenciphered by a per-sheet 10-digit substitution and packed in 5-digit transmission groups.
- **Codebook ordering & clustering (`origin/main:targets/kodst1920/key.tsv`, 3,142 rows: 149 Grade A, 1,195 Grade B, 1,783 Grade C, 15 unvalued):**
  - **Random two-part homophonic codebook:** Spearman rank correlation between 4-digit code number and Polish alphabetical order across all 1,240 alphabetic Grade A/B entries is **$\rho = 0.0126$**; adjacent alphabetical inversions = **625 / 1,239 (50.4%)** vs 50.0% random expectation.
  - **Uniform first-digit blocks:** Every `0xxx`–`9xxx` block contains 115–150 Grade A/B entries with uniform mixtures of 1-char letters, stems (`len >= 4`), digits, and `^N` prefix-truncation operators.
  - **Rich homophony:** `.` (10 codes), `w` (9), `i` (9), `,` (8), `się` (8), `e` (7), `ski` (7), `n` (6), `z` (6), `na` (6).
  - **Prefix-truncation operator `^N`:** When a code unit `u` is followed by a cut marker `^N` (e.g., `^3`, `^4`, `^6`), `u` is truncated to its first `N` letters before combining with the following suffix (e.g., `1475 (wziąć) + ^3 + ę + to = wzięto`).

## 2. Ironclad Cross-Dispatch Key Expansion (103 Entries, 805 Occurrences)
Every accepted entry is independently verified in **>= 2 distinct local dispatches** with coherent Polish military grammar/semantics and **zero contradictions** (ambiguous digits, punctuation, and case-ending wildcards `·` were strictly excluded):

| Tier | Entries | Pooled Occurrences | Description |
|---|---:|---:|---|
| **Tier-2: Brand-New Unvalued / OOF** | **30** | **120** | Previously completely unvalued (`""` or out-of-frame), recovered purely from cross-dispatch Polish contexts & `^N` cut constraints |
| **Tier-1B: Grade-C Cross-Verified** | **70** | **647** | Previously Grade-C in `targets/kodst1920/key.tsv` (many already decided in 12 Dec 2026 `VALUE_CONFLICTS.md` awaiting independent review), independently confirmed across 2–35 local dispatches |
| **Tier-1A: Disputed Grade-B Confirmed** | **3** | **38** | `5763 = ć` (18 disp), `9588 = szef` (`^3 = sze`, 11 disp), `4683 = ć` (9 disp) |
| **Total** | **103** | **805** | Full table in [`kodst_new_entries.tsv`](kodst_new_entries.tsv) |

### Top 15 Brand-New Unvalued / Out-of-Frame Recoveries (Tier-2)
| Code | Value | English Gloss | Dispatches (Occ) | Cross-Dispatch Proof |
|---|---|---|---|---|
| `1475` | `wziąć` | to take (`^3` -> `wzi-`) | 8 (10) | `proszę wziąć te uwagi` (no42991), `należy wziąć udział` (no3893 x2), `wzięto` via `^3+ę+to` (no32665, no38753, no38391 x2, no22836, no69) |
| `8621` | `można` | one can / possible | 7 (7) | `można poczynić` (no36553a), `można wstrzymać` (no42991), `można korzystać` (no22834), `można by` (no48763), `można było` (no1005) |
| `1273` | `dźwin` | Dvina River (stem) | 6 (8) | `między Dźwiną a Berezyną` (no28400), `między Dźwiną a Prypecią` (no27383, no22836), `na północ od Dźwiny` (no4321a, no2377) |
| `6184` | `linja` | front line (fem. nom.) | 6 (8) | `linja frontu` (no31883, no3805 x2), `linja ta będzie` (no5622), `linja graniczna` (no3805), `obecna linja frontu znajduje` (no3805) |
| `0165` | `naszych` | of our (gen/loc pl.) | 6 (6) | `wojsk naszych` (no53630), `cofaniu się naszych wojsk` (no4321a), `naszych zamiarów` (no6802), `w naszych ...ach` (no11200, no11963) |
| `2546` | `polskiej` | Polish (fem. gen/loc) | 5 (5) | `do armji polskiej` (no47152), `misji polskiej` (no33386), `w armji polskiej` (no47098), `od granicy polskiej` (no3805) |
| `9036` | `krocz` | enter (`w+krocz-`) | 4 (5) | `wkroczenia wojsk naszych/polskich` (no53630, no53359), `wkroczyli dnia` (no57564), `wkroczeniem wojsk bolszewickich` (no57564) |
| `9107` | `pracow` | work / elaborate | 4 (5) | `opracowanie szczegółów` (no53630), `opracowany przez nas plan` (no33650), `współpracować nadal` (no33650), `opracować wiadomości` (no47098) |
| `5771` | `donosić` | to report (`^6` -> `donosi`) | 4 (4) | `telegraficznie donosić` (no35158), `prasa donosi o` (no24872), `donosić telegraficznie o` (no29983), `donosi w` (no57564) |
| `7344` | `sierpnia` | August (genitive) | 4 (4) | All 4 dispatches dated Aug 1920: `w pierwszych dniach sierpnia` (no34318, 5 Aug), `przed 20 sierpnia` (no35823, 12 Aug), `17 sierpnia` (no36672, 19 Aug), `18 sierpnia` (no38335, 25 Aug) |
| `3961` | `prypeć` | Pripyat River | 3 (5) | `między Dźwiną i Prypecią` (no27383, no22836), `od Prypeci do Kijowa` (no22836), `Prypeci, ..., Berezyn` (no3805) |
| `7475` | `grudnia` | December (genitive) | 3 (4) | All 3 dispatches dated Dec 1920: `dnia X grudnia` (no60002, 27 Dec), `dnia 8 grudnia` (no57564, 11 Dec), `dnia 3 grudnia o godz. 24` (no55171, 6 Dec) |
| `4864` | `podaje` | communicates (header) | 3 (3) | All pos `@0`: `Podaje się do wiadomości tekst` (no58447), `Podaje się do wiadomości` (no56015, no12161a) |
| `3106` | `tygodni` | week (stem) | 3 (3) | `tygodniowo do portu` (no24838), `za 1 do 2 tygodnie` (no26366), `2 razy w tygodniu` (no6802) |
| `9157` | `wypadek` | case (`na wypadek`) | 3 (3) | `akcja na wypadek wkroczenia wojsk` (no53630, no53359), `na wypadek wystąpienia` (no211) |

## 3. Exact Before -> After `fraction_read` Lift (113 Dispatches)
- **Clean 4-digit unit coverage:** `9,006 / 12,444` (**72.37%**) -> `9,811 / 12,444` (**78.84%**, **+6.47 pp**, +805 units)
- **Pooled word-level `fraction_read`:** `4,929 / 8,417` (**58.56%**) -> `5,663 / 8,417` (**67.28%**, **+8.72 pp**, +734 exact words)
- **Mean per-dispatch `fraction_read`:** **59.67%** -> **68.44%** (**+8.77 pp**)
- **Dispatches with positive lift:** **110 / 113** (97.3%)
- **Dispatches >= 65% `fraction_read`:** **18 -> 82**
- **Dispatches >= 70% `fraction_read`:** **6 -> 47**

### Top 10 Lifted Dispatches
| Dispatch | Before | After | Lift | Newly Exact Words |
|---|---:|---:|---:|---|
| `296_kodst1920no22834_id6430` | 53.49% | 76.74% | **+23.26 pp** | +10 (7M + 3NV) |
| `230_kodst1920no49517_id6266` | 52.63% | 71.05% | **+18.42 pp** | +7 (7M + 0NV) |
| `298_kodst1920no23572_id6436` | 64.15% | 81.13% | **+16.98 pp** | +9 (9M + 0NV) |
| `253_kodst1920no35823_id6513` | 60.00% | 76.00% | **+16.00 pp** | +4 (2M + 2NV) |
| `309_kodst1920no55171_id6424` | 56.07% | 71.96% | **+15.89 pp** | +17 (9M + 8NV) |
| `292_kodst1920no45835_id6383` | 60.00% | 75.56% | **+15.56 pp** | +7 (5M + 2NV) |
| `228_kodst1920no52809_id6257` | 53.85% | 69.23% | **+15.38 pp** | +2 (2M + 0NV) |
| `241_kodst1920no51291_id6319` | 60.00% | 75.00% | **+15.00 pp** | +3 (3M + 0NV) |
| `287_kodst1920no55650_id6362` | 59.70% | 74.63% | **+14.93 pp** | +10 (7M + 3NV) |
| `260_kodst1920no26473_id7027` | 54.17% | 68.75% | **+14.58 pp** | +7 (6M + 1NV) |

## 4. Reproducible 5,000-Trial Permutation & Held-Out Controls (`control_new_entries.py`)
Evaluated blindly against the disjoint Polish lexicon `lang/lexicons/pl.json.gz` (requiring newly recovered entries to combine morphologically with >= 1 adjacent confirmed Grade A/B unit or `^N` cut marker into a valid Polish word of length >= 4; standalone word hits excluded so permutations are strictly non-trivial):
- **All 103 entries (5,000-trial code-value permutation):** Observed = **137** hits vs Null mean **24.76 +/- 7.55** (max null = 58) -> **`z = 14.87`, `0 / 5,000` exceedances, `p < 0.0002`**.
- **Tier-2 only (30 brand-new unvalued entries, 5,000-trial permutation):** Observed = **12** morphological attachment hits vs Null mean **2.75 +/- 2.96** -> **`z = 3.12`, `10 / 5,000` exceedances, `p < 0.0022`** (even excluding all standalone-word recoveries such as `można`, `naszych`, `polskiej`, `sierpnia`, `grudnia`, `podaje`, `linja`).
- **Held-out 50/50 dispatch split (56 odd vs 57 even dispatches):** Odd half = **59 / 362 (16.3%)**, Even half = **78 / 443 (17.6%)** — consistent cross-dispatch generalization with zero overfitting.

## 5. Colab GPU Status
- No Colab GPU session was started (all pooling, lexicon constraint solving, and 5,000-trial controls completed locally in seconds); zero active Colab sessions.
