# Cyphersolver Catalogue No. 566 (`nassau1620`) — Complete Key Resolution, Nomenclator Mapping, and First Decryption of Two Unworked 1620 Letters

## Overview

This package documents a complete, reproducible cryptanalysis of **Cyphersolver Catalogue No. 566** — the 1619–1620 encrypted correspondence of **Count Willem Lodewijk of Nassau-Dillenburg** (*Wilhelm Ludwig Graff zu Nassau*, Stadtholder of Friesland, 1560–1620) to his brother **Count Johann VII of Nassau-Siegen**, preserved at the **Hessisches Hauptstaatsarchiv Wiesbaden (`HHStAW`)**:

- **Encrypted Letters:** `HHStAW Abt. 171 Nr. S 995`
- **Primary Cipher Key Book:** `HHStAW Abt. 171 Nr. C 667` (scans `42–55`)

### Summary of Contributions (Three Completed Routes)

| Route | Scope | Archival Source | Deterministic Coverage | Verification |
|---|---|---|---|---|
| **Route 3** | Existing `targets/nassau1620` unresolved nomenclators (`L1`, `L3`, `L5`, `PS`) + encrypted datelines | `S 995` (`00018.jpg`–`00019.jpg`, `00037.jpg`–`00049.jpg`) | **41 / 42 (97.6%)** nomenclators + **5 / 5** datelines/clear | 3 strictly blind audit batches + `verify_all.py` |
| **Route 1** | **Previously unworked letter**: `Datum Hage den 24/14 Februarii 1620.` | `S 995` (`00023.jpg` R + `00024.jpg` L; 35 mixed/cipher lines) | **155 / 165 (93.9%)** strict cipher tokens (`10` honest `[?]` spans) | Independent blind audits + 12× re-checks + `verify_all.py` |
| **Route 2** | **Previously unworked long letter**: `Datum Hage den 22/12 Martius 1620` (`fol. 22r–23r`) | `S 995` (`00020.jpg` R, `00021.jpg` L/R; 73 cipher lines + 8-line clear postscript) | **410 / 464 (88.4%)** overall (`97.1%` on 16-line `22v` climax; `100.0%` on `23r`) | Strictly blind audit (`0` violations) + 12× `Vocabula.` verification + `verify_all.py` |

---

## Complete Four-Layer Cipher Specification (`C 667` Scans `42–55`)

1. **Pigpen Substitution Grid (`C 667` scan `55` right, upper `"1620"` grid):**
   | Cell Shape | Code | 0 dots | 1 dot (`.`) | 2 dots (`:`) |
   |---|---|---|---|---|
   | `┘` | `J` | `a` | `k` | `t` |
   | `凵` | `U` | `b` | `l` | `u / v` |
   | `└` | `L` | `c` | `m` | `w` *(rapid allograph `⊿`)* |
   | `コ` | `D` | `d` | `n` | `x` |
   | `□` | `O` | `e` | `o` | `y` |
   | `匚` | `C` | `f` | `p` | `z` |
   | `┐` | `7` | `g` | `q` | — |
   | `冂` | `N` | `h` | `r` | — |
   | `┌` | `F` | `i / j` | `s` | — |

   - **Scribal Allograph (`⊿ = L2 = w`):** On `fol. 22r–22v`, the chancery scribe frequently writes `└:` (`w`) in one continuous rapid stroke by slashing diagonally across the two interior dots, forming a right triangle `⊿` (distinct from the scan-54 equilateral null `Δ`).

2. **Nomenclator Tables (`C 667` scans `42–54`):**
   - `A` (`42–44`): Protestant Electors & Princes (`As = Printz Moritz.`, `Am = Printz Henrich.`, `A‾ = Marggrave von Anspach.`, `Aₒ = Der von Anhalt.`)
   - `B` (`44` right): Kings (`B = König inn Böhmen.`)
   - `D` / `T` (`44` right): Cities (`D. = Hage.`)
   - `Q` / `V` (`49`): Territories & military ranks (`Q = Pfaltz.`, `+Q = Gülich.` [= Jülich], `V = General.`, `°V° = Obrist Lieütenant.`, `V+ = General Obrist Lieutenant.`)
   - `S` (`51`): Months (`Martius.`, `December.`)
   - `W` / `X` / `Y` (`54`): Numerals (units, hundreds, thousands) used in dual-calendar New Style / Old Style dates (10-day 17th-century gap).

3. **Nulls (`Nüllen. ω`, `C 667` scan `54` right):**
   - Active nulls in 1620 letters: `{3}`, `{E}` (`ε`), `{w}` (`ω`), and `∇` in `PS 53r`.
   - Note: `Nüllen. ω` contains **zero** pure dot-cluster symbols.

4. **High-Frequency Word Dot-Clusters (`Vocabula.`, `C 667` scan `55` left column):**
   - Identified via strictly blind auditing of `fol. 22r–22v`: dot-cluster symbols are **not** nulls, but active `Vocabula.` words from scan `55` left:
     - Row `3` (`∴` upward 3-circle triangle) = **`die`** (`22r L31`)
     - Row `4` (`: °` right-pointing 3-circle triangle) = **`das`** (`22v L08`, `22v L23` [dittography before pigpen `das`])
     - Row `8` (5-circle open `C`/pentagon) = **`wir`** (`22r L30`)
     - Row `9` (inline 4-dot vertical stem crossed at 3rd dot) = **`ihr`** (`22v L08`, blind-confirmed)

---

## Prior-Publication & Archival Novelty Check

To verify whether the two newly decrypted letters (`1620 Febr. 14/24` and `1620 Martius 22/12`) had been previously published in plaintext:

- **Direct Full-Text Check of the Canonical Edition:** We downloaded and searched the complete digitized text (~1.65M characters) of Guillaume Groen van Prinsterer, *Archives ou correspondance inédite de la maison d'Orange-Nassau*, 2e série, Tome II (1600–1625, Utrecht: Kemink et Fils, 1858; Internet Archive `archivesoucorres02groe`).
  - Result: **Complete publication gap between May 1619 (p. 567) and 14 April 1620 (p. 568).** Zero Willem Lodewijk letters from February or March 1620 appear in the volume, and zero occurrences of distinctive phrases (`terriculamentis`, `verbrennen`, `Landsberg`, `Lippisch`, `Milanen`, `Gülich`).
- **Open-Web & Archival Checks:** Zero matches across digital archives and open-web indices for the exact dates or distinctive phrases of either letter.
- **Honest Caveat:** Non-digitized print-only regional journals or footnotes in unindexed volumes of *Briefe und Akten* cannot be exhaustively ruled out without physical library access, but both letters appear to be **unpublished primary sources** from the beginning of the Thirty Years' War.

---

## Verification & Reproducibility

Zero external dependencies (Python 3 standard library only). From the root of this package, run:

```bash
python3 scripts/verify_all.py
```

Expected result: **exit code `0`**, printing deterministic round-trip verification for:
- All **42** `targets/nassau1620` nomenclators + **5** datelines/clear rows (`data/nassau1620_nomenclator_resolved.tsv`)
- All **73** cipher lines + encrypted dateline of **`1620 Martius 22/12`** (`fol. 22r–23r`)
- All **35** mixed/cipher lines of **`1620 Febr. 14/24`** (`00023.jpg` R)

### Epistemic Honesty Policy
Every faint, rubbed, or ink-blotted microfilm span that cannot be read unambiguously is left explicitly marked `[?Nc:SHAPES]` with its observed cell-wall pattern rather than force-fitted.

---

## Package Contents

- `README.md` — Project overview, 4-layer cipher spec, and verification guide
- `PR_DESCRIPTION.md` — Ready-to-use GitHub Pull Request description for `dbourdeau/cyphersolver`
- `data/nassau1620_nomenclator_resolved.tsv` — Structured resolution table for all 42 `targets/nassau1620` nomenclators + 5 datelines
- `reports/letter_1620feb24_en.md` — Full scholarly report & English translation of `1620 Febr. 14/24` (Route 1)
- `reports/letter_1620mar22_en.md` — Full scholarly report & English translation of `1620 Martius 22/12` (Route 2)
- `scripts/nassau_cipher.py` — Deterministic 1620/1606 pigpen encoder/decoder
- `scripts/verify_all.py` — Portable all-in-one assertion test suite for Routes 1, 2, and 3
