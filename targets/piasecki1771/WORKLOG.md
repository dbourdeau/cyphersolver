# WORKLOG — `piasecki1771` Independent Paleographic Audit & Grille Verification (`#2712`)

- **Date:** 2026-12-21
- **Contributor:** Jakub Frąckiewicz (`@KubaFracek`)
- **Claim:** `#2712` (catalogues `4938` & `4980`, active until 1 Jan 2027)
- **Scope:** Independent verification of the published Stage 24 `C4_CCW` turning grille (`key.tsv`), full zoomed visual audit of all `16` `[?]`-marked spans in `#4938`, visual check of `4980_p3 R04` (`senatorskiey` / `konfidencya,`), targeted visual audit of short `[?]` spans in `#4980`, and transparent logging of every departure from the preserved `transcription_v26d.txt` (`56394e10...`) into `transcription_v27.txt` (`fcefb2dc...`).
- **Policy:** No hallucinated or forced readings. Every resolved `[?]` span is backed by 3x–5x Lanczos crops from the full-resolution AP Łódź scans (`4938_10.jpg` `2540×3150`, `4938_11.jpg` `2540×3156`, `4980_2.jpg` `2970×3648`, `4980_3.jpg` `2437×3187`, `4980_4.jpg` `2485×3190`, `4980_5.jpg` `2455×3127`). `verification/` and `transcription_v16.txt` were kept byte-for-byte untouched. Status remains honestly `not read` / `decoded, not read` (no self-graded `reading_review`).

## 1. Grille Verification (`verify_grille.py`, `lang.lm` `pl-modern` order-4 unspaced)
- **Geometry:** `counts=[100, 100, 100, 100]`, `hadj=0`, `vadj=0`, `c4_cells=400/400`, `strict_C4_CCW=True` (chronological order `3 -> 0 -> 2 -> 1`).
- **Scores:** unedited `v16=-2.71885`, restored `v26d=-2.54266`, audited `v27=-2.54958`, `blind4=-2.79973` (first-pass `#4937`, `#4939`, `#4679`, `#4681`).
- **Matched controls (`N=500`, seed `20261221`):**
  - `random_C4_CCW` on `v16`: `mean=-2.95731`, `sd=0.01681`, `max=-2.89753`, `z=+14.18`, `ge=0/500`.
  - `random_C4_CCW` on `blind4`: `mean=-3.13966`, `sd=0.02008`, `max=-3.07350`, `z=+16.93`, `ge=0/500`.
  - `within_row_perm` on `v16`: `mean=-2.95770`, `sd=0.01625`, `max=-2.90678`, `z=+14.70`, `ge=0/500`.
  - `within_row_perm` on `blind4`: `mean=-3.13561`, `sd=0.01864`, `max=-3.07513`, `z=+18.02`, `ge=0/500`.
- **Single-orbit perturbation audit (`100` orbits × `3` alternate rotations = `300` tests):** `0/300` improve both unedited `v16` and `blind4`.
- **Non-C4 single-cell defect audit (`400` cells × `3` alternate passes = `1,200` tests):** `26/1200` show tiny dual-positive deltas (`+0.00022` to `+0.00568`) under `pl-modern o4 ns`. Direct inspection of the top cells confirms they are orthographic/abbreviation artifacts of modern Polish scoring, not stencil defects: `R06c12` holds `4938_p1:Jzbie` (*w Izbie*, archaic `jzb`), `4938_p2:bie`, `4980_p1:był`, `4980_p2:cho`, `4980_p4:a`; `R16c09` holds `4938_p1:mo`, `4980_p1:zał`, `4980_p2:też`, `4980_p4:brać`; `R14c02` holds `4938_p1:JW`, `4980_p1:nie`, `4980_p2:ska,`, `4980_p4:lira`.

## 2. Complete Audit of All 16 `[?]` Spans on `#4938` (`16` → `9` remaining)
All 19 departures from the preserved `transcription_v26d.txt` (`9` on `#4938`, `10` on `#4980`) are applied in `transcription_v27.txt` and logged in `cell_changes_v26d_to_v27.tsv`.

| # | Page | Prior Reading (`v26d`) | Cells `(R, c, pass)` | Ink Observation | Resolution |
|---|---|---|---|---|---|
| Q01 | `4938_p1` | `[?resp.onnie]` | `(9,9,3) resp.`, `(9,13,3) on`, `(9,17,3) nie` | Clear `resp.`, `on`, `nie`; does not form one secure word without forcing | Remains `[?]` |
| Q02 | `4938_p1` | `[?Gato]` | `(15,18,0) Ga`, `(15,20,0) to` | Looped capital `G`/`S` + `a`, clear `t-o` (straight crossbar, not `ł`) | Remains `[?]` |
| Q03 | `4938_p1` | `[?nienieszą]` | `(17,15,0) nie`, `(17,18,0) nie`, `(17,20,0) szą` | `na`/`nie` (no dot on first cell), dotted `nie`, nasal `szą` | Remains `[?]` |
| Q04 | `4938_p1` | `[?nanych]` | `(18,16,0) na`, `(18,19,0) nych→szych` | Clear `n-a` + descending long-`s` + `z-y-c-h` | **Resolved → `naszych`** |
| Q05 | `4938_p1` | `[?tem]` | `(5,1,2) tem→teraz` | `ter` matches `R07c10 tero`; `az` matches `R08c03 zaraz` | **Resolved → `teraz`** |
| Q06 | `4938_p1` | `[?wieić]` | `(7,2,1) wie`, `(7,4,1) ić` | Verbatim `wie` + dotted `i` + acute `ć` (likely scribal `wyiść`/`wieźć`) | Remains `[?]` |
| Q07 | `4938_p1` | `[?btdprępiędzeybybomogłwłynie,]` | `(10,2..11,8,1)` (9 cells) | `R10c04` reads `ypot`/`ymot` (not `prę`); `R10c02` `btd`/`6td`, `R11c05` `usty`/`wły` ambiguous | Remains `[?]` |
| Q08 | `4938_p1` | `[?ieszonnienieKamienieterotys.Kursteby]` | `(13,4..14,18,1)` (13 cells) | First 10 cells unclear (`R13c17` `na`/`nia`, `R13c19` `mia`, `R14c03` `ten`/`ter`); **`R14c13 Bar`**, **`R14c15 dzo`** match `4980_p1 R20c14 Bar` and `4938_p1 R20c06 dzo` identically | **Partial → `[?ieszonnienieKamienieterotys.] Bardzo by`** |
| Q09 | `4938_p1` | `[?kratrawi]` | `(16,10,1) kra`, `(16,13,1) tra→jo`, `(16,15,1) wi` | Slanted dotted `j` + `o` (not `tra`) | **Resolved → `krajowi`** |
| Q10 | `4938_p1` | `[?Konbylis]` | `(18,1,1) Kon`, `(18,5,1) bylis` | `Kon` clear; second cell ambiguous (`sylia`/`bylis`) | Remains `[?]` |
| Q11 | `4938_p1` | `[?nieali]` | `(18,10,1) nie`, `(18,13,1) ali` | Clear dotted `nie` + clear `ali`; do not force *Konsyliarze* | Remains `[?]` |
| Q12 | `4938_p2` | `[?jakowys]` | `(4,9,0) jako`, `(4,12,0) wys` | Clear standard 18th-c. Polish `jakowys` ("a certain") | **Resolved → `jakowys`** |
| Q13 | `4938_p2` | `[?konnądowane,]` | `(7,20..8,9,0)` (`R08c02 ną→klu`) | Tall looped `k` + tall `l` + `u` (not `ną`) | **Resolved → `konkludowane,`** |
| Q14 | `4938_p2` | `[?w]` | `(8,17,0) w` | Ink clearly `w`; kept `[?]` for redundant syntax (`w partykularnie`) | Remains `[?]` |
| Q15 | `4938_p2` | `[?żenoż]` | `(4,2,2) że→na`, `(4,8,2) noż→nogę` | `R04c02` clear `n-a`; `R04c08` `n-o-g-ę` with prominent ogonek (`g` top bowl flattened; noted in doubts) | **Resolved → `na nogę`** |
| Q16 | `4938_p2` | `[?àtemu]` | `(6,1,1) à`, `(6,3,1) temu` | Clear grave-accented `à` + `temu` ("and therefore") | **Resolved → `à temu`** |

- **Post-fit audit catch on `#4938`:** `4938_p1_R14_c12` (Pass 0) was overwritten `Zyw -> tys.` in Stage 25–26g. On `4938_10.jpg` it is visually identical to Piasecki's `z JW.` monogram at `4980_p1_R03_c14`. Reverted to `zJW`, restoring `gdyż tylko 4. z JW wielunskim rachuią,` ("only 4 with His Excellency Wieluński").

## 3. `#4980` Visual Audit (`86` → `76` remaining `[?]` spans + `R04` check)
- **`4980_p3 R04` confirmed visually on `4980_4.jpg`:** `R04c17 tor` (`senatorskiey`), `R04c18 kon`, `R05c06 fi`, `R05c11 cya,` (`konfidencya,`), and `R05c15 sessyi` all match the ink.
- **10 clean `[?]` clears on `#4980`:** `4980_p1_R03_c14` (`zpo:→zJW:`), `4980_p1_R06_c06` (`po:→JW:`), `4980_p2_R05_c16` (`Chod→Cheł`, *Chełmski Suchodolski*), `4980_p2_R10_c05` (`sa→ia`, *iachać*), `4980_p2_R19_c13` (`sa→do`) + `4980_p2_R19_c19` (`zą→zu`, *do obozu*), `4980_p2_R20_c01` (`gło→JW`), `4980_p4_R03_c12` (`to→ta`, *takich*), `4980_p4_R10_c08` (`ma→inn`, *innych*; compressed final minim noted in doubts), `4980_p4_R17_c16` (`Na→Xcia`, identical to `4980_p4_R06_c04 Xcia`).

## 4. Before / After Metrics (`docs/_replay.py` self-decode alignment)
- `#4938`: `286/310 (92.26%)` → **`298/315 (94.60%)`**; `[?]` spans `16` → **`9`**; all `[...]` `29` → **`22`**; `0` unmarked, `0` dropped.
- `#4980`: `561/661 (84.87%)` → **`572/662 (86.40%)`**; `[?]` spans `86` → **`76`**; all `[...]` `110` → **`100`**; `0` unmarked, `0` dropped.
- Original pair combined (`#4980 + #4938`): `847/971 (87.2%)` → **`870/977 (89.05%)`**.
- Full 6-document `replay.json`: `1548/1868 (82.9%)` → **`1571/1874 (83.8%)`** words (`2952/4062 (72.7%)` → **`2987/4062 (73.5%)`** units); `0.0%` unmarked, `0` dropped.
- `docs/_check_reading.py` remains low (`pl-1790.txt` lexicon built with `LEX_MIN_COUNT = 3` lacks standard 1771 Polish vocabulary, as documented in `NOTES.md`); both letters remain honestly `not read` / `decoded, not read`.
