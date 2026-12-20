# How the key was recovered

The search derived a partial key from **two frequent digraph translations** (`MS → ER` and `OR → EE`) and used hypothesized German text purely as **fallible soft evidence** when completing each candidate. Allowing hypothesized letters to be wrong was essential: requiring every guessed letter to hold strictly would have excluded the true key.

The recovery combines exact `DK²` symmetries, exact uniform completion counts for partial three-way matchings, differentiable two-pass marginal inference, Sinkhorn tensor scaling, and exact linear-assignment rounding.

## The decisive clues

Statistical language analysis and the repeated-letter pattern in the short final block of `D34a` suggested *Versorgung* and *unterstellt* at the end of `D34a`. A dated historical parallel for *Sonderkommando Dirlewanger* (Knoblauch's transfer instruction on 25 February 1942) suggested *mit Überschreiten der Grenze*.

The soft-hint input combined five working hypotheses across `D34a`, `E72a`, `D67a`, and `D67b` (zero-based plaintext coordinates; `.` denotes an open position):

| Slice | Start | Working hypothesis | Actual raw decryption at that position |
|---|---:|---|---|
| D34a | 130 | `VERSORGUNGSMAESSIGUNTERSTELLT` | `VERSORGUNGSMAESSIGUNTERSTELLT` |
| E72a | 118 | `WEITERTRANSPORTERFOLGT` | `BEITERTRANSPORTEBISNAQ` |
| D67b | 52 | `GEGENUEBER` | `WEGENUERER` |
| D67a | 17 | `FEINDLIQE` | `IETSKOLMX` |
| D34a | 93 | `MITUEBERSQREITENDER.GRENZE.TAKTISQUND` | `MITUEBERSQREITENDERXGRENZEXTAKTISQXUX` |

Under the width-17 two-line layout, `MS` encrypts plaintext positions (115, 132) and (118, 135) in `D34a`, both suggesting `ER`. The final block of `D34a` has 24 letters (halved to 12), so `OR` links positions 143 and 155, both `E`. The ciphertext pairs `MS` and `OR` occur 15 and 13 times across the corpus, and both translations already ranked first for their pair types before imposing the literal phrases.

In the post-recovery audit ([hints.csv](hints.csv)), the 83 distinct letter suggestions cover 59 ciphertext pair types: **64 agree and 19 disagree** with the recovered decryption. **No proposals came from `D33`, `D34b`, `E72b`, or `C43`.** Those four slices contributed independent statistical signal and deciphered directly into coherent German (including `VOMIXBERLIN`, `KNOBLAUCH`, `ARBEITERTRANSPORTE`, `GEBIETSKOMM`, and `HPTMXMUNDHENKE`).

## Reduction and inference

1. **Three-way matching representation.** Represent both 5×5 squares as a single three-way matching of triples `(i, j, g)`, meaning slot `i` of square `A` and slot `j` of square `B` both hold letter `g`. The relative permutation `K = B⁻¹A` pairs the two slots carrying each letter. Placing the endpoints of a proposed translation fixes two links in `K` without guessing the two intermediate letters.
2. **Exact symmetry quotient.** Number rows in order of first appearance and fix one column origin per square. Applying any common permutation to the rows of both squares and independent cyclic rotations to their columns leaves `DK²` invariant. Up to these exact symmetries, the two digraph constraints `MS → ER` and `OR → EE` admit **464,211** canonical endpoint placements (including all same-row cases).
3. **Exact uniform prior per partial placement.** Closing every implied triple leaves `t` complete triples and `a`, `b`, `k` singleton links of the three kinds, with `h = 25 − t − a − b − k`. The exact number of valid completions is `(h + a)! (h + b)! (h + k)! / h!`. The winning partial placement had `t = 2`, `a = 1`, `b = 2`, `k = 4`, and `h = 16` (roughly `2^117.67` remaining key completions in this coordinate system).
4. **Shared language potential.** A 175-state German language model ran three context updates with pair-error smoothing (`0.052`). Each suggested letter added 4 log-units once per distinct ciphertext pair and side, yielding a fixed `625 × 625` soft-evidence matrix.
5. **Differentiable two-pass relaxation.** Current marginals for `A`, `B`, and `K` enter twice each in the two-pass contraction (with repeated slots reusing their first draw, separating directed and reciprocal assignments, and handling self-pairs explicitly). Backpropagating the balanced plaintext/ciphertext likelihood derivatives into the three marginals and applying iterative `25 × 25 × 25` Sinkhorn tensor normalization enforces the three permutation constraints.
6. **Hard rounding and language scoring.** At every iteration, maximum-weight bipartite assignment extracts concrete squares `(A, B)`, scored by smoothed OrPo unigram likelihood plus `0.35` times adjacent-letter log-ratio across all eight slices (with no phrase bonus).

## Search outcome and diagnostics

- The winning placement sat at **rank 6,202** in the search order (index `387,774` in the canonical enumeration) and converged on iteration 15.
- The recovered key scored **`+320.68`** on the search scorer; the next best rounded candidate in that run scored **`−148.60`**. A separate matched-shuffle control peaked at **`−183.60`**.
- **Post-recovery diagnostics:** With the recovered squares fixed, an independent smoothed 4-gram German scorer peaked at line width **17** on every individual slice among widths 1–40 and 200, scoring **`+614.36`** on the full corpus versus **`−646.67`** for the best of 1,024 matched shuffles (permuting the 399 occurrences of repeated pairs while preserving singletons and erasures) and **`+336.11`** for the best of 6,194 single-change neighboring squares.
- **Independent verification:** [decode.py](decode.py) independently builds all 625 encryptions from [key.json](key.json), inverts the map, and confirms that all **552/552** complete pairs across all eight slices re-encrypt identically, reproducing [raw.txt](raw.txt), [pairs.csv](pairs.csv), [table.csv](table.csv), and [solution.json](solution.json).
