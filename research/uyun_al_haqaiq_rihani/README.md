# *al-Qalam al-Rīḥānī* Substitution Script in *ʿUyūn al-ḥaqāʾiq* (Wellcome `MS Arabic 506`, Toronto `MS Arabic 00142`, and BnF `Arabe 2685`, Catalogue `#13166`)

## Summary

This research note documents a **partial, evidence-backed recovery** of the inline Arabic substitution alphabet ***al-qalam al-rīḥānī*** (القلم الريحاني) used in manuscripts of Abū al-Qāsim al-ʿIrāqī al-Sīmāwī's *ʿUyūn al-ḥaqāʾiq wa-īḍāḥ al-ṭarāʾiq* and shared with **BnF `Arabe 2685` (catalogue `#13166`)**.

- **Script identification**: Wellcome `MS Arabic 506`, f. 2v (`w_0004`, left page, line 14; IIIF manifest `https://iiif.wellcomecollection.org/presentation/b20297634`, Public Domain Mark) explicitly names the cipher script:
  > **وقد رمزناها بالقلم الريحاني ليصل إليها من كان من أهلها**
  > ("And we have enciphered them in *al-qalam al-rīḥānī* so that only those who are worthy of it may reach it.")
- **Witnesses compared**:
  1. **Wellcome `MS Arabic 506`** — enciphered text with secondary red-ink interlinear Arabic glosses on ff. 19v–20r (`w_0021`).
  2. **Toronto `MS Arabic 00142`** (`archive.org/details/uyunalhaqaiqwaid00unse`) — unencrypted parallel Arabic witness providing Rosetta alignments for *ʿUyūn al-ḥaqāʾiq* passages.
  3. **BnF `Arabe 2685` (`#13166`)** — three safe cropped passages only (`r_13166_f82_r1.jpg`, `crop_13166_f82_margin.jpg`, `r_13166_f17.jpg`).
- **Result**: **10 confirmed** glyph values (2+ independent attestations), **7 probable**, **3 disputed/conflicted**, and **7 frequently occurring glyphs still open**. Script identity between Wellcome `MS Arabic 506` and BnF `Arabe 2685` (`#13166`) is **confirmed**, but **the three inspected BnF `Arabe 2685` passages do not yet yield coherent Arabic plaintext** (`19/33` = `57.6%` token coverage with confirmed/probable/disputed glyphs, and no complete reading). Accordingly, this is submitted under **`research/` rather than `targets/arabe2685/`**.

## Files

| File | Description |
| --- | --- |
| `README.md` | This note: sources, partial table summary, conflicts, BnF `#13166` check, and next steps. |
| `key.tsv` | 27 catalogued glyph IDs (`confirmed`, `probable`, `disputed`, `open`) with Wellcome and Toronto attestations. |
| `rosetta_attestations.tsv` | Verbatim glyph sequences, parallel Arabic/red-ink glosses, and alignment notes across Wellcome `MS Arabic 506`, Toronto `MS Arabic 00142`, and the three safe BnF `Arabe 2685` crops. |
| `control.py` | Deterministic self-check (`seed=13166`, pure stdlib): encoding check, 5,000-permutation control on the aligned Rosetta anchor substrings (`34/34`, `p = 0.000000`), and honest coverage report on BnF `Arabe 2685`. |

## Summary of Recovered Values

- **Confirmed (`2+` attestations, 10 glyphs)**: `BOX` (`□`) = `ض`, `F_LOOP` (`σ`) = `ف`, `LT` (`<`) = `د`, `FIG8` (`8`) = `ع`, `PLUS` (`+`) = `ا`, `HOOK_J` (`J`) = `ل`, `RING` (`o`) = `م`, `DAL_CURVE` = `ب`, `TWO` (`2`) = `ر`, `CAP_B` (`B`) = `ق`.
- **Probable (7 glyphs)**: `SIX_B` (`6`/`b`) = `و`, `SIN` = `س`, `TRI_L` (`◁`) = `ص`, `DBL_CROSS` (`ǂ`) = `ت`, `TEE_L` (`├`) = `ط`, `SAD_Y` = `ى`, `MA_HOOK` = `م`.
- **Disputed / Conflicted (3 glyphs)**:
  - `H_BAR` (`H`) = **`ح`/`خ`** — secondary red-ink glosses on `w_0021` (`f. 19v` L1 `اخض[ر]`, `f. 20r` L2 `برخام`) write **`خ`**, whereas Toronto Rosetta parallels (`مسحوق`, `حبل`/`حتى`, `صياح`) require **`ح`** (shared Arabic rasm; single-dot distinction).
  - `BRK_R` (`⊐`) = **`ك` / `ء`** — the red gloss in `w21l` L1 resembles Arabic `ء` (hamza), likely representing the internal stroke of `ك` in `كبير` (`ضفدع كبير اخض[ر]`).
  - `CROSS2` (`┼`) = **`ى` / `ا`** — red gloss on `w21r` L2 reads `ى`, while `z51_frog5_3x` pos. 8 may fit `ا` of `صياح`.
- **Open (7 glyphs frequently seen in `Arabe 2685` / Wellcome)**: `CAP_I` (`I`, tentative `ي`), `EQ` (`=`), `NINE` (`9`/`q`), `CAP_A` (`A`), `V_DOT` / `V`, `ZIGZAG` (`ξ`), `COLON` (`:`).
- **Arabic letters not yet securely attested in these safe crops**: `ث`, `ج`, `ذ`, `ز`, `ش`, `ظ`, `غ`, `ن`, `ه` (plus `ك` if `BRK_R` is not `ك`).

## Honest Test on BnF `Arabe 2685` (`#13166`) Safe Passages

| Passage | Mapped / Total | Mechanical Output | Assessment |
| --- | --- | --- | --- |
| `f82_r1` (`r_13166_f82_r1.jpg`, walking-on-water) | `4/9` (`44.4%`) | `[CAP_I] م [V_DOT] [ZIGZAG] م ع [V] ل [NINE]` | Fragmentary; clear Arabic frame `طليت قدميك ... فانك تمشي على الماء`. |
| `f82_margin` (`crop_13166_f82_margin.jpg`) | `3/7` (`42.9%`) | `ر [CAP_I] [COLON] ر [CAP_I] ع [V]` | Two repeated `TWO-CAP_I` pairs separated by `COLON`; unintelligible. |
| `f17_L2_L3` (`r_13166_f17.jpg`) | `12/17` (`70.6%`) | `ق [CAP_I] [CAP_A] ا م ص ل ل [EQ] [NINE] ص [NINE] ت ص س م ص` | Shares the exact glyph inventory, but yields no coherent Arabic words yet. |
| **Total** | **`19/33` (`57.6%`)** | — | Insufficient for a coherent Arabic break; staged under `research/`. |

*Scope note*: Only the three safe cropped passages listed above were inspected; the second short recipe on view 82 was left uninspected/open.

## Caveats and What Would Speak Against Parts of This Table

1. **Unresolved `o J o` repeat and `salt` transposition**: On `z28_mlh_3x.jpg` + `z28_salt_R.jpg` (`ملح مسحوق` in Toronto `m46_salt.jpg` L4), the current table reads `[EQ] م ل م ح س ح و ق` (exact match on `مل` and `سحوق`, with positions 4–5 transposed `م ح` vs `ح م`, plus initial `EQ`). The same `o J o` trigram recurs in `z51_gut_3x.jpg` (21 glyphs vs 23 letters in Toronto `ros_96_gut_frog.jpg` L3–L4), pointing to either recension wording differences between Wellcome `MS Arabic 506` and Toronto `MS Arabic 00142` or unresolved allography/homophony.
2. **Red-ink glossator reliability**: The red-ink reader glosses on Wellcome `w_0021` are secondary annotations with at least two internal conflicts (`F_LOOP` glossed `ف` on L1 vs `ق` on L2; `FIG8` glossed `ع` four times vs `د` once on `w21r` L2 x~940).
3. **Not a full 28-letter key**: Do not apply this table blindly to claim a full decipherment of BnF `Arabe 2685` (`#13166`) until the remaining open glyphs (`I`, `=`, `9`, `A`, `V`, `ξ`, `:`) and the `ح`/`خ` and `ف`/`ق` distinctions are resolved independently.

## Next Steps

1. Inspect **QDL / British Library `Add MS 23390` (ff. 50v–87v)** and **Princeton's *ʿUyūn al-ḥaqāʾiq* witness** (via browser if IIIF returns HTTP 403 to direct clients) for an explicit *al-qalam al-rīḥānī* alphabet table or direct unencrypted parallels to BnF `Arabe 2685` `f82` and `f17`.
2. Expand the benign Wellcome `MS Arabic 506` ↔ Toronto `MS Arabic 00142` parallel corpus (especially folios containing `I`, `V`, `ξ`, `A`, `=`, `9`, and `:`) to lock down the remaining unattested Arabic letters before attempting a full `targets/arabe2685/` PR.
