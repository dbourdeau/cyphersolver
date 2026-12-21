# Worklog — badalocchio1593 (catalogue 3995)

- **2026-12-21** (`KubaFracek`, with `Gemini Helium High` orchestrated by `Gemini Neon`):
  - Retrieved high-resolution Gallica exposures of BnF MS Français 4687, f. 89r (`btv1b90075058` `f97` and crisper `f98`) and covering note f. 88v (`f96`).
  - Transcribed all 11 cipher lines/passages (`453` active visual sign tokens + 1 `[DEL]`), correcting the earlier `0–7` catalogue description to full `0–9` (`w` = `oo` = `8`, `g`-shaped `9`, tall `S` distinct from `5`).
  - Proved statistically that caret `^c` occurs 32/32 times on even digits ($p = 2.3 \times 10^{-10}$) and 31/32 times at even digit-run positions ($p = 7.7 \times 10^{-9}$), establishing `^c` as a null mark separating two-digit pairs (`12..55`, `MI = 0.4578 bits`).
  - Inspected digitized Nevers key book BnF MS Français 3995 (`btv1b525085665`): located Badalocchio's January 1592 key (`no. 56`, ff. 100v–101r), which shares the exact null-diacritic + capital-prefix nomenclator family, and ruled out `nos. 56, 57, 62–64, 73, 74, 76`.
  - Ran equal-budget matched shuffled controls (standalone reproducible `analyze_and_control.py`, plus multi-language Italian/Latin/French/Spanish homophonic/bigram/transposition sweeps): ciphertext-only solvers do not separate the real ciphertext from matched shuffled controls.
  - Packaged full transcription, reproducible script, notes, and profile as a `not solved` submission.
