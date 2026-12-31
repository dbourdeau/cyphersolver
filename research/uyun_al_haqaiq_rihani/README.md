# *al-Qalam al-Rīḥānī* Substitution Script in *ʿUyūn al-ḥaqāʾiq* (Wellcome `MS Arabic 506`, Toronto `MS Arabic 00142`, and BnF `Arabe 2685`, Catalogue `#13166`)

## Summary

This **v2 update** documents a substantially expanded, evidence-backed recovery of the inline Arabic substitution alphabet ***al-qalam al-rīḥānī*** (القلم الريحاني) used in Abū al-Qāsim al-ʿIrāqī al-Sīmāwī's *ʿUyūn al-ḥaqāʾiq wa-īḍāḥ al-ṭarāʾiq* and shared with **BnF `Arabe 2685` (catalogue `#13166`)**.

- **Script identification**: Wellcome `MS Arabic 506`, f. 2v (`w_0004`, left page, line 14; IIIF manifest `https://iiif.wellcomecollection.org/presentation/b20297634`, Public Domain Mark):
  > **وقد رمزناها بالقلم الريحاني ليصل إليها من كان من أهلها**
- **Witnesses compared**:
  1. **Wellcome `MS Arabic 506`** — expanded via FFT template matching of `FIG8` to new glossed cipher strips (`w_0028_hi`, `w_0037_hi`, `w_0043_hi`, `w_0045_hi`, `w_0046_hi`) plus ff. 19v–20r (`w_0021`).
  2. **Toronto `MS Arabic 00142`** (`archive.org/details/uyunalhaqaiqwaid00unse`) — expanded with `t_030`–`t_032`, `t_047`–`t_049`, `t_059`–`t_067`, `t_075`–`t_081`, and `m_084`–`m_085`.
  3. **BnF `Arabe 2685` (`#13166`)** — `r_13166_f82_r1.jpg`, `crop_13166_f82_margin.jpg`, `r_13166_f17.jpg`, plus **isolated single-line symbol strips** of `f82_r2` (`L2`, `L3`).
- **v1 → v2 Progress**:
  - **Confirmed glyphs**: **`10 → 14`** (`DBL_CROSS=ت`, `SIX_B=و`, `SIN=س`, `BRK_R=ك`, `ZIGZAG=س` promoted; `CAP_B` honestly moved to `disputed`).
  - **Probable glyphs**: **`7 → 6`** (`COLON=ي`, `CROSS2=ى`, `X_MARK=ل` added/promoted; `TRI_L` honestly moved to `disputed`).
  - **Disputed glyphs**: **`3 → 5`** (`H_BAR=ح/خ`, `TRI_L=ه/ص`, `CAP_B=ق/ه`, `CAP_I=ا/ي`, `NINE=ق/ح/ه`).
  - **Open glyphs**: **`7 → 7`** (`ZIGZAG`, `COLON`, `CAP_I`, `NINE` resolved/moved; `NINE_BAR`, `TEE`, `RING_SLASH` [`θ`], and `CAP_I_2DOT` [`•I•`] newly split/catalogued).
  - **Total catalogued glyph IDs**: **`27 → 32`**.
  - **Rosetta attestation rows**: **`13 → 25`**.
  - **Permutation control (`control.py`, 5,000 perms, `seed=13166`)**: **`34/34 → 58/58`** exact anchor matches (**null mean `3.36`, max `21`, `p = 0.000000`**).
  - **Arabic letters covered**: **`19/28 → 20/28`** (`ه` newly confirmed; remaining 8 unattested in safe crops: `ث ج ذ ز ش ظ غ ن`).
  - **BnF `Arabe 2685` (`#13166`) safe-passage token coverage**: coarse **`19/33 (57.6%) → 28/33 (84.8%)`**; strict **`26/33 (78.8%)`** after separating `RING_SLASH` (`θ`) and `CAP_I_2DOT` (`•I•`).
- **Why this remains under `research/`**: Even with `58/58` Rosetta anchor matches and `78.8–84.8%` coarse/strict token coverage, the BnF `Arabe 2685` passages do not yet yield a clean, unambiguous Arabic plaintext because of open BnF-prominent glyphs (`θ`, `•I•`, `V/γ`, `EQ`, `CAP_A`, `TEE`) and the proven non-bijective homography inside *al-qalam al-rīḥānī*.

## Major Structural Breakthrough: Non-Bijective Cipher (Proven Inside Wellcome `MS Arabic 506`)

1. **True non-*rasm* homograph — `TRI_L` (`◁`) = `ه / ص`**:
   - Four independent direct interlinear glosses (`w21l` L2 ↔ Toronto `t_032` L2 `تلسعه`, `w21l` L3 × 2, `w_0037_hi` `x=826,y=225`) read **`ه`**.
   - Two unambiguous Toronto parallels (`ROS_KHALL` `المصعد`, `ROS_FROG` `صياحا`) require **`ص`**.
   - On BnF `Arabe 2685` `f.17` L3 (`4/13` tokens = `31%`), **`ه`** is far more likely statistically (e.g., tail `SIN-RING-TRI_L` = `س م ه`).
2. **Confirmed shared Arabic *rasm* — `H_BAR` (`H`) = `ح / خ`**:
   - Wellcome `f.20r y=1130` (`التفاح`, 6/6 exact match) explicitly glosses **undotted `ح`**, whereas `f.19v` L1 and `f.20r` L2 gloss **dotted `خ`**. (A single anomalous `ي` gloss on `w_0028_hi` pos. 1 is flagged.)
3. **Allography**:
   - `ZIGZAG` (`ξ`, vertical) and `SIN` (horizontal 3-tooth stroke) both map to **`س`** (`t_032` L2 + explicit red `س` on `w21r` L2 right + `ROS_ASAL` + `ROS_SALT`).
   - `MA_HOOK` and `RING` (`o`) both gloss **`م`**.
4. **Confirmed letter (not punctuation) — `COLON` (`:`) = `ي`**:
   - Verified across two independent Rosetta parallels: `t_032` L2 (`الافاعي`) and `w_0046_hi y=616` ↔ Toronto `m_085` L17 (`ابيض`, directly before `BOX=ض`).
5. **First Wellcome sighting of `V/γ`**:
   - FFT `FIG8` template matching discovered `w_0043_hi (x=643, y=948)` containing undotted `γ`/`V` alongside `COLON`, `CAP_I`, `TEE_L`, `ZIGZAG`, `TRI_L`, and `BRK_R`.
6. **Resolved reader dot-slip**:
   - `F_LOOP` (`σ`) = `ف` (the 2-dot red gloss `ق` on `w21l` L2 pos. 8 is resolved as a reader slip by Toronto `t_032` L2 `الافاعي` and `f20r y=1130` `التفاح`).

## New Stage 2 Visual Findings on BnF `Arabe 2685` (`#13166`)

Isolating individual horizontal lines of `f82_r2` (`L2`, `L3`) and re-inspecting `f82_r1` and `f82_margin` revealed **two previously conflated glyph variants** and **two cross-passage bigrams**:

| Finding | Locations in BnF `Arabe 2685` | Significance |
| --- | --- | --- |
| **`I θ` opening bigram** (`CAP_I` + `RING_SLASH`) | `f82_r1` L2 (`طليت قدميك I θ ...`) and `f82_r2` L2 (`فخذ من I θ ...`) | `θ` (circle with diagonal slash) is visually distinct from plain hollow `o` (`RING`) occurring in the same line `f82_r2` L2. |
| **`•I•` (`CAP_I_2DOT`)** | `f82_r2` L2 and `f82_margin` (pos. 2) | Carries two flanking dots left and right, distinct from undotted `I` appearing on the same pages (`f82_r1` L2, `f82_margin` pos. 5, `f17` L2). |
| **`V J` bigram** (`V_DOT` + `HOOK_J`) | `f82_r1` L3 (`... V J 9`) and `f82_r2` L3 (`واتل عليه V J T ...`) | Pairs the open `V/γ` glyph with confirmed `ل` (`HOOK_J`). |

## Honest Test on Safe BnF `Arabe 2685` (`#13166`) Passages

| Passage | Coarse Coverage | Strict Coverage | Multi-Value Output (RTL→LTR logical order) |
| --- | :---: | :---: | --- |
| `f82_r1` (`r_13166_f82_r1.jpg`) | `7/9` (`77.8%`) | `6/9` (`66.7%`) | `[ا/ي] [θ] [V] س م ع \| [V] ل [ق/ح/ه]` |
| `f82_margin` (`crop_13166_f82_margin.jpg`) | `6/7` (`85.7%`) | `5/7` (`71.4%`) | `ر [•I•] ي ر [ا/ي] ع [V]` |
| `f17_L2_L3` (`r_13166_f17.jpg`) | `15/17` (`88.2%`) | `15/17` (`88.2%`) | `[ق/ه] [ا/ي] [ون] [A] \| [ن] ا م [ه/ص] ل ل [EQ] [ق/ح/ه] [ه/ص] [ق/ح/ه] ت [ه/ص] س م [ه/ص]` |
| **Total** | **`28/33` (`84.8%`)** | **`26/33` (`78.8%`)** | Script identity confirmed; plaintext remains fragmentary/open. |

## Files

| File | Description |
| --- | --- |
| `README.md` | Updated v2 summary, structural findings, Stage 2 BnF variant audit, and next steps. |
| `key.tsv` | 32 catalogued glyph IDs (`14` confirmed, `6` probable, `5` disputed, `7` open). |
| `rosetta_attestations.tsv` | 25 rows across Wellcome `MS Arabic 506`, Toronto `MS Arabic 00142`, and BnF `Arabe 2685`. |
| `control.py` | Deterministic self-check (`seed=13166`, pure stdlib): encoding check, 5,000-permutation control (`58/58`, `p = 0.000000`), and coarse/strict BnF coverage report. |

## Caveats

1. **Confirmed `o-J-o` trigram**: Re-examination confirms `RING-HOOK_J-RING` is verbatim in both `z28_mlh_3x` (`ROS_SALT`) and `z51_gut_3x` (`ROS_GUT`), indicating either recension wording differences vs Toronto `MS Arabic 00142` or unresolved homophony/transposition.
2. **Newly flagged disputes**: `CAP_B` (`ق/ه`: `ROS_SALT` `ق` vs `w21r` L2 right `ه`), `CAP_I` (`ا/ي`), and `NINE` (`ق/ح/ه` after splitting off `NINE_BAR`).
3. **8 Arabic letters still unattested in safe crops**: `ث ج ذ ز ش ظ غ ن` (`E_OPEN` in `w_0046_hi y=616` is a tentative `ش` candidate, not yet included in `key.tsv`).

## Next Steps

1. Locate unencrypted parallel Arabic passages for **BnF `Arabe 2685` `f.17`** (`فانه يموت لوقته وساعته ... وراس هذه الدابة`) and **`f.82`** (`طليت قدميك ... فانك تمشي على الماء`) in **BL `Add MS 23390` (ff. 50v–87v)**, **Princeton's *ʿUyūn al-ḥaqāʾiq* witness**, or later leaves of **Toronto `MS Arabic 00142`** to lock down `θ` (`RING_SLASH`), `•I•` (`CAP_I_2DOT`), `V/γ`, `EQ`, `CAP_A`, and `TEE`.
2. Re-run a constraint-based multi-value decoder once those 6 glyphs are resolved, keeping all homograph sets explicit (`TRI_L=ه/ص`, `H_BAR=ح/خ`, `CAP_B=ق/ه`, `CAP_I=ا/ي`, `NINE=ق/ح/ه`).
