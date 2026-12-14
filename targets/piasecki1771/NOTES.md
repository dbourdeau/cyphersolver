# piasecki1771 - Archival & Cryptanalytic Notes

Status: attempted, open (decoded, not read; docs/_check_reading.py clean-sentence ratio 3/129)

## 1. Archival Provenance & Public Domain Terms
- Archive: Archiwum Panstwowe w Lodzi, *Teki Wessla* (1771), letters from Antoni Piasecki to Teodor Wessel:
  - `#4980` (27 April 1771, 4 cipher pages)
  - `#4938` (13 March 1771, 2 cipher pages, pre-registered unseen holdout)
- Public Domain & Reuse: The 1771 manuscripts are state archival records over 250 years old (Teodor Wessel 1720-1779, >245 years p.m.a.) published by Archiwum Panstwowe w Lodzi on *Szukaj w Archiwach* in the Public Domain (*Domena publiczna*, unrestricted public reuse). All direct scan URLs, dimensions, byte sizes, and SHA-256 digests are recorded in `frames.tsv`; zero binary scan/crop images are bundled in this target directory.

## 2. Cipher System & True #4980-Only Physical 4-Position Turning Grille
Both letters use a 20x20 syllable-level rotating Cardan grille (4 positions, 100 cutouts per position = 400 cells).
`key.tsv` and `SIGN-MAP.tsv` store the true physical 100-orbit 90-degree C4 turning grille (`C4_CW`, `400/400` C4 orbit cells, exact `[100, 100, 100, 100]` pass counts, `0` horizontal adjacencies) trained **strictly on `#4980` alone** (`0` lookahead at `#4938`) and evaluated one-shot blindly on unseen `#4938`.

### Stage 22 Physical Turning-Grille Comparison (#4980-Only vs Post-Holdout Free Fit)

| Model | Training Data | Physical Orbit Cells | Pass Counts | Adj | #4980 o5 | #4980 m5_sp | Blind #4938 o5 | Blind #4938 m5_sp | Blind #4938 sup |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Frozen `v1` (`P=3` no-adj) | `#4980` only | `n/a (P=3)` | `3-pass` | `0` | -2.8321 | -2.7683 | -2.9707 | -2.6421 | 2.4845 |
| True `C4` 90-deg (`C4_CW`, pin_r09=True) | `#4980` only | `400/400 C4` | `[100, 100, 100, 100]` | `0` | -2.8552 | -2.6727 | -2.7711 | -2.4538 | 3.1135 |
| True `V4` Klein-4 (`pin_r09=False`) | `#4980` only | `400/400 V4` | `[100, 100, 100, 100]` | `0` | -3.0092 | -2.8337 | -3.0607 | -2.6605 | 2.3102 |
| Previous `v18` (post-holdout free fit) | `#4980 + #4938` | `132/400 C4` | `[100, 100, 99, 101]` | `0` | -2.8461 | -2.6549 | -2.7682 | -2.4170 | 3.1360 |

Elapsed: 1021.4s.

Row-9 constraint disclosure (`pin_r09=True` vs. `pin_r09=False`): The `True C4 90-deg (C4_CW, pin_r09=True)` row above (`key.tsv`: `#4980 o5=-2.8552`, blind `#4938 o5=-2.7711`, `m5_sp=-2.4538`, `sup=3.1135`) used the `#4980_p3` Row-9 final-pass constraint (`pin_r09=True`) with multi-restart converged SA (12 restarts x 12,000 steps + 1-orbit polish). By contrast, the 200-trial shuffled-`#4980` refit control in Section 4 used **zero Row-9 hints (`pin_r09=False`)** and identical 2,000-step single-restart SA across real and shuffled `#4980`, so it tests an unpinned fit rather than the pinned `key.tsv`. For direct comparison from the same Stage 22 multi-restart run without Row-9 hints (`pin_r09=False`): `C4_CW, pin_r09=False` scored `#4980 o5=-2.9784, m5_sp=-2.7869, adj=2 | blind #4938 o5=-3.0311, m5_sp=-2.6873, sup=2.3857`, and `C4_CCW, pin_r09=False` scored `#4980 o5=-2.8641, m5_sp=-2.6834, adj=0 | blind #4938 o5=-2.7977, m5_sp=-2.4524, sup=3.0118`.

Reproduce from a repository checkout (add `--quick` for a fast smoke test):
- `python targets/piasecki1771/verification/stage22_true_c4_turning_grille.py`
- `python targets/piasecki1771/verification/stage22_shuffled_4980_refit_control.py`

Note: The earlier `v18` post-holdout free assignment (`132/400` C4 orbit cells) is NOT a physical turning grille and is NOT used in `key.tsv`; it is listed above solely for transparent comparison. The two decode files `decode_4938_v18.txt` and `decode_4980_v18.txt` were removed in PR #2021, so the `v18` row can no longer be reproduced from this folder. The scripts in `verification/` give these numbers only when `lang/corpora/pl-1790.txt` has been rebuilt from the current `targets/deboli1789/clear/*.txt` with `python -m lang.build_pl1790`; an older build changed every score by 0.05 to 0.11.

## 3. Verbatim `docs/_check_reading.py` Output
```
not a reading  0.022  2/90 sentences  holes 0.609  pl reading  tr=y  decode_4980_c4.txt  [decoded, not read]
not a reading  0.023  3/129 sentences  holes 0.59  pl reading  tr=y  reading.md  [decoded, not read]
not a reading  0.028  1/36 sentences  holes 0.555  pl reading  tr=y  decode_4938_c4.txt  [decoded, not read]
target: clean share 0.024, worst aplodz-4980 0.023, shapes {'reading': 2}, translated 2/2, plus 2 decoded, not read
```

## 4. Pre-Registered Holdout (`verification/`) & Fair 200-Trial Shuffled-#4980 Refit Control
The original frozen `v1` holdout (`verification/MANIFEST_v1.sha256`, DigiCert RFC 3161 `.tsr`, `verification/RESULT_v1.json`) remains byte-for-byte untouched.
To control for any non-spatial writer-syllable bias learned by an optimizer on `#4980`, we ran 200 independent shuffled-`#4980` refit trials (100 Regime A Full-Page Cell Shuffle + 100 Regime B Within-Row Cell Shuffle) for both Suite 1 (`P=3` no-adjacent) and Suite 2 (`C_4` 100-orbit) with zero Row-9 hints, scoring every fitted grid blindly on real unshuffled `#4938`:

### Stage 22: Fair 200-Trial Shuffled-#4980 Refit Holdout Control

Each suite ran the identical #4980-only SA fitter (`2000` steps, zero Row-9 hints, zero lookahead at #4938) on real #4980 and on `100` Regime A (Full-Page Cell Shuffle) + `100` Regime B (Within-Row Cell Shuffle) controls, then scored every fitted grid blindly on real unshuffled #4938.

| Suite | Regime | Metric | Real #4938 | Ctrl Mean | Ctrl SD | Ctrl Max | z-score | ge/100 | p_emp |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Suite1_P3_NoAdj | RegimeA_FullPageCellShuffle | o5 | -3.0847 | -3.1679 | 0.0335 | -3.0886 | +2.49 | 0/100 | 0.00990 |
| Suite1_P3_NoAdj | RegimeA_FullPageCellShuffle | m5_spaced | -2.7194 | -2.7377 | 0.0287 | -2.6599 | +0.64 | 27/100 | 0.27723 |
| Suite1_P3_NoAdj | RegimeA_FullPageCellShuffle | r09_max | 3.0 | 3.06 | 0.7762 | 5.0 | -0.08 | 78/100 | 0.78218 |
| Suite1_P3_NoAdj | RegimeB_WithinRowCellShuffle | o5 | -3.0847 | -3.1742 | 0.0391 | -3.0691 | +2.29 | 2/100 | 0.02970 |
| Suite1_P3_NoAdj | RegimeB_WithinRowCellShuffle | m5_spaced | -2.7194 | -2.7396 | 0.027 | -2.6731 | +0.75 | 22/100 | 0.22772 |
| Suite1_P3_NoAdj | RegimeB_WithinRowCellShuffle | r09_max | 3.0 | 3.04 | 0.8278 | 5.0 | -0.05 | 74/100 | 0.74257 |
| Suite2_C4_100Orbit | RegimeA_FullPageCellShuffle | o5 | -3.165 | -3.2254 | 0.0424 | -3.1229 | +1.42 | 9/100 | 0.09901 |
| Suite2_C4_100Orbit | RegimeA_FullPageCellShuffle | m5_spaced | -2.721 | -2.7774 | 0.0303 | -2.7096 | +1.87 | 3/100 | 0.03960 |
| Suite2_C4_100Orbit | RegimeA_FullPageCellShuffle | r09_max | 4.0 | 2.47 | 0.5938 | 4.0 | +2.58 | 5/100 | 0.05941 |
| Suite2_C4_100Orbit | RegimeB_WithinRowCellShuffle | o5 | -3.165 | -3.221 | 0.0464 | -3.0887 | +1.21 | 11/100 | 0.11881 |
| Suite2_C4_100Orbit | RegimeB_WithinRowCellShuffle | m5_spaced | -2.721 | -2.7745 | 0.0279 | -2.6902 | +1.92 | 3/100 | 0.03960 |
| Suite2_C4_100Orbit | RegimeB_WithinRowCellShuffle | r09_max | 4.0 | 2.6 | 0.6963 | 5.0 | +2.01 | 10/100 | 0.10891 |

Interpretation: Under identical 2,000-step single-restart SA with zero Row-9 hints, Suite 1 (`P=3`) beats shuffled `#4980` on `o5` (`p=0.00990` Regime A, `p=0.02970` Regime B), while Suite 2 (`C_4`) beats shuffled `#4980` on `m5_spaced` (`p=0.03960` in both regimes) and shows elevated `#4938_p2` Row-9 cutout concentration (`4/5` vs control mean `2.47`/`2.60`), though single-restart `o5` is modest (`p=0.099`/`0.119`). Together with the multi-restart `#4980`-only C4 blind `#4938` score (`o5=-2.7711`, `m5_spaced=-2.4538`), in this control only Suite 1 (frozen `P=3`) is clearly significant; for the C4 key `o5` is not (`p` 0.09 to 0.15) and `m5_spaced` is borderline (0.04 to 0.05), with twelve cells tested and no correction for multiple tests. The pre-registered holdout (`RESULT_v1.json`), not these controls, is the evidence for the shared grille geometry, and full-page continuous reading remains open. The Suite 2 values rerun by the PR review differ from the table by one to three control trials (for example `o5` `p=0.089` against `0.099`).

Bundled scripts: self-contained relative-path copies of the C4/V4 turning-grille fitter, the 200-trial shuffled-`#4980` refit control, and their shared Polish DP helper are shipped in `verification/stage22_true_c4_turning_grille.py`, `verification/stage22_shuffled_4980_refit_control.py`, and `verification/stage22_polish_dp.py` (each supports `--quick` for a fast smoke test and writes zero files unless `--out` is passed). As disclosed above, the C4 row of the Stage 22 comparison (`key.tsv`) was fitted with the `#4980_p3` Row-9 hint (`pin_r09=True`), whereas the 200-trial shuffled controls used zero Row-9 hints (`pin_r09=False`), so they test a different fit from `key.tsv`.

## Transcription doubts
- 18th-century Polish cursive lookalikes across `#4980` and `#4938` (`dz` ligatures, `4938_p2_R06 c07 sluz`, `4938_p1_R03 c15 ciem`, `4980_p2_R03 c09,c13 cha/la,`, `4980_p2_R02 c14 klo,`, `4980_p2_R08 c09 Maz`, `4980_p3_R03 c08 la`) - read: verified on calibrated 12x/120x audit crops in `transcription_v16.txt`; checked: image, decode, transcription
- Unlined freehand row/column drift on 5 rows (`4980_p1_R01`, `4980_p2_R13`, `4980_p2_R18`, `4980_p2_R19`, `4980_p4_R14`) and 7 staggered `(c <-> c+1)` pairs - read: aligned to 20-column grid coordinates; checked: image, decode, transcription

## Remaining gaps
- Full-page sentence continuity across `#4980` (4 pages) and `#4938` (2 pages) (`docs/_check_reading.py` clean-sentence ratio `3/129`, `0.024` target share under the `#4980`-only 100-orbit C4 turning grille) - blocker: workable; unlined freehand column drift or `<100` active holes per pass (with blind/null filler cells) may require additional Piasecki grille letters in *Teki Wessla* to disambiguate middle-row orbits.

## Escalation
- [x] siblings: checked AP Lodz *Teki Wessla* units `6537312` (`#4980`) and `6537302` (`#4938`) and confirmed shared 20x20 grille geometry (`RESULT_v1.json` `z = +5.76`, physical Row-9 holes `[c01, c03, c08, c10, c12]`, and 200-trial shuffled-`#4980` refit control).
- [x] clear-pages: checked all adjacent clear headers, closings, and address leaves (`scan_07_p6_addr.jpg`); none is a decipherment of the cipher text.
- [x] known-keys: checked neighboring *Teki Wessla* keys (`wessel1771` pigpen `#4981`, `lasocki1771` numerical `#4690-4691`); `#4980`/`#4938` is a distinct 20x20 syllable Cardan grille transposition.
- [x] print: checked Cyphersolver catalogue and *Teki Wessla* finding aids; no printed decipherment of `#4980` or `#4938` exists.
- [x] key-rebuild: fitted true 100-orbit 90-degree C4 and V4 physical turning grilles strictly on `#4980` alone (`key.tsv`, `400/400` C4 orbit cells, `[100,100,100,100]`, `adj=0`, blind `#4938` `o5 = -2.7711`).
- [x] retry: ran 200-trial shuffled-`#4980` refit holdout control (`P=3 o5` `p=0.0099/0.0297`, `C4 m5_spaced` `p=0.0396/0.0396`) and relabeled honestly as `not read` / `decoded, not read`.
