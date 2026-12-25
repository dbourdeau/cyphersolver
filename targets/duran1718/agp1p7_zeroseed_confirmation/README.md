# Catalogue #355 (`duran1718`) — Zero-Seed 3-Fold Partial Held-Out Signal & R10181 Paleographic Audit

**Contributor:** Feng-Yi (Hamilton) Wang (`agp1p7`) with Gemini (AI collaborator)  
**Target:** `targets/duran1718/` (Catalogue #355, DECODE `R10181`, Miguel Fernández Durán to the marqués de San Felipe, envoy at Genoa, 1718)  
**Scope:** Dedicated isolated follow-up folder (`targets/duran1718/agp1p7_zeroseed_confirmation/`) investigating the zero-seed held-out blocker in Issue #2704 without modifying existing contributor files.

## 1. Zero-Seed 3-Fold Partial Held-Out Signal (with Within-Initial-Letter Shuffled Null)

Issue #2704 left `targets/duran1718/` as `attempted, open` because an unconstrained arbitrary bijective zero-seed solver failed to converge on 2-page training folds (`P4 z=+1.00`, `f2v z=+0.48`, `f2r z=+0.25`).

The `duran1718` codebook is **95.44% alphabetically monotonic** (159 raw inversions across 3,486 pairs of `freq >= 2` codes), arranged in standard 18th-century Spanish one-part syllabic blocks (`[X, Xa, Xe, Xi, Xo, Xu]` within tight `gap <= 6` clusters). Using **strictly `seed = {}`**, zero domain vocabulary (no Sicily/Messina/1718/war lexicon), and generic Spanish character/word models plus alphabetical monotonicity and block-coherence priors (`zeroseed_heldout_v4.py`, `zeroseed_heldout_v5.py`), we obtain a **partial held-out signal** — not a full confirmation.

Because an unrestricted permutation null gives credit to alphabetical ordering alone, `control_within_letter.py` evaluates every saved `v4` and `v5` blind map against a **5,000-trial within-initial-letter shuffled null** (shuffling values *only* within each initial-letter bucket so alphabetical order is preserved), using only the repository's `../../../lang/lexicons/es.json.gz` 4-gram LM against `../ciphertext.tsv` and `../key_ciphertext_only.tsv`:

### Within-Initial-Letter Shuffled Null (5,000 trials, `control_within_letter.py`)

| Run | Held-out Fold | Training Pages | Active Types | Real 4-gram | Within-Init Null (μ ± σ) | Within-Init Z | Beats / 5,000 (`p`) | Exact Type Agreement | Exact Held-Out Token Agreement |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`v5`** | `P4` | `f2r + f2v` | 58 | `-3.7952` | `-4.8196 ± 0.5126` | **`+2.00`** | `88 / 5,000` (`0.0176`) | `22 / 58` (`37.9%`) | `61 / 118` (`51.7%`) |
| **`v5`** | `f2r` | `P4 + f2v` | 65 | `-4.3721` | `-5.4769 ± 0.6574` | **`+1.68`** | `164 / 5,000` (`0.0328`) | `6 / 65` (`9.2%`) | `23 / 122` (`18.9%`) |
| **`v5`** | `f2v` | `P4 + f2r` | 78 | `-4.1277` | `-4.5607 ± 0.4414` | **`+0.98`** | `820 / 5,000` (`0.1640`) | `20 / 78` (`25.6%`) | `33 / 69` (`47.8%`) |
| **`v5`** | **3-fold Stouffer Z** | — | — | — | — | **`+2.69`** | — | — | — |
| **`v4`** | `P4` | `f2r + f2v` | 58 | `-3.5192` | `-4.8056 ± 0.5841` | **`+2.20`** | `17 / 5,000` (`0.0034`) | `12 / 58` (`20.7%`) | `40 / 118` (`33.9%`) |
| **`v4`** | `f2r` | `P4 + f2v` | 65 | `-4.9629` | `-5.5808 ± 0.6515` | **`+0.95`** | `968 / 5,000` (`0.1936`) | `3 / 65` (`4.6%`) | `9 / 122` (`7.4%`) |
| **`v4`** | `f2v` | `P4 + f2r` | 78 | `-4.3354` | `-4.3569 ± 0.3971` | **`+0.05`** | `2,454 / 5,000` (`0.4908`) | `5 / 78` (`6.4%`) | `8 / 69` (`11.6%`) |
| **`v4`** | **3-fold Stouffer Z** | — | — | — | — | **`+1.85`** | — | — | — |

Reference ceiling on `../key_ciphertext_only.tsv` (`es.json.gz` 4-gram LM, 5,000 trials):
- **Within-initial-letter null (`control_within_letter.py`)**: `P4 z = +4.88` (`0/5,000`), `f2r z = +3.19` (`1/5,000`), `f2v z = +3.65` (`0/5,000`).
- **Unrestricted permutation null (`test_lm.py`)**: `P4 z = +4.26` (`0/5,000`), `f2r z = +3.68` (`0/5,000`), `f2v z = +3.18` (`1/5,000`).

Limits of this test: the two solver designs (v4, v5) were written after the key was known, so only the starting values are blind, not the design. `../ciphertext.tsv` and the key file are unchanged; the proposals in section 2 are not applied, and the figures above are for the uncorrected transcription.

### Reproduction

All scripts read `../ciphertext.tsv`, `../key_ciphertext_only.tsv`, and `../../../lang/lexicons/es.json.gz` via relative paths with zero local dependencies:

```bash
python3 targets/duran1718/agp1p7_zeroseed_confirmation/control_within_letter.py
python3 targets/duran1718/agp1p7_zeroseed_confirmation/test_lm.py
```

## 2. Full-Resolution DECODE R10181 (3456×3456) Paleographic Audit & Standalone TSV Patches

Inspected all four public full-resolution scans (`IMG_R10181_I46667_P1..P4.jpg`, ~1.1 MB each). All proposed patches are isolated in standalone TSV files with a `scan_evidence` column describing what the primary R10181 scan shows for each entry:

- **[`ciphertext_corrections.tsv`](ciphertext_corrections.tsv)**: 9 transcription corrections. Five are the contributor's (`P4.L02.5` `822→329`, `P4.L02.7` `168→163`, `P4.L11.6` & `P4.L12.6` `82→32`, `f2r.L17c.2` `529→599`); the maintainers' review of 25 Dec 2026 sees four of them on the scan and finds `P4.L11.6` doubtful. Four were added in that review (`f2r.L10.11` and `f2v.L11.8` `524→594`, `P4.L04.1` and `P4.L12.9` `526→596`).
- **[`key_additions.tsv`](key_additions.tsv)**: 15 proposed key additions (`524=s` and `526=se` were taken out on 25 Dec 2026: the sheet has 594 and 596, which are in the key already; 3 adjacent-slot homophones `31=a`, `215=e`, `218=el`; 2 multi-occurrence additions `763=im`, `768=ahí`; and 10 alphabetically-bounded singletons `49=bi`, `87=balas`, `167=dan`, `169=del`, `311=gu`, `382=mil`, `497=po`, `535=pro`, `639=sar`, `752=ya`).

## 3. Honesty Note on Scope and Remaining Rare Codes

This work establishes a **partial held-out signal** (`v5` within-initial-letter Stouffer `Z = +2.69`, `P4` `z = +2.00` with `51.7%` exact held-out tokens, `f2r` `z = +1.68` with `18.9%`, `f2v` `z = +0.98` with `47.8%`), **not** a full zero-seed confirmation. On 2-page folds (`f2r`, `f2v`), ~42% of tokens are `freq == 1` gaps, capping pure 2-page zero-seed recovery. Full confirmation of the remaining ~39 rare/word-level codes still requires a second dispatch in the same 1718 war-office code (`ACA Cajón 1 leg. 22`) or the unfilmed key sheet (`ACA Cajón 19 leg. 30`).
