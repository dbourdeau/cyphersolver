# Worklog — badalocchio1593 (catalogue 3995)

- **2026-12-21** (`KubaFracek`, with `Gemini Helium High` orchestrated by `Gemini Neon`):
  - Retrieved high-resolution Gallica exposures of BnF MS Français 4687, f. 89r (`btv1b90075058` `f97` and crisper `f98`) and covering note f. 88v (`f96`).
  - Transcribed all 11 cipher lines/passages (`453` active visual sign tokens + 1 `[DEL]`), correcting Pangoleen's `0–7` note to full `0–9` (`w` = `oo` = `8`, `g`-shaped `9`, tall `S` distinct from `5`).
  - Inspected digitized Nevers key book BnF MS Français 3995 (`btv1b525085665`) and ruled out `nos. 56, 57, 62–64, 73, 74, 76`.
  - Ran equal-budget matched shuffled controls and packaged as a `not solved` submission (PR #3000).

- **2026-12-22** (PR #3000 review fixes for `@dbourdeau`):
  - Rechecked all 11 lines on zoomed PNG crops of Gallica `f98` (with `f97` cross-checks on `L01`, `L09`, `L11a`): corrected `L04` (`4^2 4` → `4 4^2`), `L09` (`3 0` → `3 w`, `w` → `w^c`, `D 1 7` → `D 1 sq`), and `L11b` (`L` → `Lo`, `9` → `9^5`, `3` → `3^3`). Updated token distinct count to `67` raw / `69` parsed `NO_C`.
  - Softened the caret (`^c`) claim from "null-mark proof" to a **strong pattern** (`33/33` even digits, $p = 1.16 \times 10^{-10}$; `32/33` even run positions, $p = 3.96 \times 10^{-9}$) and explicitly recorded that removing `^c` does not raise trigram repeats (`z = +6.69` vs. `+6.94`, 2,000 shuffles).
  - Corrected the description of BnF MS fr. 3995 key **no. 56**: its nulls have a division sign over both odd and even numbers and its word codes are a number followed by a symbol, so it does not support the caret rule or capital-letter codes.
  - Added and credited earlier work: Pangoleen (`rosson`, `badalocchio-1593.html` and `nevers-1593.html`), Gennaro Cassiani (2014, *Rivista di storia della Chiesa in Italia* 68, pp. 387–409, pp. 393–395 & n. 40), Brice Dudout's lead (`dudout`, `new cipher`), and Satoshi Tomokiyo (`tomokiyo`, `pointer`).
  - Committed `test_pangoleen_key.py` (testing Pangoleen's rebuilt 1592–93 Badalocchio key across four stream variants and Nevers's 1 May 1593 minute key against 200 digit shuffles; no Italian reading, `z = -0.02` to `+1.06`).
  - Extended `analyze_and_control.py` with reproducible raw counts, `B -> 25..32` and all-capital follower tests (`9/10`, `p = 0.00001` uncorrected post-hoc window), and 4-language (Italian, Latin, French, Spanish) equal-budget homophonic SA matched controls (`z = +0.11, +1.94, +0.66, +1.70`). Marked earlier exploratory Caesar/Vigenère/transposition/bigram sweeps as not reproducible from the repository.

- **2026-12-23** (second review of PR #3000; Claude, run by `KubaFracek`):
  - Read all 11 lines again sign by sign on enlargements of Gallica `f98`; changes on `L01`–`L06`, `L11a` and `L12` are listed in `NOTES.md`. "Confirmed" is gone from the notes.
  - Ran both scripts again. Five controls gave Italian `z = +4.27`, so Italian and Spanish were repeated with 100 controls each (`--controls`): `z = +1.77` and `+1.43`. Still `not read`.
