# *al-Qalam al-Rīḥānī* Substitution Script in *ʿUyūn al-ḥaqāʾiq* (Wellcome `MS Arabic 506`, Toronto `MS Arabic 00142`, and BnF `Arabe 2685`, Catalogue `#13166`)

## Summary

This **v3 update** documents a partial, evidence-backed recovery of the inline Arabic substitution alphabet ***al-qalam al-rīḥānī*** (القلم الريحاني) used in Abū al-Qāsim al-ʿIrāqī al-Sīmāwī's *ʿUyūn al-ḥaqāʾiq wa-īḍāḥ al-ṭarāʾiq* and shared with **BnF `Arabe 2685` (catalogue `#13166`)**.

- **Script identification**: Wellcome `MS Arabic 506`, f. 2v (`b20297634_WMS_Arabic_506_0004.jp2`, left page, line 14; IIIF manifest `https://iiif.wellcomecollection.org/presentation/b20297634`, Public Domain Mark):
  > **وقد رمزناها بالقلم الريحاني ليصل إليها من كان من أهلها**
- **Primary online witnesses (every row in `rosetta_attestations.tsv` now carries a full URL)**:
  1. **Wellcome `MS Arabic 506`** — IIIF canvases `b20297634_WMS_Arabic_506_0004.jp2`, `_0021.jp2`, `_0028.jp2`, `_0037.jp2`, `_0043.jp2`, `_0045.jp2`, `_0046.jp2`, `_0051.jp2`.
  2. **Toronto `MS Arabic 00142`** — `https://archive.org/details/uyunalhaqaiqwaid00unse` (leaves `t_030`–`t_032`, `m_046`, `m_084`–`m_085`, `m_096`).
  3. **BnF `Arabe 2685` (`#13166`)** — `https://gallica.bnf.fr/ark:/12148/btv1b10884379s`, views `f17` and `f82` (`https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10884379s/f17/full/max/0/default.jpg` and `/f82/full/max/0/default.jpg`).
- **Table (`key.tsv`, 42 catalogued glyph IDs — 100% synced with `rosetta_attestations.tsv`)**:
  - **`14` confirmed** (`2+` attestations): `BOX`=`ض`, `F_LOOP`=`ف`, `LT`=`د`, `FIG8`=`ع`, `PLUS`=`ا`, `HOOK_J`=`ل`, `RING`=`م`, `DAL_CURVE`=`ب`, `TWO`=`ر`, `DBL_CROSS`=`ت`, `SIX_B`=`و`, `SIN`=`س`, `BRK_R`=`ك`, `ZIGZAG`=`س`.
  - **`6` probable**: `COLON`=`ي`, `CROSS2`=`ى`, `TEE_L`=`ط`, `SAD_Y`=`ى`, `MA_HOOK`=`م`, `X_MARK`=`ل`.
  - **`5` disputed**: `H_BAR`=`ح/خ`, `TRI_L`=`ه/ص`, `CAP_B`=`ق/ه`, `CAP_I`=`ا/ي`, `NINE`=`ق/ح/ه`.
  - **`17` open** (`7` core BnF/Wellcome glyphs: `NINE_BAR`, `EQ`, `CAP_A`, `V_DOT`, `TEE`, `RING_SLASH` [`θ`], `CAP_I_2DOT` [`•I•`]; plus `10` uncatalogued local/variant IDs added so every ID in `rosetta_attestations.tsv` appears in `key.tsv`: `BLOT`, `CROSS_X`, `E_OPEN`, `FOUR_DOT`, `HOOK_H`, `H_CURVE`, `STAR`, `TWO_BOX`, `T_CURVE`, `UNK`).
- **Arabic letters covered**: **`20/28`** (`ه` newly proposed/attested via `TRI_L` glosses; 8 missing in inspected passages: `ث ج ذ ز ش ظ غ ن`).
- **Rosetta attestation rows**: **`25`** (including qualitative notes on `f82_r2` `L2`/`L3`).
- **In-sample anchor consistency check (`control.py`, 5,000 permutations, `seed=13166`)**: **`58/58`** exact anchor matches (null mean `3.36`, max `21`, `p = 0.000000`). **Important caveat**: this test is **in-sample** — the 14 anchor stretches are the passages from which the glyph values were drawn (not a held-out blind passage). It checks internal consistency of the table only, not out-of-sample predictive accuracy.

## Tiered Coverage on Safe BnF `Arabe 2685` (`#13166`) Passages (33 tokens)

`f82_r2` `L2`/`L3` are noted qualitatively below and in `rosetta_attestations.tsv`; they are **not** included in the `33`-token counts.

| Metric | Count | Share |
| --- | :---: | :---: |
| **`confirmed` only** | **`14/33`** | **`42.4%`** |
| **`confirmed + probable` (single values, excl. disputed)** | **`15/33`** | **`45.5%`** |
| `confirmed + probable + disputed` (strict, sep. `θ` & `•I•`) | `26/33` | `78.8%` |
| `confirmed + probable + disputed` (coarse, base forms) | `28/33` | `84.8%` |

| Passage | `confirmed` | `conf+prob` | `all (strict)` | Multi-Value Output (RTL→LTR logical order) |
| --- | :---: | :---: | :---: | --- |
| `f82_r1` (view `f82`) | `4/9` | `4/9` | `6/9` (`66.7%`) | `[ا/ي] [θ] [V_DOT] س م ع [V_DOT] ل [ق/ح/ه]` |
| `f82_margin` (view `f82`) | `3/7` | `4/7` | `5/7` (`71.4%`) | `ر [•I•] ي ر [ا/ي] ع [V_DOT]` |
| `f17_L2_L3` (view `f17`) | `7/17` | `7/17` | `15/17` (`88.2%`) | `[ق/ه] [ا/ي] [ون] [A] \| [ن] ا م [ه/ص] ل ل [EQ] [ق/ح/ه] [ه/ص] [ق/ح/ه] ت [ه/ص] س م [ه/ص]` |
| **Total** | **`14/33`** | **`15/33`** | **`26/33`** | Script identity shared; plaintext remains fragmentary/open. |

*Note*: `TRI_L` accounts for **`4/17`** tokens in `f17_L2_L3` (`4/14` in L3 cipher tokens).

## Observed Structural Features (Pending Independent Second-Reader Verification)

1. **Apparent non-*rasm* homograph — `TRI_L` (`◁`) = `ه / ص`**: Four direct interlinear glosses in Wellcome (`w_0021` `f.19v` L2 ↔ Toronto `t_032` L2 `تلسعه`, `w_0021` `f.19v` L3 × 2, `w_0037` `y=225`) correspond to **`ه`**, whereas two Toronto parallels (`ROS_KHALL` `المصعد`, `ROS_FROG` `صياحا`) appear to require **`ص`**. Whether these are truly identical glyph shapes or subtle variants remains to be confirmed by a second reader.
2. **Observed shared Arabic *rasm* — `H_BAR` (`H`) = `ح / خ`**: Wellcome `w_0021` `f.20r y=1130` (`التفاح`) shows undotted **`ح`**, whereas `f.19v` L1 and `f.20r` L2 show dotted **`خ`**. (A single anomalous `ي` gloss on `w_0028` pos. 1 is flagged.)
3. **Observed allography**: `ZIGZAG` (`ξ`, vertical) and `SIN` (horizontal 3-tooth stroke) both correspond to **`س`**; `MA_HOOK` and `RING` (`o`) both correspond to **`م`**.
4. **`COLON` (`:`) as a letter (`ي`)**: Two Rosetta parallels (`t_032` L2 `الافاعي`, and `w_0046 y=616` ↔ Toronto `m_085` L17 `ابيض`) place `:` in **`ي`** positions rather than punctuation.
5. **First Wellcome sighting of `V/γ`**: `w_0043` (`x=643, y=948`) contains undotted `γ`/`V` alongside `COLON`, `CAP_I`, `TEE_L`, `ZIGZAG`, `TRI_L`, and `BRK_R`.
6. **Reader dot-gloss discrepancy on `F_LOOP`**: `F_LOOP` (`σ`) is tentatively resolved as **`ف`** (the 2-dot red gloss `ق` on `w_0021` `f.19v` L2 pos. 8 conflicts with Toronto `t_032` L2 `الافاعي` and `f.20r y=1130` `التفاح`).

## Qualitative Observations on BnF `Arabe 2685` View `f82` (`f82_r2` L2/L3)

Isolated single-line strips of `f82_r2` (`L2`, `L3`) alongside `f82_r1` and `f82_margin` show two previously conflated glyph variants and two cross-passage bigrams:

| Feature | Locations in BnF `Arabe 2685` | Observation |
| --- | --- | --- |
| **`I θ` opening bigram** (`CAP_I` + `RING_SLASH`) | `f82_r1` L2 (`طليت قدميك I θ ...`) and `f82_r2` L2 (`فخذ من I θ ...`) | `θ` (circle with diagonal slash) is visually distinct from plain hollow `o` (`RING`) in the same line `f82_r2` L2. |
| **`•I•` (`CAP_I_2DOT`)** | `f82_r2` L2 and `f82_margin` (pos. 2) | Two flanking dots left and right, distinct from undotted `I` on the same pages (`f82_r1` L2, `f82_margin` pos. 5, `f17` L2). |
| **`V J` bigram** (`V_DOT` + `HOOK_J`) | `f82_r1` L3 (`... V J 9`) and `f82_r2` L3 (`واتل عليه V J T ...`) | Pairs open `V/γ` with confirmed `ل` (`HOOK_J`). |

## Supplement: BnF `Arabe 6115` (added 31 Dec 2026)

A further witness has the plain letters written under its signs, and gives the clear parallel for `Arabe 2685` `f.17` asked for in Next Steps 1: see `arabe6115.md` (sign table `arabe6115_tokens.tsv`, check `arabe6115_check.py`). The key and the figures above are unchanged.

## Why This Stays Under `research/`

Only `14/33` (`42.4%`) of the counted BnF tokens are `confirmed` (`15/33` = `45.5%` `confirmed + probable`), no out-of-sample passage has been tested yet, and the manuscript images have not yet been audited by a second human reader.

## Next Steps

1. Locate unencrypted parallel Arabic passages for BnF `Arabe 2685` `f.17` (`فانه يموت لوقته وساعته ... وراس هذه الدابة`) and `f.82` (`طليت قدميك ... فانك تمشي على الماء`) in **BL `Add MS 23390` (ff. 50v–87v)**, **Princeton's *ʿUyūn al-ḥaqāʾiq* witness**, or later leaves of **Toronto `MS Arabic 00142`** to test the proposed values **out of sample** and resolve `θ`, `•I•`, `V/γ`, `EQ`, `CAP_A`, and `TEE`.
2. Obtain an independent second-reader check on the Wellcome `MS Arabic 506` glosses and on whether `TRI_L` (`ه` vs `ص`) and `CAP_B` (`ق` vs `ه`) represent identical signs or distinct variants.
