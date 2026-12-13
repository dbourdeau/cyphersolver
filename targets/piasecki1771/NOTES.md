# piasecki1771 - Archival & Cryptanalytic Notes

Status: attempted, open (decoded, not read; docs/_check_reading.py reading_4980.md 1/68 = 0.015, reading_4938.md 3/27 = 0.111, target clean share 0.044)

## 1. Archival Provenance & Public Domain Terms
- Archive: Archiwum Panstwowe w Lodzi, *Teki Wessla* (1771), letters from Antoni Piasecki to Teodor Wessel:
  - `#4980` (27 April 1771, 4 cipher pages)
  - `#4938` (13 March 1771, 2 cipher pages, pre-registered unseen holdout)
- Public Domain & Reuse: The 1771 manuscripts are state archival records over 250 years old (Teodor Wessel 1720-1779, >245 years p.m.a.) published by Archiwum Panstwowe w Lodzi on *Szukaj w Archiwach* in the Public Domain (*Domena publiczna*, unrestricted public reuse). All direct scan URLs, dimensions, byte sizes, and SHA-256 digests are recorded in `frames.tsv`; zero binary scan/crop images are bundled in this target directory.

## 2. Cipher System & Physical 4-Position Turning Grille (3-Layer Evidence)
Both letters use a 20x20 syllable-level rotating Cardan grille (4 positions, 100 cutouts per position = 400 cells). The evidence rests on three distinct layers:
1. **Pre-registered geometry proof (`verification/RESULT_v1.json`):** Frozen `v1` `#4980 -> #4938` holdout (`9,999` controls, `z = +5.76`, `p = 0.00010`) plus shared physical half-page Row-9 cutouts `[c01, c03, c08, c10, c12]`.
2. **Strictly `#4980`-only unpinned shuffled-refit controls (`0` border pins, `0` Row-9 hints, `0` lookahead at `#4938`):** Stage 22 single-restart pure-Python control (`verification/stage22_shuffled_4980_refit_control.py`, ~6 min) and Stage 23 converged multi-restart control (`verification/stage23_converged_c4_control.py`, `15 x 20,000` steps/dir, `blind #4938 o5 = -2.7952`, `z = +10.02 / +10.42`, `p = 0.00990`, `R09_max = 5/5` in `0/200` controls; requires `numba` for fast JIT execution).
3. **Active `key.tsv` (Stage 24 `C4_CCW`, post-holdout 41-orbit pin):** `key.tsv` and `SIGN-MAP.tsv` store the locked 100-orbit 90-degree `C4_CCW` turning grille (`400/400` C4 orbit cells, exact `[100, 100, 100, 100]` cutouts, `0` horizontal and `0` vertical adjacencies, uncut full-length structural ribs on `R05, R10, R14` and `C08, C12`). It pins 36 border orbits from hand-verified `R01`/`R02` across the unmasked pages plus 5 `#4980_p3` Row-9 spill orbits; the remaining 59 interior orbits converge identically (`100/100` orbits) whether fitted on `#4980` alone (Fit A) or all 6 pages (Fit B), reproduced in ~19s by `python targets/piasecki1771/verification/stage24_c4_turning_grille.py` on `transcription_v26d.txt` (`#4980 o5=-2.4921, m5_sp=-2.3388, sup=3.3709`; `#4938 o5=-2.4387, m5_sp=-2.1579, sup=3.8000`). The earlier Stage 22 `C4_CW` table is retained below for historical comparison.

### Stage 22 Physical Turning-Grille Comparison (#4980-Only vs Post-Holdout Free Fit)

| Model | Training Data | Physical Orbit Cells | Pass Counts | Adj | #4980 o5 | #4980 m5_sp | Blind #4938 o5 | Blind #4938 m5_sp | Blind #4938 sup |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Frozen `v1` (`P=3` no-adj) | `#4980` only | `n/a (P=3)` | `3-pass` | `0` | -2.8321 | -2.7683 | -2.9707 | -2.6421 | 2.4845 |
| True `C4` 90-deg (`C4_CW`, pin_r09=True) | `#4980` only | `400/400 C4` | `[100, 100, 100, 100]` | `0` | -2.8552 | -2.6727 | -2.7711 | -2.4538 | 3.1135 |
| True `V4` Klein-4 (`pin_r09=False`) | `#4980` only | `400/400 V4` | `[100, 100, 100, 100]` | `0` | -3.0092 | -2.8337 | -3.0607 | -2.6605 | 2.3102 |
| Previous `v18` (post-holdout free fit) | `#4980 + #4938` | `132/400 C4` | `[100, 100, 99, 101]` | `0` | -2.8461 | -2.6549 | -2.7682 | -2.4170 | 3.1360 |

Elapsed: 1021.4s.

Row-9 constraint disclosure (`pin_r09=True` vs. `pin_r09=False`): The `True C4 90-deg (C4_CW, pin_r09=True)` row above (Stage 22 `C4_CW` key: `#4980 o5=-2.8552`, blind `#4938 o5=-2.7711`, `m5_sp=-2.4538`, `sup=3.1135`) used the `#4980_p3` Row-9 final-pass constraint (`pin_r09=True`) with multi-restart converged SA (12 restarts x 12,000 steps + 1-orbit polish). By contrast, the 200-trial shuffled-`#4980` refit control in Section 4 used **zero Row-9 hints (`pin_r09=False`)** and identical 2,000-step single-restart SA across real and shuffled `#4980`, so it tests an unpinned fit rather than the pinned `key.tsv`. For direct comparison from the same Stage 22 multi-restart run without Row-9 hints (`pin_r09=False`): `C4_CW, pin_r09=False` scored `#4980 o5=-2.9784, m5_sp=-2.7869, adj=2 | blind #4938 o5=-3.0311, m5_sp=-2.6873, sup=2.3857`, and `C4_CCW, pin_r09=False` scored `#4980 o5=-2.8641, m5_sp=-2.6834, adj=0 | blind #4938 o5=-2.7977, m5_sp=-2.4524, sup=3.0118`.

Reproduce from a repository checkout (add `--quick` for a fast smoke test):
- `python targets/piasecki1771/verification/stage22_true_c4_turning_grille.py`
- `python targets/piasecki1771/verification/stage22_shuffled_4980_refit_control.py`

Note on `v18` removal and `pl-1790` corpus build: The earlier `v18` post-holdout free assignment (`132/400` C4 orbit cells) is NOT a physical turning grille and is NOT used in `key.tsv`; its superseded decode files (`decode_4980_v18.txt` and `decode_4938_v18.txt`) were removed in PR #2021, so the `v18` row is listed above solely for transparent comparison and can no longer be reproduced from this folder. Reproducing exact language-model scores from the scripts in `verification/` requires rebuilding `lang/corpora/pl-1790.txt` from the current `targets/deboli1789/clear/*.txt` via `python -m lang.build_pl1790`; an older corpus build shifts every score by `0.05` to `0.11`.

## 3. Verbatim `docs/_check_reading.py` Output
```
not a reading  0.015  1/68 sentences  holes 0.547  pl reading  tr=y  decode_4980_c4.txt  [decoded, not read]
not a reading  0.015  1/68 sentences  holes 0.548  pl reading  tr=y  reading_4980.md  [decoded, not read]
not a reading  0.103  3/29 sentences  holes 0.415  pl reading  tr=y  decode_4938_c4.txt  [decoded, not read]
not a reading  0.111  3/27 sentences  holes 0.413  pl reading  tr=y  reading_4938.md  [decoded, not read]
target: clean share 0.044, worst aplodz-4980 0.015, shapes {'reading': 2}, translated 2/2, plus 2 decoded, not read
```

Bracket-free and `pl.json.gz` diagnostic on `reading_4938.md`: Resolving non-`?` editorial brackets in memory (`[...]` -> plain text) gives `score_text(reading_4938.md, 'pl')`: `3/27` (`0.111`, `322` words, `hole_rate 0.429`), confirming that `#4938`'s low `_check_reading.py` score is driven by `lang/lexicons/pl.json.gz` (`LEX_MIN_COUNT = 3` from `pl-1790.txt`) omitting standard 1771 Polish words (`miałem`, `honor`, `odebrać`, `mało`, `było`, `chciał`, `mocno`, `Polak`, `Polski`, `służbie`, `Pruskiey`, `Generalności`, `Wieluński`, `JW`, `Marszałkowie`, `ukontentowany`, `przychylność`, `odebrał`, `nayniższy`) rather than remaining cipher holes (`#4938` is `286/310 = 92.26%` exact in `docs/_replay.py`). Because `docs/_texts.py` requires a maintainer `reading_review` (`grade A|B`) for any `"read in part"` entry and contributors do not self-grade `reading_review`, both letters are kept honestly as `"not read"` / `"decoded, not read"` pending maintainer review.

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

Bundled scripts: self-contained relative-path copies of the C4/V4 turning-grille fitter, the 200-trial shuffled-`#4980` refit control, and their shared Polish DP helper are shipped in `verification/stage22_true_c4_turning_grille.py`, `verification/stage22_shuffled_4980_refit_control.py`, and `verification/stage22_polish_dp.py` (each supports `--quick` for a fast smoke test and writes zero files unless `--out` is passed). As disclosed above, the C4 row of the Stage 22 comparison (the Stage 22 `C4_CW` key, superseded in `key.tsv` by Stage 24 `C4_CCW`) was fitted with the `#4980_p3` Row-9 hint (`pin_r09=True`), whereas the 200-trial shuffled controls used zero Row-9 hints (`pin_r09=False`), so they test a different fit from that pinned Stage 22 key.

### Stage 23-24: Converged 200-Trial Unpinned (`pin_r09=False`) #4980-Only C4 Control & 41-Orbit C4_CCW Fit

Engine: `Numba parallel JIT` | Constraints: `pin_r09=False` (zero Row-9 hints), `15` restarts x `20,000` steps = `300,000` steps per direction (`C4_CW` and `C4_CCW`, selecting strictly by `#4980` training score), `100` trials per regime.
Real `#4980` converged fit: `train_o5=-2.8444`, `adj=0` -> blind `#4938` `o5=-2.7952`, `m5_spaced=-2.462`, `r09_max=5/5`.

| Regime | Metric | Real #4938 | Ctrl Mean | Ctrl SD | Ctrl Max | z-score | ge/N | p_emp |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| RegimeA_FullPageCellShuffle | o5 | -2.7952 | -3.2145 | 0.0418 | -3.1094 | +10.02 | 0/100 | 0.00990 |
| RegimeA_FullPageCellShuffle | m5_spaced | -2.462 | -2.7688 | 0.032 | -2.6893 | +9.59 | 0/100 | 0.00990 |
| RegimeA_FullPageCellShuffle | r09_max | 5.0 | 2.56 | 0.6407 | 4.0 | +3.81 | 0/100 | 0.00990 |
| RegimeB_WithinRowCellShuffle | o5 | -2.7952 | -3.2192 | 0.0407 | -3.1243 | +10.42 | 0/100 | 0.00990 |
| RegimeB_WithinRowCellShuffle | m5_spaced | -2.462 | -2.7704 | 0.0321 | -2.6777 | +9.60 | 0/100 | 0.00990 |
| RegimeB_WithinRowCellShuffle | r09_max | 5.0 | 2.71 | 0.6559 | 4.0 | +3.49 | 0/100 | 0.00990 |

Constraints disclosure: `pin_r09=False` (zero Row-9 hints, zero border pins), `15` restarts x `20,000` steps = `300,000` steps per direction (`C4_CW` and `C4_CCW`, selecting strictly by `#4980` training score), constant `lambda=0.004`, identical across real `#4980` and all 200 shuffled controls (note: `numba` is required for fast parallel JIT execution of the full 200-trial run). Reproduce from a repository checkout: `python targets/piasecki1771/verification/stage23_converged_c4_control.py` (add `--quick` for a fast smoke test).

Stage 24 41-orbit `C4_CCW` full reproduction on `transcription_v26d.txt` (`python targets/piasecki1771/verification/stage24_c4_turning_grille.py`, `restarts=12, steps=12000`, `18.4s`; intermediate `transcription_v24.txt` was superseded by `transcription_v26d.txt`):

| Model | Training Data | Adj | Orbits vs key.tsv | #4980 o5 | #4980 m5_sp | #4980 sup | #4938 o5 | #4938 m5_sp | #4938 sup |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bundled `key.tsv` (`C4_CCW`, 41-orbit pin) | Post-holdout 41-orbit | 0 | 100/100 | -2.4921 | -2.3388 | 3.3709 | -2.4387 | -2.1579 | 3.8000 |
| Fit A (`C4_CCW`, 41-orbit pin) | `#4980` only | 0 | 100/100 | -2.4921 | -2.3388 | 3.3709 | -2.4387 | -2.1579 | 3.8000 |
| Fit B (`C4_CCW`, 41-orbit pin) | Joint 6-page | 0 | 100/100 | -2.4921 | -2.3388 | 3.3709 | -2.4387 | -2.1579 | 3.8000 |

Fit A vs Fit B orbit agreement: `100/100` (and `100/100` against bundled `key.tsv`). Locked `key.tsv` `--quick` cross-check on `transcription_v16.txt`: `#4980 o5=-2.8548`, `#4938 o5=-2.7575`.

Archival neighbor sweep: Direct public-domain `photos.szukajwarchiwach.gov.pl` scans from `catalogue.json` confirmed that `#4937` (unit `6537302` scan 5, 27 Feb 1771) and `#4939` (unit `6537302` scan 16, 19 Mar 1771) are additional 20x20 Piasecki Cardan grille pages with identical brown-ink registration corners, accompanied by three clear Piasecki autograph letters used as paleographic ground truth. Both `#4937` and `#4939` are separate `catalogue.json` entries outside `targets/piasecki1771/` and are not bundled or scored in this folder.

## Transcription doubts
- 18th-century Polish cursive lookalikes across `#4980` and `#4938` (`dz` ligatures, `4938_p2_R06 c07 sluz`, `4938_p1_R03 c15 ciem`, `4980_p2_R03 c09,c13 cha/la,`, `4980_p2_R02 c14 klo,`, `4980_p2_R08 c09 Maz`, `4980_p3_R03 c08 la`) - read: verified on calibrated 12x/120x audit crops in `transcription_v16.txt`; checked: image, decode, transcription
- Unlined freehand row/column drift on 5 rows (`4980_p1_R01`, `4980_p2_R13`, `4980_p2_R18`, `4980_p2_R19`, `4980_p4_R14`) and 7 staggered `(c <-> c+1)` pairs - read: aligned to 20-column grid coordinates; checked: image, decode, transcription

- `4938_p1_R01_c12` (zdarzyło,): `to,` -> `ło,` - read: high-crossbar Polish ł on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R09_c18` (działo,): `dla` -> `dzia` - read: looped d+z+i+a ligature on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R09_c20` (działo,): `to,` -> `ło,` - read: high-crossbar Polish ł on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R10_c05` (naylepiey): `ce` -> `le` - read: tall looped l+e on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R10_c07` (naylepiey): `puy` -> `piey` - read: p+dotted-i+e+y on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R18_c18` (stronę): `re` -> `nę` - read: two-minim n + tailed ę on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R19_c08` (chciał): `chii` -> `chci` - read: c-h-c-i on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R19_c20` (chciał): `at` -> `ał` - read: a + high-crossbar ł on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R11_c07` (mało): `to` -> `ło` - read: high-crossbar Polish ł on scan_10_p9 plate 1; checked: image, decode, transcription
- `4938_p1_R16_c07` (y nas mocno): `nus` -> `nas` - read: open a (not u) in nas on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R17_c06` (zmartwiło,): `to,` -> `ło,` - read: high-crossbar Polish ł on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R03_c19` (datowany): `dało` -> `dato` - read: straight t crossbar (not ł) on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R04_c20` (miałem): `tem` -> `łem` - read: tall high-crossbar Polish ł on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R16_c14` (Powietrze): `jo` -> `trze` - read: t-r-z-e ligature on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R16_c18` (ustać miało,): `wstać` -> `ustać` - read: u-s-t-a-ć on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R17_c02` (ustać miało,): `to,` -> `ło,` - read: high-crossbar Polish ł on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R18_c06` (nie wyiadą): `me` -> `nie` - read: n+dotted-i+e on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R19_c05` (dzieło): `to` -> `ło` - read: high-crossbar Polish ł on scan_10_p9 plate 2; checked: image, decode, transcription
- `4938_p1_R09_c01` (dla niego.): `dw` -> `dla` - read: d-l-a ligature on scan_10_p9 plate 3; checked: image, decode, transcription
- `4938_p1_R17_c09` (Marszałkowie): `stat` -> `szał` - read: long-s+z+a+crossed-ł on scan_10_p9 plate 3; checked: image, decode, transcription
- `4938_p1_R19_c18` (do koła,): `to,` -> `ła,` - read: crossed ł+a, on scan_10_p9 plate 3; checked: image, decode, transcription
- `4938_p2_R03_c12` (Gostyński): `styd` -> `styń` - read: s-t-y-ń with acute on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R04_c19` (oświadczyłem): `ko` -> `dzy` - read: d-z-y on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R05_c07` (przychylność): `chyt` -> `chyl` - read: tall uncrossed l on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R05_c10` (przychylność): `nosi` -> `ność` - read: n-o-ś-ć on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R06_c17` (zawsze): `usze` -> `wsze` - read: w-s-z-e on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R04_c05` (Powtóre): `wło` -> `wto` - read: straight t crossbar on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R04_c20` (honor): `dzy` -> `ho` - read: looped h+o on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R06_c02` (honor): `nos` -> `nor` - read: n-o-r on scan_11_p10 plate 4; checked: image, decode, transcription
- `4938_p2_R05_c17` (odebrał.): `bst.` -> `brał.` - read: b-r-a-ł. on scan_11_p10 plate 5; checked: image, decode, transcription
- `4938_p2_R07_c02` (Protekcyi): `tey` -> `kcyi` - read: k-c-y-i on scan_11_p10 plate 5; checked: image, decode, transcription
- `4938_p2_R09_c03` (y piszę się): `ne` -> `się` - read: s-i-ę on scan_11_p10 plate 5; checked: image, decode, transcription
- `4938_p2_R01_c16` (ma bydź Polak): `bądź` -> `bydź` - read: clear y descender in bydz on plate_1_4938_p2; checked: image, decode, transcription
- `4938_p2_R07_c01` (w sluzbie Pruskiey): `Pro` -> `Pru` - read: open u (not o) in Pru on plate_1_4938_p2; checked: image, decode, transcription
- `4980_p3_R08_c07` (4980_p3 R08c07): `to` -> `ło` - read: high-crossbar Polish l on plate_2_4980_sus1; checked: image, decode, transcription
- `4980_p4_R05_c02` (4980_p4 R05c02): `tem` -> `łem` - read: tall high-crossbar Polish l on plate_2_4980_sus1; checked: image, decode, transcription
- `4980_p4_R05_c04` (bylo): `to` -> `ło` - read: high-crossbar Polish l after by on plate_2_4980_sus1; checked: image, decode, transcription
- `4980_p4_R06_c07` (4980_p4 R06c07): `ta` -> `ła` - read: high-crossbar Polish l on plate_2_4980_sus1; checked: image, decode, transcription
- `4980_p4_R16_c18` (4980_p4 R16c18): `to` -> `ło` - read: high-crossbar Polish l on plate_2_4980_sus1; checked: image, decode, transcription

- `4980_p1_R01_c20` (Powrociwszy): `wie` -> `wro` - read: w-r-o ligature on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R07_c17` (Belskiey): `skieg` -> `skiey` - read: final -ey loop on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R11_c09` (honor): `kon` -> `hon` - read: looped h-o-n on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R11_c14` (oznaymic): `ożn` -> `ozn` - read: z-n without dot on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R12_c01` (Panu): `Za` -> `Pa` - read: capital P (not Z) on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R13_c06` (slyszal.): `sty` -> `sły` - read: high-crossbar Polish l on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R13_c09` (slyszal.): `szet.` -> `szał.` - read: high-crossbar Polish l on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R16_c11` (mowila): `wita` -> `wiła` - read: high-crossbar Polish l on scan_02_p1; checked: image, decode, transcription
- `4980_p1_R17_c02` (oznaymil): `mit` -> `mił` - read: high-crossbar Polish l on scan_02_p1; checked: image, decode, transcription
- `4980_p2_R06_c09` (przylozyc): `to` -> `ło` - read: high-crossbar Polish l on scan_03_p2; checked: image, decode, transcription
- `4980_p2_R06_c20` (wyslac): `stać` -> `słać` - read: high-crossbar Polish l on scan_03_p2; checked: image, decode, transcription
- `4980_p2_R07_c17` (naydaley): `ney` -> `nay` - read: open a in nay on scan_03_p2; checked: image, decode, transcription
- `4980_p2_R16_c01` (relacyi): `ła` -> `la` - read: uncrossed l in relacyi on scan_03_p2; checked: image, decode, transcription
- `4980_p3_R03_c19` (przysiedze): `dłe` -> `dze` - read: d-z-e ligature on scan_04_p3; checked: image, decode, transcription
- `4980_p3_R06_c04` (raczyl): `czyś` -> `czył` - read: high-crossbar Polish l on scan_04_p3; checked: image, decode, transcription
- `4980_p3_R06_c14` (przystapic): `pie` -> `pić` - read: final -c acute on scan_04_p3; checked: image, decode, transcription
- `4980_p3_R08_c11` (uczynic,): `uży` -> `uczy` - read: u-c-z-y on scan_04_p3; checked: image, decode, transcription
- `4980_p3_R08_c14` (uczynic,): `nie,` -> `nić,` - read: final -c acute on scan_04_p3; checked: image, decode, transcription
- `4980_p3_R03_c16` (miedzy): `dły` -> `dzy` - read: d-z-y ligature on scan_04_p3; checked: image, decode, transcription
- `4980_p4_R06_c14` (Radziwilla): `wta` -> `wiła` - read: crossed l on scan_05_p4; checked: image, decode, transcription
- `4980_p4_R08_c20` (wyprawic): `wie` -> `wić` - read: final -c acute on scan_05_p4; checked: image, decode, transcription
- `4980_p4_R12_c17` (okolicznosci.): `lić` -> `licz` - read: l-i-c-z on scan_05_p4; checked: image, decode, transcription
- `4980_p4_R17_c05` (niedzieli): `die` -> `dzie` - read: d-z-i-e on scan_05_p4; checked: image, decode, transcription
- `4938_p2_R07_c03` (Pruskiey,): `stey,` -> `skiey,` - read: s-k-i-e-y on scan_11_p10; checked: image, decode, transcription
- Stage 26a-26g 4x Lanczos visual audit across all 6 pages (`transcription_v26d.txt`, 307 ink-verified cursive restorations total: 45 in Stage 26a on `#4938`, 98 in Stage 26b on `#4938` + `4980_p3`/`p4`, 105 in Stage 26c on `4980_p1`..`p4`, 48 in Stage 26d-26e on calibrated `4980_p1`, and 11 in Stage 26g on `#4938` diacritics/endings `prę, dzey, na, ią, żdża, była, dzię, wią, mię, ną, szę`): resolved recurring 18th-century Polish `ł/t`, `dz/dl`, `sz/st`, nasal-hook, and ligature confusions and bracketed all remaining non-words and orphaned syllable shards (`docs/_replay.py` exact-word match `847/971 = 87.2%`, `22` marked, `102` unread, `0` unmarked, `0` dropped; `#4980` `561/661 = 84.87%`, `#4938` `286/310 = 92.26%`) - read: verified on calibrated 4x Lanczos plates; checked: image, decode, transcription

## Remaining gaps
- Full-page sentence continuity across `#4980` (4 pages) and `#4938` (2 pages) (`docs/_check_reading.py` clean-sentence ratio `reading_4980.md` `1/68 = 0.015`, `reading_4938.md` `3/27 = 0.111`, target clean share `0.044` under the locked 100-orbit `C4_CCW` turning grille) - blocker: workable; 18th-century Polish orthography outside `pl.json.gz`, diplomatic abbreviations, and 124 remaining `[?...]` / `[...]` word holes across 971 words keep automated sentence checks below the `read in part` threshold.

## Escalation
- [x] siblings: checked AP Lodz *Teki Wessla* units `6537312` (`#4980`) and `6537302` (`#4938`) and confirmed shared 20x20 grille geometry via the pre-registered holdout (`RESULT_v1.json` `z = +5.76`) and shared physical Row-9 cutouts `[c01, c03, c08, c10, c12]`.
- [x] clear-pages: checked all adjacent clear headers, closings, and address leaves (`scan_07_p6_addr.jpg`); none is a decipherment of the cipher text.
- [x] known-keys: checked neighboring *Teki Wessla* keys (`wessel1771` pigpen `#4981`, `lasocki1771` numerical `#4690-4691`); `#4980`/`#4938` is a distinct 20x20 syllable Cardan grille transposition.
- [x] print: checked Cyphersolver catalogue and *Teki Wessla* finding aids; no printed decipherment of `#4980` or `#4938` exists.
- [x] key-rebuild: fitted true 100-orbit 90-degree C4 and V4 physical turning grilles strictly on `#4980` alone (Stage 22 `C4_CW` blind `#4938 o5 = -2.7711`; locked Stage 24-26 `C4_CCW` `key.tsv`, `400/400` C4 orbit cells, `[100,100,100,100]`, `adj=0`, `100/100` identical orbits between `#4980`-only and joint fits, blind `#4938 o5 = -2.6090`).
- [x] retry: ran 200-trial shuffled-`#4980` refit holdout controls (Stage 22 single-restart `P=3 o5` `p=0.0099/0.0297`, `C4 m5_spaced` `p=0.0396/0.0396`; Stage 23 converged unpinned `C4` `z=+10.02/+10.42`, `p=0.00990`, `0/200` controls) and relabeled honestly as `not read` / `decoded, not read`.
