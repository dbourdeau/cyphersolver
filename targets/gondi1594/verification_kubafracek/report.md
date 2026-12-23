# Independent Blind Verification Report: `gondi1594` (ff. 9r and 10r)

- **Target:** `gondi1594` — Girolamo Gondi to the Duke of Nevers and Rethel, 15 May 1594
- **Shelfmark:** Bibliothèque nationale de France, Département des manuscrits, Français 4700, ff. 9r–10r (Gallica [`ark:/12148/btv1b90582908`](https://gallica.bnf.fr/ark:/12148/btv1b90582908/f19.item))
- **Scans used:** BnF OpenAPI IIIF v3
  - f. 9r (canvas `f19`, right page): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90582908/f19/full/max/0/default.jpg` (native metadata `7419 × 5445`; anonymous IIIF endpoint returned 50% scale `3709 × 2722`)
  - f. 10r (canvas `f21`, right page): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90582908/f21/full/max/0/default.jpg` (native metadata `7419 × 5454`; anonymous IIIF endpoint returned 50% scale `3709 × 2727`)
  - *(Note: canvas `f20` returned the same opening as `f19`; f. 9v on canvas `f21` left page was inspected for layout only and was not blind-transcribed in this pass.)*
- **Verifier:** Jakub Frąckiewicz (`kubafracek`)
- **Date:** 22 December 2026
- **AI disclosure:** AI-assisted verification with **Gemini Helium High** (orchestrated by **Gemini Neon**). No human palaeographer checked this verification.
- **Blind-order caveat:** The blind transcription was created and LF-hashed before any file inside `targets/gondi1594/` was added to sparse checkout or read. However, the blind order rests on our own record, because the LF SHA-256 digest is first published together with the verification results in this PR.

## Frozen blind transcription

- File: `targets/gondi1594/verification_kubafracek/blind_transcription.txt` (protected by `.gitattributes`: `blind_transcription.txt -text`)
- Size: **3,257 bytes** (strict Unix LF `\n`)
- **LF SHA-256:** `c373735c3e60d846319b0f072046979fc6042c7e5564f9b9e5838e1afdbb9d37`
- Scope: **9 complete cipher lines across 2 full folios** — all 5 cipher lines on f. 9r (`f9r_L1`–`f9r_L5`, 204 tokens) and all 4 cipher lines on f. 10r (`f10r_L1`–`f10r_L4`, 165 tokens), totalling **369 cipher glyph tokens** (15 marked `?`).

## Comparison method

`targets/gondi1594/` contains no raw cipher transcription file; it holds George Lasry's extracted PDF report (`lasry/report/readable.md`) and reconstructed key table image (`lasry/report/images/key_1.png`). Our stdlib-only script `compare_blind_kubafracek.py`:

1. Verifies the exact LF SHA-256 of the frozen `blind_transcription.txt`.
2. Maps each blind visual token through a **strict 1-to-1 primary crosswalk** to `key_1.png` (no context-sensitive rules; wherever a blind token merged two visually similar strokes, one fixed primary value is used and every resulting difference is reported).
3. Compares each decoded line against its exact physical slice of `lasry/report/readable.md` (lowercased ASCII letters only, since cipher lines carry no word spaces).

## Script-verified agreement rates

| Folio | Lines | Blind tokens (`?`) | Aligned char matches | Agreement |
|---|---|---:|---:|---:|
| f. 9r | `L1`–`L5` | 204 (11) | 177 / 215 | **82.33%** |
| f. 10r | `L1`–`L4` | 165 (4) | 160 / 182 | **87.91%** |
| **Total** | **9 lines** | **369 (15)** | **337 / 397** | **84.89%** |

Line-by-line breakdown (from `compare_blind_kubafracek.py`):

| Line | Tokens (`?`) | Aligned chars | Rate | Summary of differences |
|---|---:|---:|---:|---|
| `f9r_L1` | 24 (1) | 22 / 25 | 88.00% | Blind token merging (`b`→`i` for `ss`, `delta`→`i` for `e`) |
| `f9r_L2` | 46 (6) | 39 / 54 | 72.22% | Heavily crossed under blot/interlinear; **`dilla` vs ink `della`**; `expeditione` formatted plain in `readable.md` |
| `f9r_L3` | 36 (1) | 31 / 36 | 86.11% | `t`→`e` blind slip, `V`→`h` unmapped, `t o` (`tt`) ligature split |
| `f9r_L4` | 48 (2) | 39 / 49 | 79.59% | Blind `d`/`delta` and `9`/`a` slips; **`medesimi` & `ascoltando` formatted plain in `readable.md`** |
| `f9r_L5` | 50 (1) | 46 / 51 | 90.20% | Blind `a`→`d` for italic `d`→`t` in `ritardar`, `absolutioni`; `longs`→`ti` slip |
| `f10r_L1` | 46 (1) | 42 / 49 | 85.71% | Blind `phi` merging (`i`/`e`/`l`), `t o` (`tt`) split, `7x` slashed-`a`, `y`→`r` vs `p` |
| `f10r_L2` | 44 (1) | 51 / 55 | 92.73% | **`prolongare` vs cipher `prolungare`** (`q+` = `u`); `phi`→`i` for `e`; `delta`→`e` |
| `f10r_L3` | 45 (2) | 39 / 48 | 81.25% | `q t`→`e tt` ligature, `phi` merging (`i`/`e`/`l`), wide-barred `b` (`ss`) in `esser`, `7x`→`r` |
| `f10r_L4` | 30 (0) | 28 / 30 | 93.33% | `7x` (`a` vs `n`) in `altra`; `e`→`z` for `i` (actually `i` loop) |

## Visual adjudication of genuine discrepancies & key observations

All findings below were checked directly on 3×–4× un-overlaid crops of the raw BnF IIIF images (`f19` and `f21`):

| Location | `readable.md` / `key_1.png` | Raw BnF ink reading | Verdict |
|---|---|---|---|
| f. 9r, line 2 | `papa dilla` | `a o p+~ 7` (`o` = `e`, matching contemporary interlinear *della*) | **Minor reading typo in `readable.md`** (`della`, not `dilla`; note our blind file also slipped `d` for `o` right after `+`, while zoomed ink clearly shows plain oval `o` = `e`). |
| f. 9r, line 2 | `expeditione` in plain Roman text (legend: cleartext) | Written in **cipher** on the main line beneath the interlinear gloss *expeditione* | **Formatting mismatch in `readable.md`** (bold missing; only the interlinear gloss is clear). |
| f. 9r, line 4 | `medesimi` and `ascoltando` in plain Roman text (cleartext) | Both words written in **cipher** on the main line (`medesimi` after `di star ni`; `ascoltando` = `7 5 = 2 3 θ d 7 λ a 3`) | **Formatting mismatch in `readable.md`** (bold dropped mid-line; `se bene con offitio` on line 3 is genuinely cleartext). |
| f. 10r, line 2 | `prolongare` | `3y y 3 θ q+ λ p+ 7 T φ` (`q+` = `u` → **`prolungare`**) | **Minor spelling difference** (`readable.md` follows the interlinear gloss *prolongare*; the cipher encodes `u`). |
| f. 10r, lines 2 & 4 | `key_1.png` `n` column lists only `λ` and `27` | Tall crossed `λ`/`7`-like sign occurs 3× on f. 10r as **`n`** (`non` L2, `in` L4, `alcun` L4), visually distinct from slashed-`7` = **`a`** (`duca` L1, `altra` L4) | **Key-table gap in `key_1.png`** (this frequent `n` variant is omitted or not clearly separated from `la`/`a` in `key_1.png`). |
| f. 10r, line 3 | `key_1.png` bottom box shows curly-`5` with bar for `ss` | `esser` uses a tall looped `b` with wide horizontal top crossbar for `ss` | **Key-table variant note** (clearly reads `ss` per interlinear *esser*, but differs in form from the `5`-based `ss` glyph pictured in `key_1.png`). |
| f. 9r, line 5 | `absolutioni` | Ends with `δ` (`i`) → `absolutioni` | **Confirmed** (matches `readable.md`). |

## Overall verdict

**Confirmed (with minor formatting/spelling notes and two key-table variant gaps).** Independent blind transcription of all 9 cipher lines on ff. 9r and 10r confirms George Lasry's reconstructed key and deciphered reading in substance across both folios. We did **not** modify `readable.md`, `key_1.png`, `NOTES.md` prior sections, or any existing score.

## Transcription doubts

- Anonymous BnF OpenAPI IIIF v3 returned 50% scale (`3709 × 2722` / `3709 × 2727`) rather than full native `7419`-px width; fine hairline strokes (especially slashed ovals for `e`/`i`/`l` and narrow `a`/`d`/`δ` stems) can be harder to separate without 100% scale.
- **15 blind tokens were marked `?`** (11 on f. 9r, 4 on f. 10r):
  - `f9r_L1`: `n?` (final sign of `serr`, cursive `n`/`r` pair).
  - `f9r_L2`: `2?` (under ink blot/interlinear *Spagnoli*), `y?` (×2), `p+~?` (thick overbar flourish confirmed as `ll` ligature on zoom), `v?`, `t?`.
  - `f9r_L3`: `3x?` (crossed `3`-like glyph after `t o`).
  - `f9r_L4`: `longs?` (partially obscured by interlinear *se li faccia*), `e?` (small curved loop in `durezza`).
  - `f9r_L5`: `z?` (confirmed as `u/v` row 2 in `absolutioni`).
  - `f10r_L1`: `p+?` (slashed stem in `fatta`, partially covered by interlinear descender).
  - `f10r_L2`: `3y?` (opening `p` of `prolungare`, touched by descender of *prolongare*).
  - `f10r_L3`: `y?` (first `r` of `star`), `mu?` (in `asoluto`).
- **f. 9v** (20 cipher lines) was **not** blind-transcribed in this verification pass.
