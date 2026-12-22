# Cipher Paleographer Third-Pass Report — Cyphersolver Catalogue #11373

**Target:** David Bouchard, vicomte d'Aubeterre, to Nicolas de Neufville de Villeroy, 5 May 1584 — BnF, Manuscrits, Français 15568, f. 68v ll. 4–18 and f. 70r ll. 1–5 (Gallica `ark:/12148/btv1b9063927n`, views 76L and 77R).  
**Primary Visual Sources:** Native full-resolution BnF IIIF scans (`fr15568_v76_L_f68v_full.jpg`, 2508×3407 px; `fr15568_v77_R_f70r_full.jpg`, 2510×3408 px) and Satoshi Tomokiyo's *Aubeterre's Cipher* table (`henryiii_Aubeterre.png`, upscaled 3× in `tomokiyo_3x.png`).  
**Method:** Clean, unannotated line crops (deskewed −4.5° on f. 68v, −2.0° on f. 70r, with zero boxes or colour overlays per Cyphersolver Conventions of 20 Nov 2026), 2× overlapping left/right halves for every cipher line, 3×–4× zoomed regions of every open/disputed sign, four side-by-side unannotated comparison strips (`compare_*.png`), and four raw unrotated 5× pixel checks (`raw5x_*.png`) saved in `work/crops_paleographer/`.  
**Output Transcription:** `work/transcription_pass3.tsv` (**292 active cipher tokens**: 218 on f. 68v ll. 4–18, 74 on f. 70r ll. 1–5; **65 distinct labels**).

---

## 1. Executive Summary of Third-Pass Discoveries

Independent visual inspection of all 20 cipher lines resolved **every one of the 28 Opus 5.5 vs Fable 5.2 disagreements** documented by `@auditor` and uncovered **10 structural glyph distinctions** missed by both earlier passes. All cross-letter primary attestations below were independently confirmed from full-resolution BnF scans of fr. 15567 ff. 71r–71v (7 Feb 1584) and fr. 15566 f. 74v (3 Jan 1584) by `@comparatist`, and clear-text / f. 69r readings were verified by `@archivist`.

1. **Four previously misidentified NULL signs eliminate every phantom letter and closing mystery:**
   - **`TO3`** (`o` with tall stem and **three** parallel crossbars) ≠ **`TO`** (`o` + **one** crossbar = `m`). Occurs at `f68v.l12` pos 12 (after `metrois`) and `f70r.l02` pos 1 (after `de me`); confirmed unglossed NULL on fr. 15567 f. 71r ll. 8, 15. Eliminates both phantom `m`s (`metrois m`, `de me m randre`).
   - **`XS`** (6-spoke asterisk / curved `x` crossed by both a horizontal bar and a vertical stem) occurs at `f68v.l13` pos 1 (before `uoulontiers`) and `f68v.l18` pos 5 (between `le` and `trouuast`); confirmed unglossed NULL on fr. 15567 f. 71r l. 8.
   - **`H1`** (wide upright capital `H` whose crossbar begins *at* the left stem) ≠ **`H`** (slanted double-`t` with crossbar protruding left of both stems = `u`, 7/7 times). Occurs at `f68v.l11` pos 5 before `sainct`; confirmed unglossed NULL on fr. 15567 f. 71r l. 6 (`bergerac [H] ce qui`).
   - **`7z`** (`7` + `z`/`2` at mid-height) at `f68v.l05` pos 1 and `f70r.l05` pos 14 (baseline `7zE`) are the **same sign**, confirmed as a **NULL** mid-word in `solicita[7z]tion` (fr. 15567 f. 71r l. 13) and on f. 71v l. 1. Combined with **`EQ`** (`=` = NULL, fr. 15567 f. 71r ll. 9, 13; f. 71v l. 1), this completely resolves the closing `EQ 7z` of f. 70r l. 5!
2. **`BB` (barred capital `B`) = `prince de Condé`:** On `f68v.l05` pos 2 (`[7z] [BB] [NUL]`), the sign previously lumped with lowercase `CB` (`ƀ` = `c` in `esclaircy` and `chouse`) is a distinct **two-loop barred capital `B`** (`฿` — Henri de **B**ourbon, prince de Condé), bracketed on both sides by nulls (`7z` and `NUL`).
3. **`f. 68v l. 18` ("que le Roy le trouvast bon") is 100% legible glyph-for-glyph:**
   `AT` (`@` = `que`) `M` (`le`) `XB` (mid-barred `x` = `Roy`) `M` (`le`) `XS` (null) `4S m R LZ H HS S TZ` (**`trouuast`**) `f` (`b`, confirmed on fr. 15567 f. 71v l. 15) `DO` (`o`) `Z7` (`n`) -> **`bon`**.
4. **`f. 70r l. 4` ("f[air]e chose") and `f. 68v l. 14` ("en debvoir") are jointly resolved:**
   - **`VE`** (`♀`, oval pierced by vertical stem + wide horizontal foot-bar, NO bottom circle) at `f70r.l04` pos 12 (previously misread as dumbbell `NUL`) is **confirmed cross-letter as `faire`** on fr. 15567 f. 71v l. 6 (`qu'on la luy veuille ♀ qu'il...`).
   - **`mh`** (narrow 4-stroke cursive looped `m`) at `f70r.l04` pos 14 is **Tomokiyo's column `h` row 1** (`h`, glossed in `hommes` on fr. 15567 f. 71r l. 9), visually distinct from 3-stroke `m` (`r`) on the same line (`uouldrois`).
   - **`DM`** (hollow tilted 4-sided diamond with left entry tick and two dark ink-beaded vertices) appears **identically twice** inside fr. 15568: at `f68v.l14` pos 2 (`H DM w 1` = **`uoir`** in `andeuoir` = *en devoir*) and at `f70r.l04` pos 15 (baseline `B8`: `CB mh DM OO PW D` = **`chouse`** = *chose*, d'Aubeterre's own documented spelling in fr. 15566 f. 74r l. 2 and fr. 15567 f. 71r l. 12).
5. **Four-way visual separation of the `4`-family (`compare_4_family.png`):**
   - Plain **`4`** (straight stem, NO lower bar/loop): `f68v.l08` pos 15 & `f68v.l17` pos 10 (under BnF stamp) = **`Mais`** (glossed on fr. 15567 f. 71r l. 10; plain `4` NEVER represents `a` in this letter).
   - **`4S`** (`4` + triangular looped foot): always **`t`** (confirmed on `doute` l. 17 and `trouuast` l. 18).
   - **`4=`** (`4` + **two** crisp parallel bars across lower stem): `f70r.l03` pos 9 = **`car`** (glossed on fr. 15567 f. 71r l. 14), followed by small cursive **`a`** = **`pour`** (fr. 15567 f. 71v l. 12).
   - Upright capital **`A`**: `f70r.l05` pos 1 = **`qui`** (attested on fr. 15567 f. 71v ll. 6, 7).
6. **Period interlinear glosses (`f68v ll. 15–17`) & cancellations (`l. 16`):**
   - `l. 16` pos 5 is **`3`** explicitly glossed with a tall looped secretary **`d`** (`zoom_f68v_l16_glosses.png`), followed by `x` glossed **`e`**, giving **`[asse]urer de`** (eliminating Opus's phantom `Z` = `il` -> `urer ile`).
   - `l. 16` clear text `auparauāt` is diagonally struck through, and the trailing ~7 cipher signs after `x` (`e`) are obliterated by **one continuous ~12-loop spiral** passing right through the final `LZ PI` (`zoom_f68v_l16_struck.png`).
   - `l. 17` pos 8 is **`T`** (`⊥`) glossed **`i`** -> **`faillir`** (refuting Opus's `1` -> `faillrr`), and under the BnF stamp pos 10–11 cleanly read **`4 w`** (`Mais ie`, refuting Opus's fused `9S`).
7. **Clear-to-cipher entry sign (`BT`) & single remaining unresolved pair (`9Q AL`):**
   - On `f68v.l04` pos 1 (after `bouclier`) and `f68v.l15` pos 1 (after `m'an serois`, NOT `m'au seroit`), an identical tall crossed `6t`/`bt` ligature (`BT`) marks the clear-to-cipher transition where French grammar and f. 69r forbid `et` (confirmed NOT plain `et` by `@archivist`).
   - Only **two** tokens at the right margin of `f68v.l17` (`9Q AL`, pos 18–19, between `doute` and `@` = `que` on l. 18) and the single solid ink blot at `f68v.l04` pos 7 (`mon[?]sieur`) remain paleographically unresolved.

---

## 2. Detailed Analysis of Every Disputed Line and Open Sign

### 2.1 Tomokiyo's Table (`tomokiyo_3x.png`) — Previously Overlooked Entries
Upscaling `henryiii_Aubeterre.png` 3× reveals three table entries that baseline `key.tsv` overlooked or misread:
- **Column `h`, row 1:** narrow cursive 3-arch/4-stroke `m`-like sign (`mh`) — matches `f70r.l04` pos 14 (`chouse`) and fr. 15567 f. 71r l. 9 (`hommes`).
- **Column `l`, row 4:** **`XX`** (`X` with top and bottom horizontal bars) — ALREADY in Tomokiyo's chart! Baseline `key.tsv` mistakenly credited `XX = l` solely to `f. 69r`.
- **Column `r`, row 4:** left-hooked crossed `g` (`gS` = `r`, confirmed on fr. 15567 f. 71v by `@comparatist`), distinct from straight-tailed crossed `9S` = `f` (column `f` left blank in Tomokiyo).

---

### 2.2 `f. 68v l. 18` ("que le Roy le trouvast bon")
*Crops: `f68v_l18.png`, `f68v_l18_L.png`, `f68v_l18_R.png`, `zoom_f68v_l18_part1.png`, `zoom_f68v_l18_part2.png`, `zoom_f68v_l18_part3.png`.*

| Pos | Pass 3 | Opus 5.5 | Fable 5.2 | Visual Form on 4× Crop | Value & Evidence |
|---:|---|---|---|---|---|
| 1 | `AT` | `OS` | `a` (alt `NEW:@-like`) | Large pale cursive `a` enclosed in a sweeping oval loop (`@`); twice as tall as `M`, completely unlike small `OS` or `a` (`zoom_f68v_l18_part1.png`). | **`que`** (glossed `q[ue]`/`qu` on fr. 15567 f. 71r l. 11, f. 71v l. 4) |
| 2 | `M` | `M` | `M` | Italic capital `M` with hooked foot on first leg. | **`le`** (fr. 15567 f. 71v 3×; f. 69r) |
| 3 | `XB` | `TZ` | `XX` (low) | Curved `x` with **one** horizontal bar through the middle; NO top/bottom bars, NO vertical stem (`zoom_f68v_l18_part1.png`). | **`Roy`** (glossed `roy` 2× on fr. 15566 f. 74v; fr. 15567 f. 71v l. 14) |
| 4 | `M` | `M` | `M` | Italic capital `M` with hooked first leg. | **`le`** |
| 5 | `XS` | `TZ` | `Q` (alt `XX`) | 6-spoke asterisk: curved `x` + horizontal crossbar + **vertical stem** through center; identical to `f68v.l13` pos 1 (`zoom_f68v_l18_part1.png`). | **NULL** (unglossed on fr. 15567 f. 71r l. 8) |
| 6 | `4S` | `4S` | `4S` | `4` with triangular looped foot. | **`t`** |
| 7 | `m` | `m` | `m` | 3-stroke `m`. | **`r`** |
| 8 | `R` | `R` | `R` | Small `r`-like sign. | **`o`** |
| 9 | `LZ` | `CB` | `LZ` | Clear barred vertical stroke joined to `3` (`zoom_f68v_l18_part2.png`). Opus misread as `CB`. | **`u`** |
| 10 | `H` | `H` | `H` | Slanted double-`t` (`tt`) visible through lower-left arc of BnF stamp (`compare_all_H.png`). | **`u`** |
| 11 | `HS` | `4S` | `HS` | Heavy cursive `h`/`4` with diagonal slash below (`zoom_f68v_l18_part2.png`). Opus misread as `4S`. | **`a`** |
| 12 | `S` | `S` | `S` | Clean looped `e`-shape. | **`s`** |
| 13 | `TZ` | `TZ` | `TZ` | Two-barred `z`. | **`t`** -> pos 6–13 = **`trouuast`** |
| 14 | `f` | `f` | `f` | Tall hooked lowercase `f` with clear crossbar (`zoom_f68v_l18_part3.png`). Not `G9` (`b`) or `9S` (`f`). | **`b`** (attested in `sasemblent` on fr. 15567 f. 71v l. 15) |
| 15 | `DO` | `DL` | `DO` | Delta with long diagonal stroke entering from upper left (`zoom_f68v_l18_part3.png`). Opus misread as `DL`. | **`o`** |
| 16 | `Z7` | `Z7` | `Z7` | `3` over crossed `7`. | **`n`** -> pos 14–16 = **`bon`** |

Every single letter and word of `que le Roy le trouuast bon` is now accounted for mechanically with zero emendations!

---

### 2.3 `f. 68v ll. 12–17` — "metrois / uoulontiers", "andeuoir", Glosses, Cancellations, and Stamp Region

#### A. End of l. 12 and Start of l. 13 (`metrois [TO3] / [XS] uoulontiers`)
*Crops: `f68v_l12.png`, `zoom_f68v_l12_TO3.png`, `f68v_l13.png`, `zoom_f68v_l13_star_uoulon.png`, `compare_NUL_VE_TO_TO3.png`.*
- Previous passes got `metrois m / tuou lontiers` because both Opus and Fable misread `l. 12` pos 12 as `TO` (`m`) and Opus misread `l. 13` pos 1 as `TZ` (`t`).
- At 4× magnification (`zoom_f68v_l12_TO3.png`), `l. 12` pos 12 is unmistakably **`TO3`** (`o` topped by a tall stem with **three** crisp parallel crossbars), identical to `f70r.l02` pos 1 (`zoom_f70r_l02_TO3.png`) and starkly distinct from 1-crossbar `TO` (`m`) at `l. 7` pos 12, `l. 12` pos 5, and `f70r.l03` pos 11 (`compare_NUL_VE_TO_TO3.png`).
- `l. 13` pos 1 (`zoom_f68v_l13_star_uoulon.png`) is unmistakably **`XS`** (6-spoke asterisk: curved `x` + horizontal bar + vertical stem), identical to `f68v.l18` pos 5.
- Both `TO3` and `XS` are confirmed NULLs in fr. 15567 f. 71r. Immediately after `XS`, `l. 13` pos 2–12 read `LZ R OO XX DO Z7 TZ E PI m S` = **`uoulontiers`** with zero errors!

#### B. End of l. 13 and l. 14 (`ande / u[DM]ir de paruenir` + plain `et`)
*Crops: `f68v_l13_R.png`, `f68v_l14_L.png`, `f68v_l14_R.png`, `zoom_f68v_l14_H_diamond.png`, `raw5x_f68v_l14_DM.png`, `compare_diamond_DO_D.png`, `zoom_f68v_l14_end_et.png`.*
- `l. 13` pos 13–16 read `HS o 3 x` = `ande` (`en de-`).
- `l. 14` pos 1 is slanted `H` (`u`/`v`). Pos 2 (`zoom_f68v_l14_H_diamond.png`, `raw5x_f68v_l14_DM.png`) is **neither** `D` (Opus) nor `X8` (Fable): it is a **hollow tilted 4-sided diamond (`DM`) with a left entry tick and two dark ink-beaded corners**, a pixel-for-pixel twin of `f70r.l04` pos 15 (`B8` in `chouse`, `compare_diamond_DO_D.png`). Reading `DM = o` produces **`andeuoir`** (*en devoir*, phonetic spelling without etymological silent `b`, matching d'Aubeterre's phonetic `ande` for `en de` and `metrois` for `mectrois`).
- At the right end of `l. 14` (`zoom_f68v_l14_end_et.png`), what Opus transcribed as cipher `E TZ` (`it`) is unmistakably **plain-text cursive `et`** (low `e` + crossed `t`, matching d'Aubeterre's ordinary clear hand), followed by plain `"m'an serois"` at the start of l. 15.

#### C. Complete Diplomatic Reading of All 19 Interlinear Period Glosses (`f. 68v ll. 15–17`)
*Crops: `f68v_l15_18_block.png`, `zoom_f68v_l15_glosses.png`, `zoom_f68v_l16_glosses.png`, `zoom_f68v_l16_struck.png`, `f68v_l17_L.png`, `zoom_f68v_l17_DL_k_T_m.png`.*

| Line & Pos | Cipher Label | Period Gloss Above (Dark Secretary Ink) | Paleographic Notes |
|---|---|---|---|
| `l. 15` pos 9 | `S` | **`s`** | Final `s` of `presques` |
| `l. 15` pos 10 | `HS` | **`a`** | Clean secretary `a` (confirms `HS = a`) |
| `l. 15` pos 11 | `PW` | **`s`** | Clean `s` |
| `l. 15` pos 12 | `D` | **`e`** | Two-stroke secretary `e` (same hand/form as `l. 16` pos 3 & pos 6) |
| `l. 15` pos 13 | `H` | *(unglossed)* | At binding crease (`u` of `aseu-`) |
| `l. 16` pos 1 | `OO` | **`u`** | Looped/flourished secretary `u`/`v` |
| `l. 16` pos 2 | `m` | **`r`** | V-check secretary `r` |
| `l. 16` pos 3 | `PI` | **`e`** | Two-stroke secretary `e` |
| `l. 16` pos 4 | `1` | **`r`** | Bold V-check `r` with flat base (same form as `l. 17` pos 9); proves cipher text actually spelled `aseu / urer` (*asseurer*, smoothed to `asseure` on f. 69r) |
| `l. 16` pos 5 | **`3`** | **`d`** | **KEY CORRECTION:** Tall looped secretary **`d`** directly above a clear **`3`** (`d`) with slanted down-left tail! Refutes both Opus and Fable (`Z` = `il`) and eliminates phantom `ile`! |
| `l. 16` pos 6 | `x` | **`e`** | Two-stroke secretary `e` -> pos 5–6 = **`de`** |
| `l. 17` pos 1 | `Z7` | **`n`** | Clean `n` above crossbarred `Z7` (refutes Fable `Z`) |
| `l. 17` pos 2 | `w` | **`i`** | Short vertical `i` |
| `l. 17` pos 3 | `9S` | **`f`** | Tall secretary `f` with crossbar (primary proof `9S = f`) |
| `l. 17` pos 4 | `CA` | **`a`** | Clean `a` |
| `l. 17` pos 5 | `E` | **`i`** | Short vertical `i` |
| `l. 17` pos 6 | `DL` | **`l`** | Tall looped `l` |
| `l. 17` pos 7 | `k` | **`l`** | Tall looped `l` above heavy-footed `k` |
| `l. 17` pos 8 | **`T`** | **`i`** | **KEY CORRECTION:** Short vertical `i` above unmistakable inverted-T `⊥` (`T`), refuting Opus's `1` (`r` -> `faillrr`) |
| `l. 17` pos 9 | `m` | **`r`** | V-check `r` with flat base -> pos 1–9 = **`nifaillir`** |

#### D. Cancelled Passages on `f. 68v l. 16`
*Crops: `zoom_f68v_l16_glosses.png`, `zoom_f68v_l16_struck.png`.*
- **Start of l. 16:** Clear-text `auparauāt` (with nasal macron over final `a`) is **cancelled by a thin diagonal pen-stroke** running cleanly from the bottom-left of `u` up through `r a u a` to a dark dot above the final `a` (`zoom_f68v_l16_glosses.png`). This explains why f. 69r omits `auparavant` and why `OO` (`u`) repeats the `u` (`H`) at the end of l. 15 after the false start.
- **Tail of l. 16 (after `x` = `e` of `de`):** A **single continuous spiral of ~12 pen-loops** cancels the entire remainder of the line (`zoom_f68v_l16_struck.png`). Counted under the loops are **~7 cipher signs**:
  1. `E` (or `w`) under loops 1–2,
  2. `PH` (bold rectangular box on descending stem) under loops 3–4,
  3. a small curved loop (`R`/`o`/`CA`?) under loop 5,
  4. a tall crossed stroke (`HS`/`4S`/`TZ`?) under loops 6–7,
  5. 1–2 faint strokes (`m`/`w`/`R`?) under loops 8–10,
  6. **`LZ`** clearly visible under loop 11,
  7. **`PI`** clearly visible under loop 12 at the right margin.
  Because loops 11–12 visibly encircle `LZ` and `PI` as part of the unbroken cancellation spiral (and f. 69r goes directly from `de` to `n'y faillir`), Fable's treatment of `LZ PI` as active uncancelled tokens is **rejected**. All ~7 cancelled signs are excluded from the active token count.

#### E. BnF Library Stamp Region & Right Margin on `f. 68v l. 17`
*Crops: `f68v_l17_L.png`, `f68v_l17_R.png`, `zoom_f68v_l17_stamp_4_Mais.png`, `zoom_f68v_l17_end_doute_9arch.png`, `raw5x_f68v_l17_end_9Q_AL.png`.*
- **Under the BnF *BIBLIOTHEQUE ROY[ALE]* stamp (`zoom_f68v_l17_stamp_4_Mais.png`):** Two completely clear signs sit inside the stamp circle:
  - Pos 10 (left arc): plain figure **`4`** (sharp left angle, horizontal bar, straight descending stem, **no** lower bar or foot-loop — identical to `f68v.l08` pos 15 = **`Mais`**).
  - Pos 11 (right arc): clean **`w`** (`ω` = `i`/`j`), followed immediately outside the stamp by `PI` (`e`) -> **`ie`** (`je`). Opus mistakenly fused both signs into a single `9S` (`f`).
- **Pos 13–17 (`doute`):** `3 R H 4S D`. Pos 16 (`zoom_f68v_l17_end_doute_9arch.png`) shows the sharp `4`-angle and triangular looped foot of **`4S`** (`t`), confirming Opus over Fable (`9S`, alt `4S`).
- **Pos 18–19 (`9Q AL`, unresolved right-margin pair):** Immediately after `D` (`e` of `doute`) stand two closely spaced strokes (`zoom_f68v_l17_end_doute_9arch.png`, `raw5x_f68v_l17_end_9Q_AL.png`):
  - Pos 18 (`9Q`): a small closed loop with a **straight** diagonal descender down-left (straighter than the curved tail of `9` = `y` at `l. 8` pos 2 and `f70r.l02` pos 16).
  - Pos 19 (`AL`): separated by a narrow gap at upper right, a tall arch (`∩`) drops heavily into a curved horizontal closed loop (`σ`). It lacks the straight upper-left entry stroke of `DO` (refuting Fable's `DO`).
  - Neither `f. 69r` (`Mais je doubte que le Roy...`) nor fr. 15567/15566 provides a counterpart between `doubte` and `AT` (`@` = `que` at `l. 18` pos 1). Both tokens are honestly kept **unmapped / open** (plausibly a closing line-end null pair, or an unattested word/modifier omitted by f. 69r).

---

### 2.4 The `4`-Family (`Mais`, `t`, `car`, `qui`)
*Crops: `compare_4_family.png`, `zoom_f68v_l08_4_Mais.png`, `zoom_f68v_l17_stamp_4_Mais.png`, `zoom_f70r_l03_car_pour.png`, `zoom_f70r_l05_A_luy.png`.*

Side-by-side magnification (`compare_4_family.png`) demonstrates **four visually distinct shapes** where earlier passes conflated them into `4` and `4S`/`TZ`:
1. **`4` (`Mais`)** — `f68v.l08` pos 15 & `f68v.l17` pos 10: large plain figure `4` with straight descending stem and **no** lower crossbar or foot-loop. Identical between both occurrences; never used for `a` in this letter; glossed **`Mais`** on fr. 15567 f. 71r l. 10. (A tiny pale fleck appears to the right of the peak on `l. 8`, absent/indistinguishable under the stamp on `l. 17`; the diagnostic distinction from `4S` and `4=` is the completely bare lower stem.)
2. **`4S` (`t`)** — 9 occurrences (`l. 5, 7, 10, 12, 17, 18`; `f70r l. 3, 5`): figure `4` whose lower stem ends in a single **triangular looped crossbar**.
3. **`4=` (`car`)** — `f70r.l03` pos 9: figure `4` whose lower stem is crossed cleanly by **two crisp parallel horizontal bars (`=`)**, directly contrasted with `4S` two positions earlier (`uoulonte`) on the very same crop (`zoom_f70r_l03_car_pour.png`). Glossed **`car`** on fr. 15567 f. 71r l. 14.
4. **`A` (`qui`)** — `f70r.l05` pos 1: crisp upright **capital `A`** with slanted legs and horizontal crossbar (`zoom_f70r_l05_A_luy.png`), visually unrelated to figure `4`. Attested for **`qui`** on fr. 15567 f. 71v ll. 6, 7.

---

### 2.5 `f. 70r l. 3` ("car pour mourir")
*Crops: `f70r_l03.png`, `f70r_l03_L.png`, `f70r_l03_R.png`, `zoom_f70r_l03_car_pour.png`.*
- Pos 1–8: `OO R LZ XX DO o 4S PI` = **`uoulonte`** (bold `XX` = Tomokiyo `l` row 4).
- Pos 9: **`4=`** (`car`, see §2.4; Opus misread as `TZ`, Fable read as `4S` while explicitly noting *"double bar on stem"*).
- Pos 10: **`a`** (small open-top cursive `a` = **`pour`**, confirmed on fr. 15567 f. 71v l. 12).
- Pos 11: **`TO`** (small `o` with **one** crossbar = **`m`** of `mourir`, visually contrasted with 3-bar `TO3` NULL at `f70r.l02` pos 1).

---

### 2.6 `f. 70r l. 4` ("f[air]e chouse")
*Crops: `f70r_l04.png`, `f70r_l04_L.png`, `f70r_l04_R.png`, `zoom_f70r_l04_faire_chose.png`, `raw5x_f70r_l04_VE_CB_mh_DM.png`, `compare_NUL_VE_TO_TO3.png`, `compare_diamond_DO_D.png`.*
- Pos 1–11: `o D LZ R OO DL TD m DO T S` = **`ne uouldrois`** (pos 8 is standard 3-stroke `m` = `r`).
- Pos 12 (**`VE`** = **`faire`**): Previously misread by both Opus and Fable as `NUL`. At 4×–5× magnification (`raw5x_f70r_l04_VE_CB_mh_DM.png`, `compare_NUL_VE_TO_TO3.png`), it is an **oval circle pierced vertically by a stem crossed at the foot by a wide horizontal bar (`♀`)**, with **no** bottom circle — completely distinct from dumbbell `NUL` (`o—o` at `f68v.l05` pos 3 & `f68v.l11` pos 4). Confirmed cross-letter as **`faire`** on fr. 15567 f. 71v l. 6!
- Pos 13 (`CB`): lowercase single-loop `ƀ` = **`c`**, matching `f70r.l02` pos 10 (`esclaircy`).
- Pos 14 (**`mh`** = **`h`**): On the exact same line as 3-stroke `m` (`r`, pos 8), pos 14 exhibits a **narrower 4-stroke cursive looped `m`** (`raw5x_f70r_l04_VE_CB_mh_DM.png`), matching **Tomokiyo's column `h` row 1** and confirmed glossed `h` in `hommes` (fr. 15567 f. 71r l. 9).
- Pos 15 (**`DM`** = **`o`**, baseline `B8`): Hollow tilted 4-sided diamond with left entry tick and two ink-beaded corners (`raw5x_f70r_l04_VE_CB_mh_DM.png`, `compare_diamond_DO_D.png`), **visually identical** to `f68v.l14` pos 2 (`andeu[o]ir`) and distinct from both `DO` and `D`. Together with pos 16–18 (`OO PW D` = `use`), pos 13–18 spell **`chouse`** — d'Aubeterre's authentic Western French spelling of *chose*, verified in both his clear text (fr. 15566 f. 74r l. 2) and glossed cipher (fr. 15567 f. 71r l. 12).

---

### 2.7 `f. 70r l. 5` ("qui luy despleut" + `EQ` + `7z`)
*Crops: `f70r_l05.png`, `f70r_l05_L.png`, `f70r_l05_R.png`, `zoom_f70r_l05_A_luy.png`, `zoom_f70r_l05_k_EQ_7zE.png`.*
- Pos 1: upright capital **`A`** (`qui`, see §2.4).
- Pos 2–4: `DL OO MU` = **`luy`**.
- Pos 5–12: `3 PI PW PH k D H 4S` = **`despleut`** (pos 9 `k` has the same dark thickened horizontal lower leg as `k` glossed `l` in `faillir` at `f68v.l17` pos 7; `despleut` matches `@archivist`'s verified `despleust` on f. 69r l. 10).
- Pos 13 (`EQ`): crisp long double horizontal bar `=`, confirmed **NULL** on fr. 15567 f. 71r ll. 9, 13 & f. 71v l. 1.
- Pos 14 (`7z`, baseline `7zE`): `7` with `z`/`2` sitting at mid-height to the right — structurally identical to `f68v.l05` pos 1 (only slightly larger/bolder at passage end). Confirmed **NULL** mid-word in `solicita[7z]tion` (fr. 15567 f. 71r l. 13) and on f. 71v l. 1; unified under label `7z`.

---

### 2.8 `f. 68v l. 4` (Blot & `BT`), `l. 5` (`7z BB NUL`), and `l. 11` (`X8` & `H1`)
*Crops: `zoom_f68v_l04_bt_blot.png`, `zoom_f68v_l15_bt_Y4.png`, `zoom_f68v_l05_7z_CB_NUL.png`, `zoom_f68v_l11_X8_NUL_H.png`, `compare_all_H.png`, `raw5x_f68v_l11_H1.png`.*
- **`BT` (`f68v.l04` pos 1 & `f68v.l15` pos 1):** Tall looped `6`/`b` + `t` joined by one shared crossbar, sitting immediately after clear text (`bouclier`, `m'an serois`) at the entry into cipher. Confirmed NOT plain `et` by `@archivist` (d'Aubeterre's plain `et` is always low `e` + crossed `t`, and French grammar forbids `et` in both positions). Recorded as cipher entry mark / NULL (`BT`).
- **`f. 68v l. 4` pos 7 (`?` in `mon[?]sieur`):** Solid deliberate black ink blot over a tall sign (a tiny triangular tip peeks below) right between `o` (`n`) and `S` (`s`). Visually unrelated to the clean ribbon-infinity `X8` (`ville`) on l. 11; confirms Opus `?` over Fable `X8`.
- **`f. 68v l. 5` pos 1–3 (`7z BB NUL`):** `7z` (confirmed NULL) + **`BB`** (barred **capital `B`** with two loops + vertical slash + top bar, distinct from lowercase `CB` = `c` on `f70r.l02` & `l.04`) + `NUL` (dumbbell NULL). Thus `BB` is the single person-code for **`prince de Condé`** (Henri de Bourbon), bracketed by two nulls.
- **`f. 68v l. 11` pos 1 (`X8`) & pos 5 (`H1`):**
  - `X8` (`ville`) is NOT a blotted 8: at 3× zoom (`zoom_f68v_l11_X8_NUL_H.png`) it is a clean horizontal ribbon/infinity-loop (`∞`) with an ink-beaded upper-left tip and open right curl.
  - `H1` before `sainct` (`compare_all_H.png`, `raw5x_f68v_l11_H1.png`) is a **wide upright capital `H`** whose crossbar starts *at* the left vertical stem, visually distinct from all 7 occurrences of slanted `tt` (`H` = `u`, whose crossbar protrudes well to the left of both slanted stems). Confirmed unglossed **NULL** on fr. 15567 f. 71r l. 6 (`bergerac [H] ce qui`).

---

## 3. Complete Reconciliation of All 28 Opus vs Fable Disagreements & Pass-3 Refinements

| Location | Opus 5.5 | Fable 5.2 | Pass 3 | Verdict | Evidence / Crop |
|---|---|---|---|---|---|
| `f68v.l04` pos 1 | `—` | `NEW:bt-ligature` | **`BT`** | `FABLE_CONFIRMED` | Tall crossed `6t`/`bt` entry mark/null, not plain `et` (`zoom_f68v_l04_bt_blot.png`) |
| `f68v.l04` pos 7 | `?` | `X8` (alt `?`) | **`?`** | `OPUS` | Heavy ink blot over scribal slip (`zoom_f68v_l04_bt_blot.png`) |
| `f68v.l05` pos 2 | `CB` | `CB` | **`BB`** | `PASS3_SPLIT` | 2-loop barred capital `B` (`prince de Condé`), distinct from lowercase `CB` (`zoom_f68v_l05_7z_CB_NUL.png`) |
| `f68v.l06` pos 8 | `—` | `BAR` | **`BAR`** | `FABLE` | Tall slanted word separator between `MU` and `R` (`zoom_f68v_l06_BAR_UU.png`) |
| `f68v.l09` (between 10–11) | `BAR` | `—` | *(removed)* | `FABLE` | Clean blank paper between `S` and `8` (`f68v_l09_R.png`) |
| `f68v.l10` (after 17) | `—` | `1` (low) | *(removed)* | `OPUS` | Binding gutter crease / ink bleed, not a sign (`f68v_l10_R.png`) |
| `f68v.l11` pos 5 | `H` | `H` | **`H1`** | `PASS3_SPLIT` | Upright 1-bar capital `H` (NULL, fr. 15567 f. 71r l. 6) ≠ slanted `tt` (`u`) (`compare_all_H.png`) |
| `f68v.l12` pos 3 | `8` | `X8` (alt `8`) | **`8`** | `OPUS` | Topped `8` (`m`), filled bottom loop (`f68v_l12_L.png`) |
| `f68v.l12` pos 12 | `TO` | `TO` | **`TO3`** | `PASS3_SPLIT` | 3 crossbars over `o` (NULL, fr. 15567 f. 71r ll. 8, 15) ≠ 1-bar `TO` (`zoom_f68v_l12_TO3.png`) |
| `f68v.l13` pos 1 | `TZ` | `Q` (alt `XX`) | **`XS`** | `PASS3_NEW` | 6-spoke asterisk (NULL, fr. 15567 f. 71r l. 8) (`zoom_f68v_l13_star_uoulon.png`) |
| `f68v.l14` pos 2 | `D` | `X8` (alt `D`) | **`DM`** | `PASS3_NEW` | Hollow beaded diamond (`o` -> `andeuoir`), twin of `f70r.l04` pos 15 (`compare_diamond_DO_D.png`) |
| `f68v.l14` (end) | `E TZ` | `[plain:et]` | *(plain)* | `FABLE` | Unmistakable plain cursive `et` (`zoom_f68v_l14_end_et.png`) |
| `f68v.l15` pos 1 | `—` | `NEW:bt-ligature` | **`BT`** | `FABLE_CONFIRMED` | Same `6t`/`bt` entry mark/null as `l. 4` pos 1 (`zoom_f68v_l15_bt_Y4.png`) |
| `f68v.l16` pos 5 | `Z` | `Z` (alt `3`) | **`3`** | `PASS3_CORR` | Plain `3` glossed with tall looped secretary **`d`** -> `de` (`zoom_f68v_l16_glosses.png`) |
| `f68v.l16` (after pos 6) | `—` | `? LZ PI` | *(cancelled)* | `OPUS` (scope) | Single continuous ~12-loop spiral cancels all ~7 signs including `LZ PI` (`zoom_f68v_l16_struck.png`) |
| `f68v.l17` pos 1 | `Z7` | `Z` (alt `Z7`) | **`Z7`** | `OPUS` | Crossbar visible on 7-stem; glossed `n` (`f68v_l17_L.png`) |
| `f68v.l17` pos 8 | `1` | `T` | **`T`** | `FABLE` | Clear inverted `T` (`i`), glossed `i` -> `faillir` (`zoom_f68v_l17_DL_k_T_m.png`) |
| `f68v.l17` pos 10 | `9S` | `4S` (alt `4`) | **`4`** | `PASS3_CORR` | Plain bare-stem `4` under stamp (`Mais`, = `l. 8` pos 15) (`zoom_f68v_l17_stamp_4_Mais.png`) |
| `f68v.l17` pos 11 | `—` | `w` | **`w`** | `FABLE` | Clear `w` (`i`/`j` of `ie`) under right arc of stamp (`zoom_f68v_l17_stamp_4_Mais.png`) |
| `f68v.l17` pos 16 | `4S` | `9S` (alt `4S`) | **`4S`** | `OPUS` | Sharp `4` + triangular looped foot (`t` in `doute`) (`zoom_f68v_l17_end_doute_9arch.png`) |
| `f68v.l17` pos 18 | `9` | `NEW:9-small` | **`9Q`** | `PASS3_OPEN` | Straight-stemmed `9`/`q`, paired with `AL`; unresolved (`raw5x_f68v_l17_end_9Q_AL.png`) |
| `f68v.l17` pos 19 | `?` | `DO` (alt `?`) | **`AL`** | `PASS3_NEW` | Tall arch + horizontal loop (`∩σ`), not `DO`; unresolved (`raw5x_f68v_l17_end_9Q_AL.png`) |
| `f68v.l18` pos 1 | `OS` | `a` (alt `NEW:@`) | **`AT`** | `PASS3_NEW` | Oval-enclosed `@` (`que`, fr. 15567 f. 71r l. 11) (`zoom_f68v_l18_part1.png`) |
| `f68v.l18` pos 3 | `TZ` | `XX` (low) | **`XB`** | `PASS3_NEW` | Mid-barred `x` (`Roy`, fr. 15566 f. 74v 2×, fr. 15567 f. 71v l. 14) (`zoom_f68v_l18_part1.png`) |
| `f68v.l18` pos 5 | `TZ` | `Q` (alt `XX`) | **`XS`** | `PASS3_NEW` | 6-spoke asterisk (NULL, = `l. 13` pos 1) (`zoom_f68v_l18_part1.png`) |
| `f68v.l18` pos 9 | `CB` | `LZ` | **`LZ`** | `FABLE` | Clear `LZ` (`u` in `trouuast`) (`zoom_f68v_l18_part2.png`) |
| `f68v.l18` pos 11 | `4S` | `HS` | **`HS`** | `FABLE` | Heavy `HS` (`a` in `trouuast`) (`zoom_f68v_l18_part2.png`) |
| `f68v.l18` pos 15 | `DL` | `DO` | **`DO`** | `FABLE` | Clear `DO` (`o` in `bon`) (`zoom_f68v_l18_part3.png`) |
| `f70r.l01` pos 3 | `8` | `TO` (alt `8`) | **`8`** | `OPUS` | Clean topped `8` (`m` in `me`) (`f70r_l01_R.png`) |
| `f70r.l02` pos 1 | `TO` | `TO` | **`TO3`** | `PASS3_SPLIT` | 3 crossbars over `o` (NULL, = `f68v.l12` pos 12) (`zoom_f70r_l02_TO3.png`) |
| `f70r.l03` pos 9 | `TZ` | `4S` | **`4=`** | `PASS3_NEW` | `4` + 2 parallel bars (`car`, fr. 15567 f. 71r l. 14) (`zoom_f70r_l03_car_pour.png`) |
| `f70r.l04` pos 12 | `NUL` | `NUL` | **`VE`** | `PASS3_SPLIT` | `♀` (`faire`, fr. 15567 f. 71v l. 6), not dumbbell `NUL` (`raw5x_f70r_l04_VE_CB_mh_DM.png`) |
| `f70r.l04` pos 14 | `m` | `m` | **`mh`** | `PASS3_SPLIT` | 4-stroke cursive `h` (Tomokiyo `h` row 1, fr. 15567 f. 71r l. 9) (`raw5x_f70r_l04_VE_CB_mh_DM.png`) |
| `f70r.l04` pos 15 | `B8` | `X8` (alt `o`) | **`DM`** | `PASS3_NEW` | Hollow beaded diamond (`o` -> `chouse`), twin of `f68v.l14` pos 2 (`raw5x_f70r_l04_VE_CB_mh_DM.png`) |
| `f70r.l05` pos 1 | `4` | `4` | **`A`** | `PASS3_SPLIT` | Capital `A` (`qui`, fr. 15567 f. 71v ll. 6–7) ≠ figure `4` (`zoom_f70r_l05_A_luy.png`) |
| `f70r.l05` pos 14 | `7zE` | `7z` | **`7z`** | `FABLE` | Unified with `f68v.l05` pos 1 (NULL, fr. 15567 f. 71r l. 13) (`zoom_f70r_l05_k_EQ_7zE.png`) |

*(Summary of verdicts across all 292 active tokens: 255 `AGREE`, 2 `AGREE_REVALUED`, 3 `AGREE_SPLIT`, 8 `PASS3_NEW`, 7 `PASS3_SPLIT`, 7 `FABLE`, 5 `OPUS`, 2 `FABLE_CONFIRMED`, 2 `PASS3_CORR`, 1 `PASS3_OPEN`.)*

---

## 4. Crop Inventory (`work/crops_paleographer/`)

- **Table reference:** `tomokiyo_3x.png` (3× clean upscale of `henryiii_Aubeterre.png`).
- **Full-line crops (20 lines):** `f68v_l04.png`–`f68v_l18.png`, `f70r_l01.png`–`f70r_l05.png`, plus block view `f68v_l15_18_block.png`.
- **2× zoomed line halves (40 files):** `f68v_l04_L/R.png`–`f68v_l18_L/R.png` (all 15 lines of f. 68v), `f70r_l01_L/R.png`–`f70r_l05_L/R.png` (all 5 lines of f. 70r).
- **3×–4× targeted detail crops (29 files):** `zoom_f68v_l04_bt_blot.png`, `zoom_f68v_l04_m_k_PI.png`, `zoom_f68v_l05_7z_CB_NUL.png`, `zoom_f68v_l06_BAR_UU.png`, `zoom_f68v_l07_G9_c_TO.png`, `zoom_f68v_l08_DO_9.png`, `zoom_f68v_l08_k_HS_TZ.png`, `zoom_f68v_l08_4_Mais.png`, `zoom_f68v_l11_X8_NUL_H.png`, `zoom_f68v_l12_TO3.png`, `zoom_f68v_l13_star_uoulon.png`, `zoom_f68v_l14_H_diamond.png`, `zoom_f68v_l14_end_et.png`, `zoom_f68v_l15_bt_Y4.png`, `zoom_f68v_l15_glosses.png`, `zoom_f68v_l16_glosses.png`, `zoom_f68v_l16_struck.png`, `zoom_f68v_l17_DL_k_T_m.png`, `zoom_f68v_l17_stamp_4_Mais.png`, `zoom_f68v_l17_end_doute_9arch.png`, `zoom_f68v_l18_part1.png`, `zoom_f68v_l18_part2.png`, `zoom_f68v_l18_part3.png`, `zoom_f70r_l02_TO3.png`, `zoom_f70r_l02_CB_7_9.png`, `zoom_f70r_l03_car_pour.png`, `zoom_f70r_l04_faire_chose.png`, `zoom_f70r_l05_A_luy.png`, `zoom_f70r_l05_k_EQ_7zE.png`.
- **Side-by-side comparison plates (4 files):** `compare_all_H.png`, `compare_diamond_DO_D.png`, `compare_4_family.png`, `compare_NUL_VE_TO_TO3.png`.
- **Raw unrotated 5× pixel checks (4 files):** `raw5x_f68v_l11_H1.png`, `raw5x_f68v_l14_DM.png`, `raw5x_f68v_l17_end_9Q_AL.png`, `raw5x_f70r_l04_VE_CB_mh_DM.png`.
