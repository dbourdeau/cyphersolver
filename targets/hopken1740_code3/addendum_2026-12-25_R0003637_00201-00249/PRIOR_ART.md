# Prior Art Check — `hopken1742_code3_bundle` (Catalogue #2244)

## Repository and GitHub PR Audit (2026-12-25)
- Checked `origin/main:targets/hopken1740_code3/` (PR #1428, `uppla`): covers the October 1740 Secret Riksdag Relation (`R0003582_00416`–`00447`) plus `R0003637` bare spreads `00198`, `00246`, and `00378`. None of `R0003637_00201`, `00202`, `00248`, or `00249` are present.
- Checked `gh pr list -R dbourdeau/cyphersolver --state all --search "hopken"` and `--search "2244"`:
  - `R0003637_00199` (PR #3802), `R0003637_00200` (PR #3808), `R0003637_00247` (PR #3807), `R0003637_00227`–`00229` (other Code 3 dispatches), `R0003635_00158` (PR #3809), `R0003635_00054` (PR #3812).
  - **Zero overlap** with `R0003637_00201`, `R0003637_00202`, `R0003637_00248`, or `R0003637_00249`.
- All four spreads are completely bare on the manuscript (zero contemporary interlinear decipherment) and represent first-time transcriptions and decipherments of the continuations and signed closings of Edvard Carlson's Constantinople despatches of 8/19 April 1742 (Despatch no. 7) and 10/21 May 1742 (Despatch no. 10).
- Per maintainer consolidation guidance, all four spreads from the same archival volume (`R0003637`) and frozen key (`hopken1740_code3/key.tsv`) are bundled into a single multi-document target folder.
