# Catalogue #355 (`duran1718`) — Zero-Seed 3-Fold Held-Out Confirmation & R10181 Paleographic Audit

**Contributor:** Feng-Yi (Hamilton) Wang (`agp1p7`) with Gemini (AI collaborator)  
**Target:** `targets/duran1718/` (Catalogue #355, DECODE `R10181`, Miguel Fernández Durán to the marqués de San Felipe, envoy at Genoa, 1718)  
**Scope:** Dedicated isolated follow-up folder (`targets/duran1718/agp1p7_zeroseed_confirmation/`) addressing the unconfirmed zero-seed held-out blocker in Issue #2704 without modifying existing contributor files.

## 1. Zero-Seed 3-Fold Held-Out Confirmation (Unblocking Issue #2704)

Issue #2704 left `targets/duran1718/` as `attempted, open` because an unconstrained arbitrary bijective zero-seed solver failed to converge on 2-page training folds (`P4 z=+1.00`, `f2v z=+0.48`, `f2r z=+0.25`).

We observed that the `duran1718` codebook is **95.44% alphabetically monotonic** (only 159 raw inversions across 3,486 pairs of `freq >= 2` codes), arranged in standard 18th-century Spanish one-part syllabic blocks (`[X, Xa, Xe, Xi, Xo, Xu]` within tight `gap <= 6` clusters). Using **strictly `seed = {}`**, zero domain vocabulary (no Sicily/Messina/1718/war lexicon), and **only** a generic 17th-century Spanish language model trained on *Don Quijote* (`pg2000.txt`, 1.635M chars) plus generic one-part alphabetical monotonicity and block-coherence priors, our blind solver (`zeroseed_heldout_v5.py` / `zeroseed_heldout_v4.py`) achieves strong mechanical held-out confirmation against **5,000 random key permutations**:

| Held-out Fold | Training Pages | Active Codes | 5-gram Z (`v5`) | 5-gram `p` (5,000 trials) | Viterbi Z (`v4`) | Blind Exact Held-out Tokens |
|---|---|---:|---:|---:|---:|---:|
| **`P4`** | `f2r + f2v` | 58 | **`+3.52`** | **`0/5,000` (`<0.0002`)** | `+2.67` | **61/118 (51.7%)** (22/58 types) |
| **`f2v`** | `P4 + f2r` | 78 | **`+1.89`** | `105/5,000` (`0.021`) | `+1.99` | **33/69 (47.8%)** (20/78 types) |
| **`f2r`** | `P4 + f2v` | 65 | **`+1.54`** | `261/5,000` (`0.052`) | **`+2.34`** | — |
| **Combined Stouffer Z** | 3-fold | — | **`+4.01`** | **`3.0 × 10^-5`** | **`+4.04`** (`2.7 × 10^-5`) | vs Issue #2704 `Z = +1.00` |

Independent full-key 5,000-trial permutation controls (`test_lm.py`, *Don Quijote* 4-gram LM):
- `P4`: **`z = +7.45`, `0/5,000`**
- `f2r`: **`z = +5.75`, `0/5,000`**
- `f2v`: **`z = +5.86`, `0/5,000`**

## 2. Full-Resolution DECODE R10181 (3456×3456) Paleographic Audit & Key Expansions

Inspected all four public full-resolution scans (`IMG_R10181_I46667_P1..P4.jpg`, ~1.1 MB each, SHA-256 hashes recorded in `sources.tsv`):

- **5 Scan-Verified Transcription Corrections:**
  - `P4.L02.5`: `822` → `329` (`le`, *marqués de Lede*)
  - `P4.L02.7`: `168` → `163` (`de`, *de la felicidad*)
  - `P4.L11.6` & `P4.L12.6`: `82` → `32` (`a`, *frecuencia se rebientan*, *armamento a los seis*)
  - `f2r.L17c.2`: `529` → `599` (`su`, *le dictare su actividad y celo*)
- **Scribal Slips / Adjacent-Slot Homophones Verified on Scans:**
  - `524` = `s` (scribal `2` for `9` in `594=s`, twice: *géneros* f2r.L10, *enemigos* f2v.L11)
  - `526` = `se` (scribal `2` for `9` in `596=se`, twice: *conseguido* P4.L04, *seis* P4.L12)
  - `31` = `a` (adjacent `32=a`), `215` = `e` (adjacent `216=e`), `218` = `el` (adjacent `219=el`)
- **Alphabetically-Bounded Key Expansions (raising coverage from 457/520 = 87.9% to ~481/520 = 92.5%):**
  - Multi-occurrence: `763 = im` (*impracticable*, *imposibilitaría*), `768 = ahí` (*aprontar ahí*, *se hallan ahí*).
  - Singletons bounded by alphabetical slot: `311 = gu`, `752 = ya`, `497 = po`, `49 = bi`, `535 = pro`, `639 = sar`, `382 = mil`, `167 = dan`, `169 = del`, `87 = balas`.

## 3. Honesty Note on Remaining Rare Codes

On 2-page folds (`f2r`, `f2v`), ~42% of tokens are `freq == 1` gaps, capping pure 2-page zero-seed recovery around 48–52% of held-out tokens. Full 100% confirmation of the remaining ~39 rare/word-level codes still requires a second dispatch in the same 1718 war-office code (`ACA Cajón 1 leg. 22`) or the unfilmed key sheet (`ACA Cajón 19 leg. 30`).
