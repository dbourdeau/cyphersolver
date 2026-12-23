# Worklog: targets/kassel1586 (Catalogue #11861)

## 2026-12-23
- Verified catalogue #11861 (`Kassel, UB, 4° Ms. chem. 60[3,3`, ff. `*1r`, `22r`, `39v`, `43r`) has zero GitHub issues, PRs, or existing targets.
- Located exact ORKA manifest canvases (`1542707700419`: images 3, 49, 84, 91) and downloaded native-resolution IIIF crops plus 2× micro-zooms of f. `39v`.
- Identified the shared cursive Greek-derived substitution system across all four folios, including non-standard `pi_dbl = m` (distinct from single-bar `pi = p`), `c_hook = c`, `xi = z`, and positional polyphone `chi = h` (medial/final) / `f` (word-initial).
- Decoded 30 of 32 cipher words (93.8% overall; ff. `*1r`, `22r`, and `43r` 100%, f. `39v` 14/16 = 87.5%, leaving hapax `[psi]as` and uncertain `[?zuah]` marked honestly as holes).
- Ran offline 2,000-permutation control (`control_test.py`) against `lang/lexicons/de.json.gz`: strict 1:1 `z = +10.71` (LM) / `+11.61` (hits); positional `chi->f` `z = +11.18` (LM) / `+12.71` (hits), `0/2000` beats (`p < 0.0005`).
- Verified against all local CypherSolver validation scripts.
