# piasecki1771 - Archival & Cryptanalytic Notes

Status: read in part, open avenues

Six documents to Teodor Wessel in one turning grille; catalogue 4980 holds two letters, so there are seven texts. 1762 of 2134 words are exact (82.6%); no text is under 73%. 4937 and 4938 are read. See "Continuous texts, 29 December 2026" next. The sections after it are the notes of the earlier work, when all six documents were decoded, not read.

## Continuous texts, 29 December 2026 (issue #5127)

Krzysztof Atlasiewicz, with an AI model, made continuous Polish texts and translations of all six documents. The grille is impossiblebearclaw's, unchanged, and the work started from our collated grids. The contributor's text departs from them in 593 groups (`proposed_cells_5127.tsv`). **A changed group that nobody has seen on the scan stays a correction, and its word counts as a hole.**

| Text | Writer | Date | Exact on the grids | Share |
|---|---|---|---|---|
| 4679 | Józef Chomentowski | 5 February 1771 | 180 of 244 | 73.8% |
| 4937 | Antoni Piasecki | 27 February 1771 | 201 of 207 | 97.1% |
| 4938 | Antoni Piasecki | 13 March 1771 | 323 of 334 | 96.7% |
| 4939 | probably Morzkowski, marshal of Wieluń | 19 March 1771 | 160 of 202 | 79.2% |
| 4681 | probably Morzkowski, marshal of Wieluń | 27 March 1771 | 327 of 434 | 75.3% |
| 4980 pp. 1-3 | Antoni Piasecki | 27 April 1771 | 414 of 504 | 82.1% |
| 4980 p. 4 | Morzkowski, marshal of Wieluń | 27 April 1771 | 157 of 209 | 75.1% |
| all | | | 1762 of 2134 | 82.6% |

The first count, on 29 December, was 1713 of 2135 (80.2%); with all the contributor's groups it would have been 2104 (98.5%). That number holds only for groups confirmed on the scans.

**New grids of 4937 and 4938 (30 December 2026).** The contributor sent whole grids of the three pages, read cell by cell from the scans with an AI model (`transcription_5127_grids.txt`). They differ in letters from ours in 95 of 980 cells. An AI agent of the review looked at the changed groups on the same scans (SHA-256 of 4937 as in `frames.tsv`). Nearly all hold. Eleven can be read two ways, and there `replay.py` keeps the earlier reading (`cells_open_2026-12-30.tsv`), so the words that need the other form stay holes. The other holes are slips of the writer. In 4938 the words *Xże Radziwił ieszcze w Dreznie* replace "Xże JW Wda": it is Prince Radziwiłł who is still in Dresden. The reader knew the text; this is not a blind reading. The other catalogue items (4679, 4681, 4939, 4980) are still counted on our older grids.

- **4980 is two letters.** Pages 1 to 3 are Piasecki's and close with his name in clear. Page 4 (scan 5) is another letter of the same day. Its last groups are `Wier`, `nysłu`, `ga`: *Wierny sługa*, not "Pierzchała". An AI agent of the review saw them on the scan. The contributor names Morzkowski, marshal of Wieluń: K. Pułaski, *Szkice i poszukiwania historyczne* (1909), pp. 302-303, prints a part of it under that name. The book was not opened in the review; `PRIOR_ART.md` already cites p. 302 for the same journey.
- **4939 is probably Morzkowski's too.** The hand and the closing words are like those of 4980 p. 4, by the contributor; the pencil note in the archive says Piasecki. The hands look alike to the AI agent of the review as well. That is not proof.
- **# means ducats** (4937, 4938, 4980).
- **Seen on the scans in the review:** twelve groups in `cells_seen_2026-12-29.tsv` (4937 rows 13 and 20, 4939 rows 1 and 20, 4980 p. 4 row 20). `replay.py` applies them. All other changed groups are open.
- **Not blind.** The contributor started from our transcription and knew the context. No person has checked the texts.

Files: `reading_full_*.md`, `translation_full_*.md`, `decode_full_*.txt`. The earlier readings and their check (`replay_first_readings.py`, `check_wessel.py`) are kept.

## Notes of the earlier work

Original pair, #4980 and #4938, attempted, open (decoded, not read; v26d: docs/_check_reading.py reading_4980.md 1/68 = 0.015, reading_4938.md 3/27 = 0.111, target clean share 0.044; v27 2026-12-21 audit: reading_4980.md 1/69 = 0.014, reading_4938.md 3/28 = 0.107, pair clean share 0.042, replay #4980 572/662 = 0.8640, #4938 298/315 = 0.9460)

## 1. Archival Provenance & Public Domain Terms
- Archive: Archiwum Panstwowe w Lodzi, *Teki Wessla* (1771), letters from Antoni Piasecki to Teodor Wessel:
  - `#4980` (27 April 1771, 4 cipher pages)
  - `#4938` (13 March 1771, 2 cipher pages, pre-registered unseen holdout)
- Public Domain & Reuse: The 1771 manuscripts are state archival records over 250 years old (Teodor Wessel 1720-1779, >245 years p.m.a.) published by Archiwum Panstwowe w Lodzi on *Szukaj w Archiwach* in the Public Domain (*Domena publiczna*, unrestricted public reuse). All direct scan URLs, dimensions, byte sizes, and SHA-256 digests are recorded in `frames.tsv`; zero binary scan/crop images are bundled in this target directory.

## 2. Cipher System & Physical 4-Position Turning Grille (3-Layer Evidence)
Both letters use a 20x20 syllable-level rotating Cardan grille (4 positions, 100 cutouts per position = 400 cells). The evidence rests on three distinct layers:
1. **Pre-registered geometry proof (`verification/RESULT_v1.json`):** Frozen `v1` `#4980 -> #4938` holdout (`9,999` controls, `z = +5.76`, `p = 0.00010`) plus shared physical half-page Row-9 cutouts `[c01, c03, c08, c10, c12]`.
2. **Strictly `#4980`-only unpinned shuffled-refit controls (`0` border pins, `0` Row-9 hints, `0` lookahead at `#4938`):** Stage 22 single-restart pure-Python control (`verification/stage22_shuffled_4980_refit_control.py`, ~6 min) and Stage 23 converged multi-restart control (`verification/stage23_converged_c4_control.py`, `15 x 20,000` steps/dir, `blind #4938 o5 = -2.7952`, `z = +10.02 / +10.42`, `p = 0.00990`, `R09_max = 5/5` in `0/200` controls; requires `numba` for fast JIT execution).
3. **Active `key.tsv` (Stage 24 `C4_CCW`, post-holdout 41-orbit pin):** `key.tsv` and `SIGN-MAP.tsv` store the locked 100-orbit 90-degree `C4_CCW` turning grille (`400/400` C4 orbit cells, exact `[100, 100, 100, 100]` cutouts, `0` horizontal and `0` vertical adjacencies, uncut full-length structural ribs on `R05, R10, R14` and `C08, C12`). Its 41 pinned orbits (`36` border orbits from `R01`/`R02` + `5` half-page Row-9 spill orbits) use rows inspected across all six pages (`#4980` p1-p4 and `#4938` p1-p2); the remaining 59 interior orbits converge identically (`100/100` orbits) whether fitted on `#4980` alone (Fit A) or all 6 pages (Fit B), reproduced in ~16s by `python targets/piasecki1771/verification/stage24_c4_turning_grille.py`. Side-by-side scores of locked `key.tsv`: on unedited `transcription_v16.txt` (`#4980 o5=-2.8548, m5_sp=-2.6721, sup=2.6669`; `#4938 o5=-2.7575, m5_sp=-2.4401, sup=3.1569`) vs. paleographically audited `transcription_v26d.txt` (`#4980 o5=-2.4921, m5_sp=-2.3388, sup=3.3709`; `#4938 o5=-2.4387, m5_sp=-2.1579, sup=3.8000`). Because `364` of `1,960` grid cells (`18.6%`; `253` in `#4980`, `111` in `#4938`; `38` pre-fit in Stages 23-24 and `326` post-fit in Stages 25-26g after `key.tsv` was locked) were edited after `transcription_v16.txt`, most of the language-model score gain from `v16` to `v26d` comes from those post-fit cell edits rather than the grille, and only the frozen `v1` holdout (`verification/RESULT_v1.json`) is independent of them. The earlier Stage 22 `C4_CW` table is retained below for historical comparison.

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

Note on `v18` removal and `pl-1790` corpus build: The earlier `v18` post-holdout free assignment (`132/400` C4 orbit cells) is NOT a physical turning grille and is NOT used in `key.tsv`; its superseded decode files (`decode_4980_v18.txt` and `decode_4938_v18.txt`) were removed in PR #2021, so the `v18` row is listed above solely for transparent comparison and can no longer be reproduced from this folder. Reproducing exact language-model scores from the scripts in `verification/` requires rebuilding `lang/corpora/pl-1790.txt` from the current `targets/deboli1789/clear/*.txt` via `python -m lang.build_pl1790`; an older corpus build shifts every score by `0.05` to `0.11`. After rebuilding `lang/corpora/pl-1790.txt` via `python -m lang.build_pl1790`, delete `lang/cache/pl-1790*` before running the verification scripts, or cached older n-gram models will make the scores come out lower.

### Complete List of 364 Changed Cells (`transcription_v16.txt` -> `transcription_v26d.txt`)
All `364` cell edits (`18.6%` of `1,960` grid slots: `253` in `#4980`, `111` in `#4938`; `38` pre-fit in Stages 23-24, `326` post-fit in Stages 25-26g) are also shipped in machine-readable TSV format in `cell_changes_v16_to_v26d.tsv` (100% round-trip verified against `transcription_v16.txt` and `transcription_v26d.txt`).

| Cell ID | Pass | `v16` | `v26d` | Word Context | Stage | Ink Basis |
|---|---:|---|---|---|---|---|
| `4938_p1_R01_c05` | 1 | `się,` | `sić,` | przenosić, | post-fit Stage 25-26g | scan_10_p9.jpg: s-i-c, |
| `4938_p1_R01_c10` | 2 | `zdra` | `żdża` | powyieżdżało, | post-fit Stage 25-26g | scan_10_p9.jpg: Polish diacritic/acute stroke in ink ('zdra' -> 'żdża') |
| `4938_p1_R01_c12` | 2 | `to,` | `ło,` | powyieżdżało, | pre-fit Stage 23-24 | scan_10_p9.jpg: high-crossbar Polish ł |
| `4938_p1_R01_c20` | 3 | `W:` | `JW:` | JW: | post-fit Stage 25-26g | scan_10_p9.jpg: clear JW: ligature |
| `4938_p1_R02_c01` | 3 | `Są` | `Pá` | Pá | post-fit Stage 25-26g | scan_10_p9.jpg: capital P + accented a |
| `4938_p1_R03_c03` | 3 | `gren` | `curren` | currentis | post-fit Stage 25-26g | scan_10_p9.jpg: c-u-r-r-e-n |
| `4938_p1_R03_c13` | 1 | `się` | `ie` | poiechałby. | post-fit Stage 25-26g | scan_10_p9.jpg: i-e |
| `4938_p1_R03_c19` | 3 | `dało` | `dato` | datowany | pre-fit Stage 23-24 | scan_10_p9.jpg: straight t crossbar (not ł) |
| `4938_p1_R04_c04` | 0 | `po:` | `JW:` | JW: | post-fit Stage 25-26g | scan_10_p9.jpg: capital letterform 'J' in ink ('po:' -> 'JW:') |
| `4938_p1_R04_c20` | 3 | `tem` | `łem` | miałem | pre-fit Stage 23-24 | scan_10_p9.jpg: tall high-crossbar Polish ł |
| `4938_p1_R05_c11` | 0 | `no` | `po` | ponieważ | post-fit Stage 25-26g | scan_10_p9.jpg: clear p-o |
| `4938_p1_R05_c16` | 0 | `ważnie` | `waż` | ponieważ | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('ważnie' -> 'waż') |
| `4938_p1_R06_c15` | 1 | `ia` | `ią` | maią | post-fit Stage 25-26g | scan_10_p9.jpg: nasal hook ą/ę in ink ('ia' -> 'ią') |
| `4938_p1_R07_c06` | 0 | `w` | `co` | Zalecono | post-fit Stage 25-26g | scan_10_p9.jpg: c-o |
| `4938_p1_R08_c04` | 0 | `ty` | `tym` | tym | post-fit Stage 25-26g | scan_10_p9.jpg: t-y-m |
| `4938_p1_R08_c14` | 3 | `dnie` | `dzie` | usadzeniu | post-fit Stage 25-26g | scan_10_p9.jpg: looped d-z-i-e |
| `4938_p1_R08_c17` | 0 | `się.` | `sić.` | donosić. | post-fit Stage 25-26g | scan_10_p9.jpg: s-i-c. |
| `4938_p1_R08_c20` | 3 | `poz` | `Pocz` | Poczty | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive ligature resolution ('poz' -> 'Pocz') |
| `4938_p1_R09_c01` | 1 | `dw` | `dla` | dla | pre-fit Stage 23-24 | scan_10_p9.jpg: d-l-a ligature |
| `4938_p1_R09_c06` | 2 | `mina` | `mnie` | mnie | post-fit Stage 25-26g | scan_10_p9.jpg: m-n-i-e |
| `4938_p1_R09_c07` | 3 | `skis` | `skie` | Sariskiey | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('skis' -> 'skie') |
| `4938_p1_R09_c18` | 2 | `dla` | `dzia` | działo, | pre-fit Stage 23-24 | scan_10_p9.jpg: looped d+z+i+a ligature |
| `4938_p1_R09_c20` | 2 | `to,` | `ło,` | działo, | pre-fit Stage 23-24 | scan_10_p9.jpg: high-crossbar Polish ł |
| `4938_p1_R10_c01` | 2 | `ak` | `iak` | iak | post-fit Stage 25-26g | scan_10_p9.jpg: i-a-k |
| `4938_p1_R10_c05` | 2 | `ce` | `le` | naylepiey | pre-fit Stage 23-24 | scan_10_p9.jpg: tall looped l+e |
| `4938_p1_R10_c07` | 2 | `puy` | `piey` | naylepiey | pre-fit Stage 23-24 | scan_10_p9.jpg: p+dotted-i+e+y |
| `4938_p1_R10_c15` | 2 | `swie` | `świa` | doświadczyć | post-fit Stage 25-26g | scan_10_p9.jpg: Polish diacritic/acute stroke in ink ('swie' -> 'świa') |
| `4938_p1_R10_c17` | 2 | `dety` | `dczyć` | doświadczyć | post-fit Stage 25-26g | scan_10_p9.jpg: Polish diacritic/acute stroke in ink ('dety' -> 'dczyć') |
| `4938_p1_R10_c19` | 2 | `be:` | `bę` | będąc | post-fit Stage 25-26g | scan_10_p9.jpg: nasal hook ą/ę in ink ('be:' -> 'bę') |
| `4938_p1_R11_c02` | 3 | `ney` | `nay` | nayprzód | post-fit Stage 25-26g | scan_10_p9.jpg: open a in nay |
| `4938_p1_R11_c04` | 3 | `prod` | `przód` | nayprzód | post-fit Stage 25-26g | scan_10_p9.jpg: p-r-z-o-d |
| `4938_p1_R11_c07` | 0 | `to` | `ło` | mało | pre-fit Stage 23-24 | scan_10_p9.jpg: high-crossbar Polish ł |
| `4938_p1_R11_c19` | 0 | `spra` | `sprze` | sprzeciwiaiących | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive ligature resolution ('spra' -> 'sprze') |
| `4938_p1_R12_c03` | 3 | `rała` | `raln` | Generalności, | post-fit Stage 25-26g | scan_10_p9.jpg: r-a-l-n |
| `4938_p1_R12_c04` | 2 | `ną` | `na` | na | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('ną' -> 'na') |
| `4938_p1_R12_c08` | 2 | `tyw` | `tym` | tym | post-fit Stage 25-26g | scan_10_p9.jpg: t-y-m |
| `4938_p1_R12_c09` | 0 | `nia` | `wia` | sprzeciwiaiących | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('nia' -> 'wia') |
| `4938_p1_R12_c11` | 0 | `iś` | `ią` | sprzeciwiaiących | post-fit Stage 25-26g | scan_10_p9.jpg: nasal hook ą/ę in ink ('iś' -> 'ią') |
| `4938_p1_R12_c13` | 0 | `cyk` | `cych` | sprzeciwiaiących | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('cyk' -> 'cych') |
| `4938_p1_R13_c09` | 3 | `pre` | `prę` | prędko | post-fit Stage 25-26g | scan_10_p9.jpg: nasal hook ą/ę in ink ('pre' -> 'prę') |
| `4938_p1_R13_c15` | 2 | `skie` | `Xią` | Xiąże | post-fit Stage 25-26g | scan_10_p9.jpg: nasal hook ą/ę in ink ('skie' -> 'Xią') |
| `4938_p1_R13_c18` | 2 | `nu` | `że` | Xiąże | post-fit Stage 25-26g | scan_10_p9.jpg: Polish diacritic/acute stroke in ink ('nu' -> 'że') |
| `4938_p1_R14_c04` | 2 | `wit` | `Wda` | Wda | post-fit Stage 25-26g | scan_10_p9.jpg: capital letterform 'W' in ink ('wit' -> 'Wda') |
| `4938_p1_R14_c12` | 0 | `Zyw` | `tys.` | tys. | post-fit Stage 25-26g | scan_10_p9.jpg: t-y-s. |
| `4938_p1_R16_c02` | 1 | `było` | `była` | była | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('było' -> 'była') |
| `4938_p1_R16_c07` | 0 | `nus` | `nas` | nas | pre-fit Stage 23-24 | scan_10_p9.jpg: open a (not u) in nas |
| `4938_p1_R16_c14` | 3 | `jo` | `trze` | Powietrze | pre-fit Stage 23-24 | scan_10_p9.jpg: t-r-z-e ligature |
| `4938_p1_R16_c17` | 0 | `zma` | `zmar` | zmartwiło, | post-fit Stage 25-26g | scan_10_p9.jpg: z-m-a-r |
| `4938_p1_R16_c18` | 3 | `wstać` | `ustać` | ustać | pre-fit Stage 23-24 | scan_10_p9.jpg: u-s-t-a-ć |
| `4938_p1_R16_c19` | 0 | `twi:` | `twi` | zmartwiło, | post-fit Stage 25-26g | scan_10_p9.jpg: t-w-i without colon |
| `4938_p1_R17_c02` | 3 | `to,` | `ło,` | miało, | pre-fit Stage 23-24 | scan_10_p9.jpg: high-crossbar Polish ł |
| `4938_p1_R17_c06` | 0 | `to,` | `ło,` | zmartwiło, | pre-fit Stage 23-24 | scan_10_p9.jpg: high-crossbar Polish ł |
| `4938_p1_R17_c09` | 1 | `stat` | `szał` | Marszałkowie | pre-fit Stage 23-24 | scan_10_p9.jpg: long-s+z+a+crossed-ł |
| `4938_p1_R18_c04` | 3 | `dżey` | `dzey` | prędzey | post-fit Stage 25-26g | scan_10_p9.jpg: 18th-c. cursive minim/loop resolution ('dżey' -> 'dzey') |
| `4938_p1_R18_c06` | 3 | `me` | `nie` | nie | pre-fit Stage 23-24 | scan_10_p9.jpg: n+dotted-i+e |
| `4938_p1_R18_c11` | 3 | `nda` | `iadą` | wyiadą | post-fit Stage 25-26g | scan_10_p9.jpg: i-a-d-a |
| `4938_p1_R18_c18` | 2 | `re` | `nę` | stronę | pre-fit Stage 23-24 | scan_10_p9.jpg: two-minim n + tailed ę |
| `4938_p1_R19_c05` | 3 | `to` | `ło` | dzieło | pre-fit Stage 23-24 | scan_10_p9.jpg: high-crossbar Polish ł |
| `4938_p1_R19_c08` | 2 | `chii` | `chci` | chciał | pre-fit Stage 23-24 | scan_10_p9.jpg: c-h-c-i |
| `4938_p1_R19_c11` | 0 | `nu` | `na` | na | post-fit Stage 25-26g | scan_10_p9.jpg: n-a |
| `4938_p1_R19_c16` | 3 | `my` | `wy` | wyprowadzone, | post-fit Stage 25-26g | scan_10_p9.jpg: clear w-y |
| `4938_p1_R19_c18` | 1 | `to,` | `ła,` | dokoła, | pre-fit Stage 23-24 | scan_10_p9.jpg: crossed ł+a, |
| `4938_p1_R19_c20` | 2 | `at` | `ał` | chciał | pre-fit Stage 23-24 | scan_10_p9.jpg: a + high-crossbar ł |
| `4938_p1_R20_c02` | 0 | `żąd` | `ztąd` | ztąd | post-fit Stage 25-26g | scan_10_p9.jpg: z-t-a-d |
| `4938_p1_R20_c06` | 3 | `P.` | `dzo` | wyprowadzone, | post-fit Stage 25-26g | scan_10_p9.jpg: looped d-z-o |
| `4938_p1_R20_c12` | 0 | `pro` | `po` | powyieżdżało, | post-fit Stage 25-26g | scan_10_p9.jpg: p-o |
| `4938_p1_R20_c17` | 1 | `br` | `In` | Interes | post-fit Stage 25-26g | scan_10_p9.jpg: I-n |
| `4938_p1_R20_c20` | 1 | `tensp` | `teres` | Interes | post-fit Stage 25-26g | scan_10_p9.jpg: t-e-r-e-s |
| `4938_p2_R01_c02` | 1 | `eno` | `cno` | mocno | post-fit Stage 25-26g | scan_11_p10.jpg: c-n-o |
| `4938_p2_R01_c08` | 0 | `Jey` | `tey` | tey | post-fit Stage 25-26g | scan_11_p10.jpg: 18th-c. cursive minim/loop resolution ('Jey' -> 'tey') |
| `4938_p2_R01_c10` | 2 | `kur` | `lar` | partykularnie | post-fit Stage 25-26g | scan_11_p10.jpg: l-a-r |
| `4938_p2_R01_c15` | 2 | `mie` | `mię` | między | post-fit Stage 25-26g | scan_11_p10.jpg: nasal hook ą/ę in ink ('mie' -> 'mię') |
| `4938_p2_R01_c16` | 0 | `bądź` | `bydź` | bydź | pre-fit Stage 23-24 | scan_11_p10.jpg: clear y descender in bydz |
| `4938_p2_R01_c17` | 2 | `Jey` | `dzy` | między | post-fit Stage 25-26g | scan_11_p10.jpg: d-z-y |
| `4938_p2_R01_c20` | 3 | `nie` | `pie` | popierać | post-fit Stage 25-26g | scan_11_p10.jpg: p-i-e |
| `4938_p2_R02_c02` | 2 | `do` | `so` | sobą | post-fit Stage 25-26g | scan_11_p10.jpg: s-o |
| `4938_p2_R02_c07` | 0 | `iść` | `iesz` | ieszcze | post-fit Stage 25-26g | scan_11_p10.jpg: 18th-c. cursive ligature resolution ('iść' -> 'iesz') |
| `4938_p2_R02_c14` | 2 | `ma` | `mo` | mowili | post-fit Stage 25-26g | scan_11_p10.jpg: 18th-c. cursive minim/loop resolution ('ma' -> 'mo') |
| `4938_p2_R03_c05` | 1 | `ty` | `tym` | tym | post-fit Stage 25-26g | scan_11_p10.jpg: t-y-m |
| `4938_p2_R03_c12` | 2 | `styd` | `styń` | Gostyński | pre-fit Stage 23-24 | scan_11_p10.jpg: s-t-y-ń with acute |
| `4938_p2_R03_c13` | 1 | `zi` | `dzi` | zadziwia | post-fit Stage 25-26g | scan_11_p10.jpg: d-z-i |
| `4938_p2_R04_c01` | 1 | `na` | `że` | że | post-fit Stage 25-26g | scan_11_p10.jpg: z-e |
| `4938_p2_R04_c03` | 1 | `do` | `da` | dawno | post-fit Stage 25-26g | scan_11_p10.jpg: d-a |
| `4938_p2_R04_c04` | 0 | `wia` | `wią` | mowią | post-fit Stage 25-26g | scan_11_p10.jpg: nasal hook ą/ę in ink ('wia' -> 'wią') |
| `4938_p2_R04_c05` | 3 | `wło` | `wto` | Powtore | pre-fit Stage 23-24 | scan_11_p10.jpg: straight t crossbar |
| `4938_p2_R04_c15` | 1 | `nie` | `nic` | nic | post-fit Stage 25-26g | scan_11_p10.jpg: n-i-c |
| `4938_p2_R04_c16` | 2 | `oświe` | `oświa` | oświadczyłem | post-fit Stage 25-26g | scan_11_p10.jpg: o-s-w-i-a |
| `4938_p2_R04_c19` | 2 | `ko` | `dzy` | oświadczyłem | pre-fit Stage 23-24 | scan_11_p10.jpg: d-z-y |
| `4938_p2_R04_c20` | 3 | `dzy` | `ho` | honor | pre-fit Stage 23-24 | scan_11_p10.jpg: looped h+o |
| `4938_p2_R05_c01` | 2 | `tem` | `łem` | oświadczyłem | post-fit Stage 25-26g | scan_11_p10.jpg: crossed l-e-m |
| `4938_p2_R05_c04` | 1 | `go` | `JW` | JW | post-fit Stage 25-26g | scan_11_p10.jpg: J-W |
| `4938_p2_R05_c07` | 2 | `chyt` | `chyl` | przychylność | pre-fit Stage 23-24 | scan_11_p10.jpg: tall uncrossed l |
| `4938_p2_R05_c10` | 2 | `nosi` | `ność` | przychylność | pre-fit Stage 23-24 | scan_11_p10.jpg: n-o-ś-ć |
| `4938_p2_R05_c13` | 0 | `w` | `co` | co | post-fit Stage 25-26g | scan_11_p10.jpg: c-o |
| `4938_p2_R05_c17` | 1 | `bst.` | `brał.` | odebrał. | pre-fit Stage 23-24 | scan_11_p10.jpg: b-r-a-ł. |
| `4938_p2_R06_c02` | 3 | `nos` | `nor` | honor | pre-fit Stage 23-24 | scan_11_p10.jpg: n-o-r |
| `4938_p2_R06_c06` | 3 | `dzie` | `dzię` | podziękować | post-fit Stage 25-26g | scan_11_p10.jpg: nasal hook ą/ę in ink ('dzie' -> 'dzię') |
| `4938_p2_R06_c08` | 1 | `ia` | `ię` | oddaię | post-fit Stage 25-26g | scan_11_p10.jpg: i-e |
| `4938_p2_R06_c17` | 2 | `usze` | `wsze` | zawsze | pre-fit Stage 23-24 | scan_11_p10.jpg: w-s-z-e |
| `4938_p2_R07_c01` | 0 | `Pro` | `Pru` | Pruskiey, | pre-fit Stage 23-24 | scan_11_p10.jpg: open u (not o) in Pru |
| `4938_p2_R07_c02` | 1 | `tey` | `kcyi` | Protekcyi | pre-fit Stage 23-24 | scan_11_p10.jpg: k-c-y-i |
| `4938_p2_R07_c03` | 0 | `stey,` | `skiey,` | Pruskiey, | post-fit Stage 25-26g | scan_11_p10.jpg: s-k-i-e-y |
| `4938_p2_R07_c13` | 3 | `re` | `nie` | odebranie | post-fit Stage 25-26g | scan_11_p10.jpg: n-i-e |
| `4938_p2_R07_c15` | 3 | `tt` | `te` | tego | post-fit Stage 25-26g | scan_11_p10.jpg: 18th-c. cursive minim/loop resolution ('tt' -> 'te') |
| `4938_p2_R07_c19` | 3 | `prze` | `proie` | proiektu | post-fit Stage 25-26g | scan_11_p10.jpg: 18th-c. cursive minim/loop resolution ('prze' -> 'proie') |
| `4938_p2_R08_c03` | 3 | `tku` | `ktu` | proiektu | post-fit Stage 25-26g | scan_11_p10.jpg: 18th-c. cursive minim/loop resolution ('tku' -> 'ktu') |
| `4938_p2_R08_c05` | 2 | `stey` | `stay` | iednostayną | post-fit Stage 25-26g | scan_11_p10.jpg: s-t-a-y |
| `4938_p2_R08_c08` | 2 | `na` | `ną` | iednostayną | post-fit Stage 25-26g | scan_11_p10.jpg: nasal hook ą/ę in ink ('na' -> 'ną') |
| `4938_p2_R08_c11` | 3 | `sitke` | `Mszka` | Mszka | post-fit Stage 25-26g | scan_11_p10.jpg: M-s-z-k-a |
| `4938_p2_R09_c01` | 1 | `sze` | `szę` | piszę | post-fit Stage 25-26g | scan_11_p10.jpg: nasal hook ą/ę in ink ('sze' -> 'szę') |
| `4938_p2_R09_c03` | 1 | `ne` | `się` | się | pre-fit Stage 23-24 | scan_11_p10.jpg: s-i-ę |
| `4980_p1_R01_c20` | 3 | `wie` | `wro` | Powrociwszy | post-fit Stage 25-26g | scan_02_p1.jpg: w-r-o ligature |
| `4980_p1_R02_c09` | 0 | `prz` | `przy` | przy | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('prz' -> 'przy') |
| `4980_p1_R02_c19` | 0 | `ła` | `za` | zatrzymuie, | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ła' -> 'za') |
| `4980_p1_R03_c03` | 3 | `wną` | `wraz` | wraz | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('wną' -> 'wraz') |
| `4980_p1_R03_c06` | 0 | `trz` | `trzy` | zatrzymuie, | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('trz' -> 'trzy') |
| `4980_p1_R03_c07` | 2 | `by` | `Oy` | Oyczyzny | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): capital letterform 'O' in ink ('by' -> 'Oy') |
| `4980_p1_R03_c20` | 0 | `pus` | `pun` | punktualnie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('pus' -> 'pun') |
| `4980_p1_R04_c01` | 1 | `by` | `zy` | dyspozycya | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('by' -> 'zy') |
| `4980_p1_R04_c07` | 0 | `aba` | `al` | punktualnie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('aba' -> 'al') |
| `4980_p1_R04_c09` | 0 | `ie` | `nie` | punktualnie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ie' -> 'nie') |
| `4980_p1_R04_c16` | 2 | `loc` | `soc` | Lasockiemu, | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('loc' -> 'soc') |
| `4980_p1_R05_c01` | 2 | `me,` | `mu,` | Lasockiemu, | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('me,' -> 'mu,') |
| `4980_p1_R05_c02` | 1 | `rab` | `ral` | Generalności | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('rab' -> 'ral') |
| `4980_p1_R05_c03` | 2 | `aie` | `aże` | ażeby | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('aie' -> 'aże') |
| `4980_p1_R05_c06` | 0 | `ry` | `sy` | odsyła, | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ry' -> 'sy') |
| `4980_p1_R05_c07` | 2 | `żu` | `ża` | żaden | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('żu' -> 'ża') |
| `4980_p1_R05_c08` | 0 | `tu,` | `ła,` | odsyła, | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): high-crossbar Polish ł vs t ('tu,' -> 'ła,') |
| `4980_p1_R05_c09` | 1 | `się` | `ści` | Generalności | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): Polish diacritic/acute stroke in ink ('się' -> 'ści') |
| `4980_p1_R06_c16` | 3 | `tą` | `ta` | Ordynata | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('tą' -> 'ta') |
| `4980_p1_R07_c04` | 1 | `du` | `Tu` | Tureckiey | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): capital letterform 'T' in ink ('du' -> 'Tu') |
| `4980_p1_R07_c10` | 3 | `dy.` | `dy` | Wojewodyny | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('dy.' -> 'dy') |
| `4980_p1_R07_c11` | 0 | `wsty` | `wszy` | wszystkie | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive ligature resolution ('wsty' -> 'wszy') |
| `4980_p1_R07_c12` | 1 | `kieg` | `kiey` | Tureckiey | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): final cursive -ey/-ay loop ('kieg' -> 'kiey') |
| `4980_p1_R07_c17` | 3 | `skieg` | `skiey` | Bełskiey | post-fit Stage 25-26g | scan_02_p1.jpg: final -ey loop |
| `4980_p1_R07_c18` | 0 | `dwo` | `swo` | swoie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('dwo' -> 'swo') |
| `4980_p1_R08_c03` | 3 | `ka` | `Ka` | Kasztelana | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): capital letterform 'K' in ink ('ka' -> 'Ka') |
| `4980_p1_R08_c04` | 0 | `nie` | `pie` | Papiery | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('nie' -> 'pie') |
| `4980_p1_R08_c06` | 3 | `rte` | `szte` | Kasztelana | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive ligature resolution ('rte' -> 'szte') |
| `4980_p1_R08_c11` | 3 | `lu` | `la` | Kasztelana | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('lu' -> 'la') |
| `4980_p1_R08_c13` | 0 | `dź` | `dał` | oddał | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('dź' -> 'dał') |
| `4980_p1_R08_c16` | 3 | `cier` | `Czer` | Czerskiego | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive ligature resolution ('cier' -> 'Czer') |
| `4980_p1_R08_c19` | 0 | `sto` | `sło` | Posłowi | post-fit Stage 25-26g | scan_02_p1.jpg: high-crossbar Polish ł vs t ('sto' -> 'sło') |
| `4980_p1_R09_c01` | 1 | `No` | `dzo` | osadzonemu | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive ligature resolution ('No' -> 'dzo') |
| `4980_p1_R09_c03` | 1 | `na` | `ne` | osadzonemu | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('na' -> 'ne') |
| `4980_p1_R09_c04` | 2 | `dłą` | `dzieć` | wiedzieć | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('dłą' -> 'dzieć') |
| `4980_p1_R09_c15` | 1 | `ły,` | `sy` | przesyłania | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ły,' -> 'sy') |
| `4980_p1_R09_c16` | 2 | `nie` | `śla` | domyśla | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('nie' -> 'śla') |
| `4980_p1_R10_c02` | 1 | `ta` | `ła` | przesyłania | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): high-crossbar Polish ł vs t ('ta' -> 'ła') |
| `4980_p1_R10_c03` | 2 | `ie` | `iż` | iż | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('ie' -> 'iż') |
| `4980_p1_R10_c13` | 0 | `nay` | `ncus` | Francuskiemu, | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('nay' -> 'ncus') |
| `4980_p1_R10_c16` | 0 | `nie` | `kie` | Francuskiemu, | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('nie' -> 'kie') |
| `4980_p1_R11_c02` | 3 | `nich` | `kich` | stężyckich | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('nich' -> 'kich') |
| `4980_p1_R11_c04` | 3 | `zania` | `zaraz` | zaraz | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('zania' -> 'zaraz') |
| `4980_p1_R11_c09` | 3 | `kon` | `hon` | honor | post-fit Stage 25-26g | scan_02_p1.jpg: looped h-o-n |
| `4980_p1_R11_c14` | 3 | `ożn` | `ozn` | oznaymić | post-fit Stage 25-26g | scan_02_p1.jpg: z-n without dot |
| `4980_p1_R11_c17` | 0 | `wit` | `wał` | obligował | post-fit Stage 25-26g | scan_02_p1.jpg: high-crossbar Polish ł vs t ('wit' -> 'wał') |
| `4980_p1_R11_c18` | 3 | `nie` | `mić` | oznaymić | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('nie' -> 'mić') |
| `4980_p1_R11_c19` | 0 | `do` | `go` | go | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('do' -> 'go') |
| `4980_p1_R12_c01` | 3 | `Za` | `Pa` | Panu | post-fit Stage 25-26g | scan_02_p1.jpg: capital P (not Z) |
| `4980_p1_R12_c15` | 3 | `leż` | `wi` | wizycie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('leż' -> 'wi') |
| `4980_p1_R12_c17` | 3 | `ły` | `zy` | wizycie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ły' -> 'zy') |
| `4980_p1_R12_c20` | 0 | `ać,` | `arł,` | umarł, | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('ać,' -> 'arł,') |
| `4980_p1_R13_c03` | 2 | `du` | `su` | Responsu | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('du' -> 'su') |
| `4980_p1_R13_c06` | 3 | `sty` | `sły` | słyszał. | post-fit Stage 25-26g | scan_02_p1.jpg: high-crossbar Polish l |
| `4980_p1_R13_c08` | 1 | `stka` | `stkie` | wszystkie | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('stka' -> 'stkie') |
| `4980_p1_R13_c09` | 3 | `szet.` | `szał.` | słyszał. | post-fit Stage 25-26g | scan_02_p1.jpg: high-crossbar Polish l |
| `4980_p1_R13_c12` | 1 | `lis` | `li` | listy | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('lis' -> 'li') |
| `4980_p1_R13_c16` | 3 | `prze` | `przód` | nayprzód | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('prze' -> 'przód') |
| `4980_p1_R13_c18` | 2 | `szłe` | `szcze` | ieszcze | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('szłe' -> 'szcze') |
| `4980_p1_R14_c03` | 1 | `też` | `tą` | kopertą | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): nasal hook ą/ę in ink ('też' -> 'tą') |
| `4980_p1_R14_c17` | 0 | `nie` | `pie` | papierow | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('nie' -> 'pie') |
| `4980_p1_R14_c18` | 1 | `mię` | `miey` | mieysce | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): final cursive -ey/-ay loop ('mię' -> 'miey') |
| `4980_p1_R15_c02` | 3 | `Woja` | `Woie` | Woiewodzina | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('Woja' -> 'Woie') |
| `4980_p1_R15_c04` | 3 | `widzi` | `wodzi` | Woiewodzina | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('widzi' -> 'wodzi') |
| `4980_p1_R15_c06` | 0 | `ła` | `ża` | żadnemu | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('ła' -> 'ża') |
| `4980_p1_R15_c13` | 0 | `Bo` | `Po` | Polakowi | post-fit Stage 25-26g | scan_02_p1.jpg: capital letterform 'P' vs 'B' in ink ('Bo' -> 'Po') |
| `4980_p1_R15_c14` | 1 | `ły.` | `sy` | odsyłał. | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ły.' -> 'sy') |
| `4980_p1_R16_c02` | 1 | `też.` | `łał.` | odsyłał. | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): high-crossbar Polish ł vs t ('też.' -> 'łał.') |
| `4980_p1_R16_c07` | 0 | `ku` | `ka` | kazał | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('ku' -> 'ka') |
| `4980_p1_R16_c08` | 1 | `rą` | `nął` | stanął | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('rą' -> 'nął') |
| `4980_p1_R16_c09` | 0 | `cał` | `zał` | kazał | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('cał' -> 'zał') |
| `4980_p1_R16_c11` | 3 | `wita` | `wiła` | mowiła | post-fit Stage 25-26g | scan_02_p1.jpg: high-crossbar Polish l |
| `4980_p1_R16_c15` | 1 | `tyś` | `tych` | tych | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('tyś' -> 'tych') |
| `4980_p1_R16_c17` | 0 | `du` | `da` | wydawać | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('du' -> 'da') |
| `4980_p1_R16_c19` | 0 | `wię` | `wać` | wydawać | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('wię' -> 'wać') |
| `4980_p1_R17_c02` | 3 | `mit` | `mił` | oznaymił | post-fit Stage 25-26g | scan_02_p1.jpg: high-crossbar Polish l |
| `4980_p1_R17_c05` | 3 | `go:` | `JW:` | JW: | post-fit Stage 25-26g | scan_02_p1.jpg: capital letterform 'J' in ink ('go:' -> 'JW:') |
| `4980_p1_R17_c14` | 1 | `da` | `Sa` | Sapieha | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): capital letterform 'S' in ink ('da' -> 'Sa') |
| `4980_p1_R17_c17` | 1 | `sie` | `pie` | Sapieha | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('sie' -> 'pie') |
| `4980_p1_R17_c20` | 0 | `ła` | `za` | zadziwiło | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ła' -> 'za') |
| `4980_p1_R18_c01` | 1 | `ho` | `ha` | Sapieha | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('ho' -> 'ha') |
| `4980_p1_R18_c06` | 3 | `orki` | `ocki` | Lasocki | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('orki' -> 'ocki') |
| `4980_p1_R18_c09` | 3 | `wska` | `wSta` | w Stambule | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('wska' -> 'wSta') |
| `4980_p1_R18_c12` | 0 | `to` | `ło` | zadziwiło | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): high-crossbar Polish ł vs t ('to' -> 'ło') |
| `4980_p1_R18_c13` | 1 | `ditti` | `Litt.` | Litt. | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): capital letterform 'L' in ink ('ditti' -> 'Litt.') |
| `4980_p1_R18_c20` | 3 | `Żyda` | `zydu` | rezyduiący, | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('Żyda' -> 'zydu') |
| `4980_p1_R19_c05` | 3 | `wsz` | `wszy` | wszystkie | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('wsz' -> 'wszy') |
| `4980_p1_R19_c08` | 2 | `ska` | `śl` | Umyślnym | post-fit Stage 25-26g | scan_02_p1.jpg: Polish diacritic/acute stroke in ink ('ska' -> 'śl') |
| `4980_p1_R19_c20` | 2 | `ym` | `nym` | Umyślnym | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('ym' -> 'nym') |
| `4980_p1_R20_c03` | 1 | `z` | `zł` | przywiozł | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): 18th-c. cursive minim/loop resolution ('z' -> 'zł') |
| `4980_p1_R20_c10` | 1 | `bu` | `bą` | sobą | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): nasal hook ą/ę in ink ('bu' -> 'bą') |
| `4980_p1_R20_c14` | 3 | `ttar` | `Bar` | Barskich | post-fit Stage 25-26g | scan_02_p1.jpg (recalibrated y0=1245 row box, correcting -2.43-row v16 crop offset): capital letterform 'B' in ink ('ttar' -> 'Bar') |
| `4980_p1_R20_c18` | 3 | `skis` | `skich` | Barskich | post-fit Stage 25-26g | scan_02_p1.jpg: 18th-c. cursive minim/loop resolution ('skis' -> 'skich') |
| `4980_p2_R01_c18` | 0 | `tyn` | `tym` | tym | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('tyn' -> 'tym') |
| `4980_p2_R03_c01` | 2 | `te` | `tu` | tu | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('te' -> 'tu') |
| `4980_p2_R03_c07` | 2 | `dzie` | `dzieć` | siedzieć | post-fit Stage 25-26g | scan_03_p2.jpg: Polish diacritic/acute stroke in ink ('dzie' -> 'dzieć') |
| `4980_p2_R03_c08` | 0 | `zdła` | `żdża` | wyieżdżaią | post-fit Stage 25-26g | scan_03_p2.jpg: Polish diacritic/acute stroke in ink ('zdła' -> 'żdża') |
| `4980_p2_R03_c15` | 2 | `Ina.` | `żna.` | można. | post-fit Stage 25-26g | scan_03_p2.jpg: Polish diacritic/acute stroke in ink ('Ina.' -> 'żna.') |
| `4980_p2_R03_c20` | 0 | `dy` | `sy` | Konsyliarze | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('dy' -> 'sy') |
| `4980_p2_R04_c10` | 1 | `Lun` | `Lan` | Lanckoronie | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('Lun' -> 'Lan') |
| `4980_p2_R04_c11` | 2 | `dzie` | `dzic` | Wojewodzic | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('dzie' -> 'dzic') |
| `4980_p2_R04_c12` | 0 | `tyn` | `łyń` | Wołyńscy | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish ł vs t ('tyn' -> 'łyń') |
| `4980_p2_R04_c18` | 0 | `dru` | `scy` | Wołyńscy | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('dru' -> 'scy') |
| `4980_p2_R05_c04` | 1 | `sie` | `nie` | Lanckoronie | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('sie' -> 'nie') |
| `4980_p2_R05_c05` | 2 | `dłg` | `dł` | rozwiodł | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('dłg' -> 'dł') |
| `4980_p2_R05_c17` | 1 | `zdra` | `żdża` | powyieżdżali. | post-fit Stage 25-26g | scan_03_p2.jpg: Polish diacritic/acute stroke in ink ('zdra' -> 'żdża') |
| `4980_p2_R06_c07` | 0 | `ść` | `Su` | Suchodolski. | post-fit Stage 25-26g | scan_03_p2.jpg: capital letterform 'S' in ink ('ść' -> 'Su') |
| `4980_p2_R06_c09` | 3 | `to` | `ło` | przyłoŻje | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish l |
| `4980_p2_R06_c10` | 1 | `się` | `szey` | naszey | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('się' -> 'szey') |
| `4980_p2_R06_c15` | 1 | `bne` | `tno` | bytności | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('bne' -> 'tno') |
| `4980_p2_R06_c19` | 2 | `dia` | `sia` | wysiaduie | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('dia' -> 'sia') |
| `4980_p2_R06_c20` | 3 | `stać` | `słać` | wysłać | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish l |
| `4980_p2_R07_c17` | 3 | `ney` | `nay` | naydaley | post-fit Stage 25-26g | scan_03_p2.jpg: open a in nay |
| `4980_p2_R08_c15` | 2 | `cya` | `cyą` | kontumacyą | post-fit Stage 25-26g | scan_03_p2.jpg: nasal hook ą/ę in ink ('cya' -> 'cyą') |
| `4980_p2_R09_c03` | 1 | `Żye` | `życ` | stężyckich | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('Żye' -> 'życ') |
| `4980_p2_R09_c08` | 1 | `kiś` | `kich` | stężyckich | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('kiś' -> 'kich') |
| `4980_p2_R09_c11` | 2 | `prze` | `prę` | prędko | post-fit Stage 25-26g | scan_03_p2.jpg: nasal hook ą/ę in ink ('prze' -> 'prę') |
| `4980_p2_R10_c16` | 0 | `sty` | `szy` | cieszynowi, | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('sty' -> 'szy') |
| `4980_p2_R11_c09` | 3 | `ież` | `iesz` | ieszcze | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('ież' -> 'iesz') |
| `4980_p2_R11_c10` | 1 | `szt` | `szał` | Marszałkiem | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish ł vs t ('szt' -> 'szał') |
| `4980_p2_R11_c11` | 3 | `cie` | `cze` | ieszcze | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('cie' -> 'cze') |
| `4980_p2_R11_c13` | 1 | `kien` | `kiem` | Marszałkiem | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('kien' -> 'kiem') |
| `4980_p2_R12_c07` | 3 | `sce` | `scu` | mieyscu | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('sce' -> 'scu') |
| `4980_p2_R12_c15` | 3 | `Dr` | `Dre` | Dreznie | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('Dr' -> 'Dre') |
| `4980_p2_R12_c16` | 2 | `ta` | `ła` | namieniała | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish ł vs t ('ta' -> 'ła') |
| `4980_p2_R12_c17` | 3 | `tnią` | `znie` | Dreznie | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('tnią' -> 'znie') |
| `4980_p2_R13_c13` | 3 | `ni` | `mi` | czpmiczymituDzieńbićken | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('ni' -> 'mi') |
| `4980_p2_R13_c17` | 1 | `mię` | `mier` | Sandomierskim | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('mię' -> 'mier') |
| `4980_p2_R14_c13` | 1 | `sło` | `szo` | z Powinszowaniem | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('sło' -> 'szo') |
| `4980_p2_R14_c16` | 2 | `no` | `po` | wspominała | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('no' -> 'po') |
| `4980_p2_R14_c18` | 1 | `nień` | `niem` | z Powinszowaniem | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('nień' -> 'niem') |
| `4980_p2_R15_c05` | 2 | `ta` | `ła` | wspominała | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish ł vs t ('ta' -> 'ła') |
| `4980_p2_R15_c18` | 0 | `pro` | `szo` | preszowa, | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('pro' -> 'szo') |
| `4980_p2_R15_c19` | 2 | `lit` | `list` | list | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('lit' -> 'list') |
| `4980_p2_R16_c01` | 3 | `ła` | `la` | relacyi | post-fit Stage 25-26g | scan_03_p2.jpg: uncrossed l in relacyi |
| `4980_p2_R16_c12` | 0 | `zu` | `za` | za | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('zu' -> 'za') |
| `4980_p2_R16_c17` | 0 | `kie` | `nie` | niemi | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('kie' -> 'nie') |
| `4980_p2_R16_c19` | 0 | `ni` | `mi` | niemi | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('ni' -> 'mi') |
| `4980_p2_R17_c09` | 1 | `cię` | `cie` | Woyciecha | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('cię' -> 'cie') |
| `4980_p2_R17_c11` | 0 | `koo` | `kro` | krotce | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('koo' -> 'kro') |
| `4980_p2_R17_c12` | 1 | `chą` | `cha` | Woyciecha | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('chą' -> 'cha') |
| `4980_p2_R17_c15` | 0 | `tie` | `tce` | krotce | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('tie' -> 'tce') |
| `4980_p2_R17_c16` | 2 | `ta` | `ła` | odebrała | post-fit Stage 25-26g | scan_03_p2.jpg: high-crossbar Polish ł vs t ('ta' -> 'ła') |
| `4980_p2_R18_c02` | 2 | `He` | `Re` | Responsu | post-fit Stage 25-26g | scan_03_p2.jpg: capital letterform 'R' vs 'H' in ink ('He' -> 'Re') |
| `4980_p2_R18_c03` | 0 | `bro` | `bno` | podobno | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('bro' -> 'bno') |
| `4980_p2_R18_c10` | 1 | `wsty` | `wszy` | zastawszy | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('wsty' -> 'wszy') |
| `4980_p2_R18_c16` | 0 | `des` | `dę,` | wyiadę, | post-fit Stage 25-26g | scan_03_p2.jpg: nasal hook ą/ę in ink ('des' -> 'dę,') |
| `4980_p2_R18_c18` | 2 | `ndu` | `nsu` | Responsu | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('ndu' -> 'nsu') |
| `4980_p2_R19_c02` | 1 | `lu` | `la` | kasztelana | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('lu' -> 'la') |
| `4980_p2_R19_c09` | 1 | `Cie` | `Czer` | Czerskiego | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive ligature resolution ('Cie' -> 'Czer') |
| `4980_p2_R19_c16` | 3 | `bbo` | `obo` | obozą | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('bbo' -> 'obo') |
| `4980_p2_R19_c17` | 0 | `rz` | `sz` | masz | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('rz' -> 'sz') |
| `4980_p2_R19_c18` | 1 | `Sro` | `pro` | proponowali | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('Sro' -> 'pro') |
| `4980_p2_R20_c08` | 1 | `wał` | `wa` | proponowali | post-fit Stage 25-26g | scan_03_p2.jpg: 18th-c. cursive minim/loop resolution ('wał' -> 'wa') |
| `4980_p3_R01_c06` | 0 | `nai,` | `nać,` | wykonać, | post-fit Stage 25-26g | scan_04_p3.jpg: Polish diacritic/acute stroke in ink ('nai,' -> 'nać,') |
| `4980_p3_R01_c18` | 0 | `Że` | `żył,` | dołożył, | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('Że' -> 'żył,') |
| `4980_p3_R02_c19` | 0 | `ie` | `ść` | iedność | post-fit Stage 25-26g | scan_04_p3.jpg: Polish diacritic/acute stroke in ink ('ie' -> 'ść') |
| `4980_p3_R03_c16` | 0 | `dły` | `dzy` | między | post-fit Stage 25-26g | scan_04_p3.jpg: d-z-y ligature |
| `4980_p3_R03_c19` | 3 | `dłe` | `dze` | przysiędze | post-fit Stage 25-26g | scan_04_p3.jpg: d-z-e ligature |
| `4980_p3_R04_c02` | 2 | `toto` | `łożo` | odłożony. | post-fit Stage 25-26g | scan_04_p3.jpg: high-crossbar Polish ł vs t ('toto' -> 'łożo') |
| `4980_p3_R04_c17` | 3 | `kon` | `tor` | senatorskiey | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('kon' -> 'tor') |
| `4980_p3_R04_c18` | 0 | `bos` | `kon` | konfidencya, | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('bos' -> 'kon') |
| `4980_p3_R05_c06` | 0 | `ti` | `fi` | konfidencya, | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('ti' -> 'fi') |
| `4980_p3_R05_c10` | 2 | `stey` | `szey` | dzisieyszey | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive ligature resolution ('stey' -> 'szey') |
| `4980_p3_R05_c11` | 0 | `cza,` | `cya,` | konfidencya, | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('cza,' -> 'cya,') |
| `4980_p3_R05_c15` | 2 | `sędzi` | `sessyi` | sessyi | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('sędzi' -> 'sessyi') |
| `4980_p3_R05_c17` | 1 | `częły.` | `sły` | słyszeli, | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('częły.' -> 'sły') |
| `4980_p3_R06_c04` | 3 | `czyś` | `czył` | raczył | post-fit Stage 25-26g | scan_04_p3.jpg: high-crossbar Polish l |
| `4980_p3_R06_c06` | 3 | `poz` | `przy` | przystąpić | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive ligature resolution ('poz' -> 'przy') |
| `4980_p3_R06_c07` | 0 | `wit` | `wił` | zamowił | post-fit Stage 25-26g | scan_04_p3.jpg: high-crossbar Polish ł vs t ('wit' -> 'wił') |
| `4980_p3_R06_c14` | 3 | `pie` | `pić` | przystąpić | post-fit Stage 25-26g | scan_04_p3.jpg: final -c acute |
| `4980_p3_R07_c03` | 0 | `dżyn` | `styń` | gostyńskim | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('dżyn' -> 'styń') |
| `4980_p3_R07_c07` | 3 | `low` | `lno` | Generalności | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('low' -> 'lno') |
| `4980_p3_R07_c12` | 1 | `ko` | `ho` | honor | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('ko' -> 'ho') |
| `4980_p3_R07_c14` | 1 | `nos` | `nor` | honor | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('nos' -> 'nor') |
| `4980_p3_R07_c16` | 0 | `ska` | `łka` | marszałka | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive minim/loop resolution ('ska' -> 'łka') |
| `4980_p3_R08_c07` | 0 | `to` | `ło` | doło | pre-fit Stage 23-24 | scan_04_p3.jpg: high-crossbar Polish l |
| `4980_p3_R08_c11` | 3 | `uży` | `uczy` | uczynić, | post-fit Stage 25-26g | scan_04_p3.jpg: u-c-z-y |
| `4980_p3_R08_c14` | 3 | `nie,` | `nić,` | uczynić, | post-fit Stage 25-26g | scan_04_p3.jpg: final -c acute |
| `4980_p3_R08_c20` | 3 | `nieb` | `rzekł` | przyrzekł | post-fit Stage 25-26g | scan_04_p3.jpg: 18th-c. cursive ligature resolution ('nieb' -> 'rzekł') |
| `4980_p4_R01_c19` | 1 | `Jm` | `dni` | dniach, | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('Jm' -> 'dni') |
| `4980_p4_R02_c15` | 1 | `uszy` | `wszy` | wszystkim | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('uszy' -> 'wszy') |
| `4980_p4_R03_c02` | 1 | `sł` | `st` | wszystkim | post-fit Stage 25-26g | scan_05_p4.jpg: straight t crossbar vs Polish ł ('sł' -> 'st') |
| `4980_p4_R03_c08` | 0 | `bić` | `bie` | siebie | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('bić' -> 'bie') |
| `4980_p4_R03_c17` | 2 | `Zie` | `Pre` | Prezentow | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'P' vs 'Z' in ink ('Zie' -> 'Pre') |
| `4980_p4_R03_c18` | 1 | `coś` | `cioł` | Przyiaciołom | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('coś' -> 'cioł') |
| `4980_p4_R03_c19` | 3 | `usz` | `wsz` | wszczególności | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('usz' -> 'wsz') |
| `4980_p4_R04_c01` | 1 | `im` | `om` | Przyiaciołom | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('im' -> 'om') |
| `4980_p4_R04_c06` | 1 | `na` | `Pa` | Pana | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'P' in ink ('na' -> 'Pa') |
| `4980_p4_R04_c07` | 0 | `no` | `wo` | Czerwonych | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('no' -> 'wo') |
| `4980_p4_R04_c13` | 3 | `gu` | `gól` | wszczególności | post-fit Stage 25-26g | scan_05_p4.jpg: Polish diacritic/acute stroke in ink ('gu' -> 'gól') |
| `4980_p4_R04_c15` | 1 | `wda` | `odda` | oddałem | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('wda' -> 'odda') |
| `4980_p4_R05_c02` | 1 | `tem` | `łem` | oddałem | pre-fit Stage 23-24 | scan_05_p4.jpg: tall high-crossbar Polish l |
| `4980_p4_R05_c04` | 1 | `to` | `ło` | łoicie | pre-fit Stage 23-24 | scan_05_p4.jpg: high-crossbar Polish l after by |
| `4980_p4_R05_c11` | 0 | `Lan` | `lany` | Porcelany | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('Lan' -> 'lany') |
| `4980_p4_R05_c17` | 1 | `tość` | `towi` | Ordynatowi | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('tość' -> 'towi') |
| `4980_p4_R05_c19` | 0 | `żen` | `zen` | Prezenta | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('żen' -> 'zen') |
| `4980_p4_R06_c01` | 1 | `No` | `Wo` | Woiewodziny | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'W' vs 'N' in ink ('No' -> 'Wo') |
| `4980_p4_R06_c04` | 3 | `dzia` | `Xcia` | Xcia | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'X' in ink ('dzia' -> 'Xcia') |
| `4980_p4_R06_c05` | 1 | `mdu` | `wodzi` | Woiewodziny | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive ligature resolution ('mdu' -> 'wodzi') |
| `4980_p4_R06_c06` | 3 | `Re` | `Ra` | Radziwiła | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('Re' -> 'Ra') |
| `4980_p4_R06_c10` | 1 | `De` | `Beł` | Bełskiey | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'B' vs 'D' in ink ('De' -> 'Beł') |
| `4980_p4_R06_c13` | 1 | `trdu` | `skiey` | Bełskiey | post-fit Stage 25-26g | scan_05_p4.jpg: final cursive -ey/-ay loop ('trdu' -> 'skiey') |
| `4980_p4_R06_c14` | 3 | `wta` | `wiła` | Radziwiła | post-fit Stage 25-26g | scan_05_p4.jpg: crossed l |
| `4980_p4_R06_c15` | 1 | `Kup` | `Kasz` | Kasztelanowi | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive ligature resolution ('Kup' -> 'Kasz') |
| `4980_p4_R07_c04` | 1 | `kano` | `lano` | Kasztelanowi | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('kano' -> 'lano') |
| `4980_p4_R07_c06` | 0 | `ses` | `500` | 500 | post-fit Stage 25-26g | scan_05_p4.jpg: numeral '500' in brown ink (misread as cursive 'ses') |
| `4980_p4_R07_c09` | 1 | `m` | `wi` | Kasztelanowi | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('m' -> 'wi') |
| `4980_p4_R07_c14` | 1 | `rdu` | `rskie` | Czerskiemu | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('rdu' -> 'rskie') |
| `4980_p4_R08_c10` | 2 | `stą` | `sła` | Posła | post-fit Stage 25-26g | scan_05_p4.jpg: high-crossbar Polish ł vs t ('stą' -> 'sła') |
| `4980_p4_R08_c14` | 3 | `do` | `go` | go | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('do' -> 'go') |
| `4980_p4_R08_c17` | 0 | `kien` | `kier` | Tabakier | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('kien' -> 'kier') |
| `4980_p4_R08_c20` | 3 | `wie` | `wić` | wyprawić | post-fit Stage 25-26g | scan_05_p4.jpg: final -c acute |
| `4980_p4_R09_c03` | 1 | `Im` | `in` | innym. | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('Im' -> 'in') |
| `4980_p4_R09_c08` | 1 | `ny.` | `nym.` | innym. | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('ny.' -> 'nym.') |
| `4980_p4_R09_c15` | 1 | `dłoy` | `Woy` | Woyciech | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'W' in ink ('dłoy' -> 'Woy') |
| `4980_p4_R10_c04` | 1 | `byle` | `byli` | bylismy | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('byle' -> 'byli') |
| `4980_p4_R10_c07` | 2 | `szyn` | `szym` | naszym | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('szyn' -> 'szym') |
| `4980_p4_R10_c09` | 1 | `y` | `u` | u | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('y' -> 'u') |
| `4980_p4_R10_c16` | 0 | `leń` | `lan` | galanteryi | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('leń' -> 'lan') |
| `4980_p4_R11_c03` | 1 | `stuw` | `stwa` | Państwa | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('stuw' -> 'stwa') |
| `4980_p4_R11_c14` | 3 | `li` | `ley` | daley | post-fit Stage 25-26g | scan_05_p4.jpg: final cursive -ey/-ay loop ('li' -> 'ley') |
| `4980_p4_R12_c09` | 0 | `pie.` | `pić.` | nakupić. | post-fit Stage 25-26g | scan_05_p4.jpg: Polish diacritic/acute stroke in ink ('pie.' -> 'pić.') |
| `4980_p4_R12_c17` | 3 | `lić` | `licz` | okoliczności. | post-fit Stage 25-26g | scan_05_p4.jpg: l-i-c-z |
| `4980_p4_R12_c19` | 3 | `zno` | `no` | okoliczności. | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('zno' -> 'no') |
| `4980_p4_R13_c12` | 1 | `ten` | `łem` | widziałem | post-fit Stage 25-26g | scan_05_p4.jpg: high-crossbar Polish ł vs t ('ten' -> 'łem') |
| `4980_p4_R14_c06` | 2 | `le` | `Re` | Regimentarz | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'R' in ink ('le' -> 'Re') |
| `4980_p4_R14_c14` | 2 | `tan` | `tarz` | Regimentarz | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive ligature resolution ('tan' -> 'tarz') |
| `4980_p4_R14_c16` | 2 | `Se.` | `Ge.` | Generalny | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'G' vs 'S' in ink ('Se.' -> 'Ge.') |
| `4980_p4_R15_c07` | 2 | `słd` | `skła` | składa | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('słd' -> 'skła') |
| `4980_p4_R15_c15` | 2 | `de` | `Re` | Regimentarstwo | post-fit Stage 25-26g | scan_05_p4.jpg: capital letterform 'R' in ink ('de' -> 'Re') |
| `4980_p4_R15_c17` | 2 | `gó` | `gi` | Regimentarstwo | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('gó' -> 'gi') |
| `4980_p4_R16_c06` | 3 | `aray` | `anay` | a naydaley | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('aray' -> 'anay') |
| `4980_p4_R16_c14` | 3 | `li` | `ley` | a naydaley | post-fit Stage 25-26g | scan_05_p4.jpg: final cursive -ey/-ay loop ('li' -> 'ley') |
| `4980_p4_R16_c16` | 3 | `Lud` | `lub` | lub | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('Lud' -> 'lub') |
| `4980_p4_R16_c18` | 3 | `to` | `czte` | cztery | pre-fit Stage 23-24 | scan_05_p4.jpg: 18th-c. cursive ligature resolution ('to' -> 'czte') |
| `4980_p4_R17_c01` | 2 | `Jar` | `tar` | Regimentarstwo | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('Jar' -> 'tar') |
| `4980_p4_R17_c05` | 3 | `die` | `dzie` | niedzieli | post-fit Stage 25-26g | scan_05_p4.jpg: d-z-i-e |
| `4980_p4_R17_c10` | 3 | `uy` | `wy` | wyieżdża | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('uy' -> 'wy') |
| `4980_p4_R17_c13` | 3 | `urda` | `ieżdża` | wyieżdża | post-fit Stage 25-26g | scan_05_p4.jpg: Polish diacritic/acute stroke in ink ('urda' -> 'ieżdża') |
| `4980_p4_R17_c18` | 0 | `kn` | `ką` | wielką | post-fit Stage 25-26g | scan_05_p4.jpg: nasal hook ą/ę in ink ('kn' -> 'ką') |
| `4980_p4_R17_c20` | 0 | `zi` | `fi` | figurę | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('zi' -> 'fi') |
| `4980_p4_R19_c07` | 3 | `no` | `wo` | Czerwonych | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('no' -> 'wo') |
| `4980_p4_R19_c11` | 0 | `z` | `y` | y | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('z' -> 'y') |
| `4980_p4_R19_c12` | 1 | `Sui` | `Ści` | Ściskam | post-fit Stage 25-26g | scan_05_p4.jpg: Polish diacritic/acute stroke in ink ('Sui' -> 'Ści') |
| `4980_p4_R19_c14` | 1 | `ch` | `sk` | Ściskam | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('ch' -> 'sk') |
| `4980_p4_R19_c20` | 2 | `roze` | `rostę` | starostę | post-fit Stage 25-26g | scan_05_p4.jpg: nasal hook ą/ę in ink ('roze' -> 'rostę') |
| `4980_p4_R20_c07` | 2 | `życ` | `rzyc` | Rzeczyckiego, | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive ligature resolution ('życ' -> 'rzyc') |
| `4980_p4_R20_c12` | 0 | `ona` | `zna` | znaczne | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('ona' -> 'zna') |
| `4980_p4_R20_c14` | 3 | `że` | `ze` | ze | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('że' -> 'ze') |
| `4980_p4_R20_c15` | 1 | `Nier` | `Pierz` | Pierzchała. | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive ligature resolution ('Nier' -> 'Pierz') |
| `4980_p4_R20_c17` | 1 | `myło` | `cha` | Pierzchała. | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('myło' -> 'cha') |
| `4980_p4_R20_c20` | 1 | `gą.` | `ła.` | Pierzchała. | post-fit Stage 25-26g | scan_05_p4.jpg: 18th-c. cursive minim/loop resolution ('gą.' -> 'ła.') |

## 3. Original pair only · verbatim `docs/_check_reading.py` Output
```
not a reading  0.015  1/68 sentences  holes 0.547  pl reading  tr=y  decode_4980_c4.txt  [decoded, not read]
not a reading  0.015  1/68 sentences  holes 0.548  pl reading  tr=y  reading_4980.md  [decoded, not read]
not a reading  0.103  3/29 sentences  holes 0.415  pl reading  tr=y  decode_4938_c4.txt  [decoded, not read]
not a reading  0.111  3/27 sentences  holes 0.413  pl reading  tr=y  reading_4938.md  [decoded, not read]
target: clean share 0.044, worst aplodz-4980 0.015, shapes {'reading': 2}, translated 2/2, plus 2 decoded, not read
```

Bracket-free and `pl.json.gz` diagnostic on `reading_4938.md`: Resolving non-`?` editorial brackets in memory (`[...]` -> plain text) gives `score_text(reading_4938.md, 'pl')`: `3/27` (`0.111`, `322` words, `hole_rate 0.429`), confirming that `#4938`'s low `_check_reading.py` score is driven by `lang/lexicons/pl.json.gz` (`LEX_MIN_COUNT = 3` from `pl-1790.txt`) omitting standard 1771 Polish words (`miałem`, `honor`, `odebrać`, `mało`, `było`, `chciał`, `mocno`, `Polak`, `Polski`, `służbie`, `Pruskiey`, `Generalności`, `Wieluński`, `JW`, `Marszałkowie`, `ukontentowany`, `przychylność`, `odebrał`, `nayniższy`) rather than remaining cipher holes. Self-decode replay disclosure: the `docs/_replay.py` exact-word match (`847/971 = 87.2%`; `#4980` `561/661 = 84.87%`, `#4938` `286/310 = 92.26%`, `0` unmarked, `0` dropped) compares `reading_4980.md` and `reading_4938.md` against their own mechanical decode (`key.tsv` applied to `transcription_v26d.txt`), measuring internal editorial/replay alignment rather than an independent decipherment share. Because `docs/_texts.py` requires a maintainer `reading_review` (`grade A|B`) for any `"read in part"` entry and contributors do not self-grade `reading_review`, both letters are kept honestly as `"not read"` / `"decoded, not read"` pending maintainer review.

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

Stage 24 41-orbit `C4_CCW` full reproduction (`python targets/piasecki1771/verification/stage24_c4_turning_grille.py`, `restarts=12, steps=12000`, `16.4s`; intermediate `transcription_v24.txt` was superseded by `transcription_v26d.txt`). After rebuilding `lang/corpora/pl-1790.txt` via `python -m lang.build_pl1790`, delete `lang/cache/pl-1790*` before running the verification scripts, or cached older n-gram models will make the scores come out lower. Note that `364` of `1,960` grid cells (`18.6%`; `38` pre-fit in Stages 23-24 + `326` post-fit in Stages 25-26g) were edited after `transcription_v16.txt`, so most of the score jump from `v16` to `v26d` reflects those post-fit edits rather than the grille, and only the frozen `v1` holdout (`verification/RESULT_v1.json`) is independent of them:

| Model | Training Data | Adj | Orbits vs key.tsv | #4980 o5 | #4980 m5_sp | #4980 sup | #4938 o5 | #4938 m5_sp | #4938 sup |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bundled `key.tsv` on unedited `v16` | Post-holdout 41-orbit | 0 | 100/100 | -2.8548 | -2.6721 | 2.6669 | -2.7575 | -2.4401 | 3.1569 |
| Bundled `key.tsv` on `v26d` | Post-holdout 41-orbit | 0 | 100/100 | -2.4921 | -2.3388 | 3.3709 | -2.4387 | -2.1579 | 3.8000 |
| Fit A (`C4_CCW`, 41-orbit pin, `v26d`) | `#4980` only | 0 | 100/100 | -2.4921 | -2.3388 | 3.3709 | -2.4387 | -2.1579 | 3.8000 |
| Fit B (`C4_CCW`, 41-orbit pin, `v26d`) | Joint 6-page | 0 | 100/100 | -2.4921 | -2.3388 | 3.3709 | -2.4387 | -2.1579 | 3.8000 |

Fit A vs Fit B orbit agreement: `100/100` (and `100/100` against bundled `key.tsv`). Locked `key.tsv` `--quick` cross-check on `transcription_v16.txt`: `#4980 o5=-2.8548`, `#4938 o5=-2.7575`.

Archival neighbor sweep: Direct public-domain `photos.szukajwarchiwach.gov.pl` scans from `catalogue.json` confirmed that `#4937` (unit `6537302` scan 5, 27 Feb 1771) and `#4939` (unit `6537302` scan 16, 19 Mar 1771) are additional 20x20 Piasecki Cardan grille pages with identical brown-ink registration corners, accompanied by three clear Piasecki autograph letters used as paleographic ground truth. Both letters were outside the original fit and tests. Their separate applications appear below.

## Transcription doubts

The changed groups of issue #5127 are listed in `proposed_cells_5127.tsv`; except for twelve they were not looked at on the scans.

For the four additions, [the collation log](wessel_changes.tsv) preserves the first editor’s proposals, including disputed ones. A proposed change in that log can have been rejected in the reading. The [gap register](wessel_gaps.tsv) gives each uncertain word or unparsed stretch in order, with the underlying letters or figures. Case, punctuation and spaces are removed there. Physical coordinates are one-based.

- #4937 (p. 1 R06C03/05) - read: o [?sekret]; checked: image, decode, transcription; The short initial stroke of *se* resembles R07C18 more than the loop of *d* at R09C01. Both saved grids have *ode | kret*. R09C08/10 suggests *bardziey* with descending y. The request concerns secrecy to avoid further harassment.
- #4937 (R03C10/12, R09C11, R11C08/10/13, R13C02, R16C13, R18C01) - read: probable *zaraz*, raised m after 90, later figure possibly 6000; checked: image, decode, transcription; The verb is insecure and one cell cancelled. The last sentence permits *Tu ia … nie zaczynam* or *Tu się … nie zaczyna*. The ending *pluralitatę* is conjectural.
- #4939 (R06C18/20, R07C05) - read: [?skonczone]; checked: image, decode, transcription; Both first readings have *sko | now. | ne.*. The proposed double s in the collation is unsupported. The majority vote is visible, its outcome uncertain.
- #4939 (R16C18/20 to R19C05) - read: possible return with six thousand ducats; checked: image, decode, transcription; The name ends *sie* or *nie* before a proposed *rie*. R17C05/07/10 may read *po | wro | cił* and R19C01/03/05 *przy | wio | zł*. Only *Tysięcy* survives unchanged in this clause. At R03C20 and R04C04 *same* and *dawne* compete.
- #4939 (R09C15, R10C02, R19C09/12/14/18) - read: do [?Porty] and [?nogi] [?Panskie]; checked: image, decode, transcription; The first pair admits *Por | ty*. The descent and dot at R19C09 support the formula “I clasp your feet”. The intervening restriction on sending letters may include Latin *privata authoritate*.
- #4679 (p. 1 R04C17, R19C19, R20C04) - read: possibly two letters, then *nie, bo* at the later join; checked: image, decode; Neither the action affecting the army nor a proposed departure can be supplied securely.
- #4679 (p. 2 R02C10, R03C02/05/13, R04C06) - read: [?Jozef] [?Chomentowski]; checked: image, decode, transcription; The first projection has *figura sorcf ohomcntowski manu propria aa*. The name needs s→J, r→z, c→e, o→C, c→e. The formula does not authenticate the hand. Both trailing letters remain unresolved.
- #4681 (p. 1 R19C05/07/10/13/16/19) - read: possible *pomieszczenie* followed by a title; checked: image, decode, transcription; A formal appointment is uncertain. The three possible mentions of Dumouriez have different endings (R03C20, R10C13, R09C15). The army clause permits opposing senses.
- #4681 (p. 2 R05C02/12, R06C05) - read: restored Easter greeting; checked: image, decode; The changes *te → łe*, *tua → luia*, *iew → ię* leave only *Panu* unchanged. In the warning *na listy nasze* survives, while *bardzo czatuią* depends on two edits.
- #4681 (38-cell 4x audit, 2026-12-26, [cell_changes_4681_audit.tsv](cell_changes_4681_audit.tsv), issue #4074, Vincent Johansson with Google Gemini (via Google Antigravity)) - read: see the audit file; checked: image, decode; **37 of the 38 cells differ from `transcription_4681_blind.txt`** (while `4681_p1_R13C04` `bszy -> szy` restores the blind transcription `szy`), and **the sense was known when re-inspecting the scans at 4x magnification**. In maintainer review of 18 of the 20 Page 1 cells, 15 agreed and **three Page 1 cells were unclear and are explicitly marked doubtful** here, in `cell_changes_4681_audit.tsv`, `wessel_changes.tsv`, `reading_4681.md`, and `translation_4681.md`: **row 5 cell 20 (`pier`, `[?pierwy]`)**, **row 8 cell 4 (`sta`, `[?starać]`)**, and **row 13 cell 2 (`stra`, `[?straszy]`)**. The 18 Page 2 cells have not been independently checked on the scan. The letter remains **decoded, not read**.

### Original pair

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
- Stage 26a-26g 4x Lanczos visual audit across all 6 pages (`transcription_v26d.txt`, `364` total cell edits from `transcription_v16.txt`, `253` in `#4980` and `111` in `#4938`, `38` pre-fit in Stages 23-24 and `326` post-fit in Stages 25-26g; see complete 364-row table in Section 2 and `cell_changes_v16_to_v26d.tsv`): resolved recurring 18th-century Polish `ł/t`, `dz/dl`, `sz/st`, nasal-hook, and ligature confusions and bracketed all remaining non-words and orphaned syllable shards (`docs/_replay.py` self-decode alignment of `reading_*.md` against its own `key.tsv` + `transcription_v26d.txt` decode: `847/971 = 87.2%`, `22` marked, `102` unread, `0` unmarked, `0` dropped; `#4980` `561/661 = 84.87%`, `#4938` `286/310 = 92.26%`) - read: verified on calibrated 4x Lanczos plates; checked: image, decode, transcription
- Independent 2026-12-21 paleographic audit (`KubaFracek`, claim `#2712`, full log in `WORKLOG.md` and `cell_changes_v26d_to_v27.tsv`): verified the Stage 24 `C4_CCW` grille (`verify_grille.py`, `lang.lm` `pl-modern` order-4 unspaced, `N=500`: `v16=-2.71885`, `v26d=-2.54266`, `v27=-2.54958`, `blind4=-2.79973`; `random_C4_CCW` `z=+14.18` on `v16` and `z=+16.93` on `blind4`; `within_row_perm` `z=+14.70` and `z=+18.02`; `0/300` single-orbit perturbations improve both `v16` and `blind4`; `26/1200` non-C4 single-cell deltas under `pl-modern o4 ns` are orthographic/abbreviation artifacts such as `R06c12` `4938_p1:Jzbie`, not stencil defects). Visually audited all `16` `[?]` spans on `#4938` (`16 -> 9` remaining: resolved `naszych`, `teraz`, `krajowi`, `jakowys`, `konkludowane,`, `na nogę` [flattened `g` bowl noted], `à temu`, split `Bardzo by` out of `Q08`, and reverted Stage 25-26g post-fit `4938_p1_R14_c12` `tys. -> zJW` matching `4980_p1_R03_c14`), confirmed `4980_p3 R04` (`senatorskiey`, `konfidencya,`, `sessyi`), and resolved `10` `[?]` spans on `#4980` (`86 -> 76` remaining: `z JW:`, `JW:`, `Chełmski`, `iachać`, `do obozu`, `JW`, `takich`, `innych` [compressed final minim noted], `Xcia`). Every departure from restored `transcription_v26d.txt` (`19` cells total: `9` `#4938`, `10` `#4980`) is written to `transcription_v27.txt` and recorded in `cell_changes_v26d_to_v27.tsv`; `transcription_v26d.txt` is preserved unchanged; `4938_p1` `Q07` (`R10c04` reads `ypot`/`ymot`, not `prę`), `Q08` prefix (`R13c17` `na`/`nia`, `R13c19` `mia`, `R14c03` `ten`/`ter`), `Q01` (`resp. on nie`), `Q02` (`Gato`), `Q03` (`nienieszą`), `Q06` (`wieić`), `Q10`/`Q11` (`Konbylis`/`nieali`), and `4938_p2` `Q14` (`[?w]`, clear ink `w` but redundant syntax in `w partykularnie`) remain honestly marked `[?]` - read: verified on 3x-5x Lanczos crops of AP Lodz scans; checked: image, decode, transcription

## Remaining gaps

- 4679: 57 words where the text needs a changed group, 7 supplied or doubtful - blocker: workable; read these groups on the public scans, without the text in view
- 4937: 6 words where the writer slipped or a group can be read two ways - blocker: illegible; looked at on the scan (`cells_open_2026-12-30.tsv`, `replay.tsv`)
- 4938: 11 words where the writer slipped or a group can be read two ways - blocker: illegible; looked at on the scan (`cells_open_2026-12-30.tsv`, `replay.tsv`)
- 4939: 41 words where the text needs a changed group, 1 supplied or doubtful - blocker: workable; read these groups on the public scans, without the text in view
- 4681: 99 words where the text needs a changed group, 8 supplied or doubtful - blocker: workable; read these groups on the public scans, without the text in view
- 4980 pp. 1-3: 86 words where the text needs a changed group, 4 supplied or doubtful - blocker: workable; read these groups on the public scans, without the text in view
- 4980 p. 4: 47 words where the text needs a changed group, 5 supplied or doubtful - blocker: workable; read these groups on the public scans, without the text in view
- Pułaski 1909, pp. 302-303, not compared with 4980 p. 4 - blocker: workable; open the print

## Escalation
- [x] siblings: checked the original Piasecki pair and the earlier #4680 comparison. The latter uses an earlier table, as recorded in [its input manifest](../chomentowski1771/verification/local-freezes/PRETRAIN.sha256.txt).
- [x] clear-pages: reviewed the archive surveys of /144, /154 and /162, including separately dated letters, clear closings and the reply in the opposite direction. No matching clear copy was identified.
- [x] print: checked the [printed parallels and their dates](PRIOR_ART.md). The separate two-volume history was only partly accessible.
- [x] retry: compared a second transcription of the two Piasecki sheets and samples of the other letters, then revisited disputed strokes. Neither inspection nor alternate grilles supplied a secure continuation.

- [x] siblings: checked AP Lodz *Teki Wessla* units `6537312` (`#4980`) and `6537302` (`#4938`) and confirmed shared 20x20 grille geometry via the pre-registered holdout (`RESULT_v1.json` `z = +5.76`) and shared physical Row-9 cutouts `[c01, c03, c08, c10, c12]`.
- [x] clear-pages: checked all adjacent clear headers, closings, and address leaves (`scan_07_p6_addr.jpg`); none is a decipherment of the cipher text.
- [x] known-keys: checked neighboring *Teki Wessla* keys (`wessel1771` pigpen `#4981`, `lasocki1771` numerical `#4690-4691`); `#4980`/`#4938` is a distinct 20x20 syllable Cardan grille transposition.
- [x] print: checked Cyphersolver catalogue and *Teki Wessla* finding aids; found no printed decipherment of `#4980` or `#4938` in those sources.
- [x] key-rebuild: fitted Stage 22 `#4980`-only 100-orbit 90-degree `C4_CW` and `V4` turning grilles (`C4_CW` blind `#4938 o5 = -2.7711`), and locked active Stage 24 `C4_CCW` `key.tsv` (`400/400` C4 orbit cells, `[100,100,100,100]`, `adj=0`; `41` pinned orbits use rows inspected across all six pages `#4980` p1-p4 and `#4938` p1-p2, while the `59` interior orbits converge `100/100` identically on `#4980` alone or all 6 pages; unedited `v16` `#4980 o5 = -2.8548`, `#4938 o5 = -2.7575` vs. post-edit `v26d` `#4980 o5 = -2.4921`, `#4938 o5 = -2.4387` after `364` cell edits).
- [x] retry: ran 200-trial shuffled-`#4980` refit holdout controls (Stage 22 single-restart `P=3 o5` `p=0.0099/0.0297`, `C4 m5_spaced` `p=0.0396/0.0396`; Stage 23 converged unpinned `C4` `z=+10.02/+10.42`, `p=0.00990`, `0/200` controls) and relabeled honestly as `not read` / `decoded, not read`.

## Wessel

### Four further letters, 15 December 2026

The [Stage 24 grille](key.tsv) gives connected passages on six more pages without changing a cell assignment, rotation or pass order. At that time all four documents were **decoded, not read**. The authors report news, plans and rumours. A deciphered report alone cannot establish that a payment, journey or negotiation took place.

Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, *Teki Wessla*, 39/592/0/1.4. [Scan URLs, dimensions and hashes](frames.tsv). The readings retain the clear text outside ⟦ ⟧. The last column links to the literal pass output on the collated grids. Each page starts again with pass 3, then 0, 2, 1, in physical row order. The second page of #4679 has seven rows.

| Letter | Unit and scans | Polish | English | First grid | Collated | Output |
|---|---|---|---|---|---|---|
| #4937, Piasecki, 27 February | [/154](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537302), 5 | [Text](reading_4937.md) | [Translation](translation_4937.md) | [Grid](transcription_4937_blind.txt) | [Grid](transcription_4937.txt) | [Passes](decode_4937_c4.txt) |
| #4939, Piasecki, 19 March | /154, 16 | [Text](reading_4939.md) | [Translation](translation_4939.md) | [Grid](transcription_4939_blind.txt) | [Grid](transcription_4939.txt) | [Passes](decode_4939_c4.txt) |
| #4679, Chomentowski, 5 February | [/144](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537291), 11–12 | [Text](reading_4679.md) | [Passages](translation_4679.md) | [Grid](transcription_4679_blind.txt) | [Grid](transcription_4679.txt) | [Passes](decode_4679_c4.txt) |
| #4681, probably the marshal of Wieluń, 27 March | [/162](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537311), 2–3 | [Text](reading_4681.md) | [Excerpts](translation_4681.md) | [Grid](transcription_4681_blind.txt) | [Grid](transcription_4681.txt) | [Passes](decode_4681_c4.txt) |

- **#4937.** The Dresden report, illness and pension offer survive. The request appears to concern **secrecy**. The reference to war does not settle whether the two rulers would fight together or against one another.
- **#4939.** Both instances of *Generał Korczynski* refer to the **Korczyn general assembly**. Its provinces are to raise levies. Entry into Poland depends on the legion actually existing and on the recapture of Kraków. The marshal of Kraków's likely destination is the **Ottoman Porte**. See the [resolution and April parallel](PRIOR_ART.md#printed-evidence).
- **#4679.** The probable cipher signature is restored. [Konopczyński named Józef Chomentowski in 1931, p. 187, PDF p. 217](https://bc.radom.pl/Content/46307/PU-758.pdf#page=217). Neither a new identification nor an authenticated autograph is claimed. The risk to the Confederation is conditional.
- **#4681.** The letter acknowledges one written on the sixteenth. Morzkowski and Wessel are probable parties (the separate wrapper on scan 4 is now solved in `targets/wesselwrapper1771`, confirming addressee Teodor Wessel). The Easter greeting on the fragmentary second page is restored. A 2026-12-26 38-cell 4x paleographic audit ([cell_changes_4681_audit.tsv](cell_changes_4681_audit.tsv), issue #4074; **37 of 38 cells differ from `transcription_4681_blind.txt`**, `4681_p1_R13C04` restores blind `szy`, and **the sense was known when re-inspecting the scans**) expanded several previously unread clauses on both pages; **three unclear Page 1 cells — row 5 cell 20 (`pier`), row 8 cell 4 (`sta`), and row 13 cell 2 (`stra`) — are explicitly marked doubtful** (`[?pierwy]`, `[?starać]`, `[?straszy]`), Page 2 remains unchecked by the maintainers, and the letter stays **decoded, not read**.

### Counting the cipher words

A strict word is an unbracketed contiguous spelling in the collated projection. The first column further requires every contributing cell to have the same spelling and no doubt flag on the first grid. This counts the final word divisions on two grids. It does not count words known before inspecting the output. Compare after NFC, case and punctuation only. Figures, abbreviated titles, doubtful words, supplied letters and all unparsed stretches are holes. The collation changes in `wessel_changes.tsv` affect 101, 77, 71 and 129 positions respectively (for `#4681`: 93 initial collation edits plus 37 new edits from the 38-cell 4x audit, minus 1 restoration of blind `4681_p1_R13C04 szy`). The printed proposals sometimes depart from the grid choices. Every departure is bracketed.

| Letter | First | Including collation | Minimum holes | Unparsed runs | Alphabetic cells masked / replayed |
|---|---:|---:|---:|---:|---:|
| #4937 | 106 | 164 | 42 | 0 | 87 / 398 |
| #4939 | 103 | 141 | 49 | 15 | 145 / 399 |
| #4679 | 121 | 161 | 48 | 30 | 197 / 537 |
| #4681 | 187 | 278 | 78 | 36 | 304 / 800 |

The repository counter takes a bare […] as one hole of unknown extent. A sized mark gives a minimum at discernible divisions, e.g. three-word stretches in `#4681` p. 1 and p. 2. The last three word denominators are minima, so their shares remain unknown. For #4937 the share is conditional on taking each proposed word as one slot. The totals measure spellings at proposed boundaries. Even a perfect match can have the wrong division or sense.

Replay substitutes a mask the width of the underlying letters for each entire gap or proposal before alignment. For the additions, ł maps to l on both sides of the mechanical check only. A cell touching a mask is unread. The pure figures at #4937 R11C13 and #4679 p. 1 R08C14 are holes in the word audit and outside letter replay. Two cancellations and two blank positions have no letter output. On #4681 p. 2 alone, 208 of 400 cells touch a gap. The original #4980 and #4938 comparisons and their own word conventions are unchanged.

### Test of the published grille

The first grids were fixed locally before projection, with no public timestamp for these new tests. Earlier work had sampled the collection, including four rows on each Piasecki sheet. The two restricted runs omit the opening rows previously used in [the Chomentowski comparisons](../chomentowski1771/NOTES.md). Each includes all of its second page. Full and restricted runs overlap.

The score is mean unspaced Polish four-letter log probability, using the repository's pl-modern model. Higher is better. The table gives the best of 10,000 draws per control. The first two controls permute within physical rows or choose a random phase for each rotational orbit before sorting labels 3, 0, 2, 1. That phase ordering makes unequal turns. The second pair uses fresh row permutations and masks with consecutive counterclockwise quarter-turns, one mask shared across pages.

| First grid | Letters | Score | Row | Phase | Fresh row | Consecutive turns |
|---|---:|---:|---:|---:|---:|---:|
| #4937 | 1072 | −2.84011 | −3.10359 | −3.03914 | −3.10207 | −3.04086 |
| #4939 | 1084 | −2.74215 | −2.83901 | −2.82052 | −2.86144 | −2.82646 |
| #4679 | 1192 | −2.90873 | −3.38663 | −3.24346 | −3.37866 | −3.29206 |
| #4679 p. 1 rows 14–20 + p. 2 | 564 | −2.93473 | −3.37871 | −3.29471 | −3.41018 | −3.28625 |
| #4681 | 2126 | −2.75025 | −2.96873 | −2.92091 | −2.95400 | −2.91301 |
| #4681 p. 1 rows 7–20 + p. 2 | 1794 | −2.76798 | −2.96494 | −2.91863 | −2.97070 | −2.91128 |

No control tied or beat the published table in those six runs. Random masks can have touching apertures. In additional internal checks, some close masks without touching apertures scored higher, and one of 10,000 consecutive-turn masks beat the published grille on #4939 after removing its four pilot rows. These results support transfer. They cannot identify a unique historical stencil or validate individual words. The substitution refit in docs/_validate.py is inapplicable to this transposition.

Run from the repository root, with NumPy and the shared Polish model. The first run of the model loader can fetch the corpus. The saved table used here has SHA-256 `07b8d084e6f5911c84de1f1941588eff838cefdd67e46ae5540068fd28fabf1e`.

    python -B targets/piasecki1771/test_wessel_grille.py
    python -B targets/piasecki1771/check_wessel.py
    python -B docs/_replay.py piasecki1771 --check
    python -B targets/piasecki1771/verify_4980.py

### Credit and assistance

**impossiblebearclaw** (git author zambrjan) contributed the original pair and recovered the grille in [#1842](https://github.com/dbourdeau/cyphersolver/pull/1842), [#2021](https://github.com/dbourdeau/cyphersolver/pull/2021) and [#2209](https://github.com/dbourdeau/cyphersolver/pull/2209). The Piasecki additions use a known correspondence key. The other two test this published table on related correspondence. Daniel Bourdeau and the archive survey identified the witnesses. Andrew Beling's [#2165](https://github.com/dbourdeau/cyphersolver/pull/2165) preceded these comparisons and used an earlier grille. [Prior work and printed sources](PRIOR_ART.md).

Craig Vander Galien directed the four additions. Google Gemini transcribed and collated the grids and drafted readings. OpenAI Codex made a second transcription of the Piasecki sheets and samples of the other letters, checked the tests, and revised the Polish and English. The second-page samples followed disclosure of the proposed signature and greeting. Model reviews were internal. No maintainer grade is asserted.

On 26 December 2026 (issue [#4074](https://github.com/dbourdeau/cyphersolver/issues/4074)), Vincent Johansson (OrjanLax345) with Google Gemini (via Google Antigravity) contributed the 38-cell 4x paleographic audit of `#4681` (`cell_changes_4681_audit.tsv`; 37 cells differing from `transcription_4681_blind.txt`, `4681_p1_R13C04` restoring blind `szy`, sense known when re-inspecting the scans; three unclear Page 1 cells marked doubtful). `#4681` remains **decoded, not read**.

Continuous texts, translations and proposed groups of 29 December 2026: Krzysztof Atlasiewicz, with an AI model (issue #5127, CC BY 4.0). Counts and marks: the review (AI agent).
