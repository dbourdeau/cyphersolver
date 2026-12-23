# Independent Blind Verification — `colbert1650` (`clair460-0809sept1650`)

**Date:** 22 December 2026
**Verifier:** Jakub Frąckiewicz (`kubafracek`)
**Scope:** Full cipher run check of the 8/9 September 1650 relation (`cvg/0809sept/cipher_v1.tsv`, 32 runs, 370 tokens; pp. 95–100, BnF Clairambault 460). The 12 September 1650 relation (`clair460-12sept1650`, pp. 136–140, views `f72–f76`) was not re-transcribed in this pass.

## Source & Archive Credit
- **Archive:** Bibliothèque nationale de France, Département des manuscrits, **Clairambault 460**, pp. 95–101 (cipher on pp. 95–98 and 100).
- **Gallica:** https://gallica.bnf.fr/ark:/12148/btv1b90007103 (views `f53–f56`).
- **OpenAPI IIIF v3 images fetched for this verification (GET only, stored outside git):**
  - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90007103/f53/full/max/0/default.jpg` (3379×2715 px)
  - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90007103/f54/full/max/0/default.jpg` (3379×2715 px)
  - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90007103/f55/full/max/0/default.jpg` (3375×2715 px)
  - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90007103/f56/full/max/0/default.jpg` (3378×2712 px)

## Disclosure & Blind-Order Caveat
- **AI disclosure:** AI-assisted verification performed with `Gemini Helium High` (orchestrated by `Gemini Neon`); **no human palaeographer check**.
- **Blind-order caveat:** All cipher runs on views `f53–f56` were transcribed from cropped OpenAPI IIIF strips *before* `targets/colbert1650/` was added to the sparse checkout or opened. However, the blind order rests on our own record, because the LF SHA-256 digest below is first published together with the verification result in this PR.

## Frozen Blind Artifact
- File: `targets/colbert1650/verification_kubafracek/blind_transcription.txt` (protected with `.gitattributes`: `blind_transcription.txt -text`).
- Size: 2,285 bytes, Unix LF (`\n`) line endings, 35 labeled fragments, 436 single-glyph tokens (24 marked `?`).
- **LF SHA-256:** `ed63a67f8f895e517ae277afe02162dd51bc4b79f3ea9a0cfe84ff17a40ebff4`

## Automated Comparison Results
Reproduced by `compare_blind_kubafracek.py` (stdlib only):

- **SHA-256 check:** exact match to frozen Phase 1 digest.
- **Exact aligned token match (attempted runs, 31 of 32, excl. missed `s096_l31`):** **318 / 366 = 86.89%**
- **Exact aligned token match (all 32 runs of `cvg/0809sept/cipher_v1.tsv`):** **318 / 370 = 85.95%**
- **Exact line matches (9 of 32 runs):** `s095_l05` (11/11), `s097_l12` (6/6), `s097_l13` (10/10), `s097_l14` (7/7), `s097_l24` (7/7), `s098_l27` (3/3), `s100_l07` (4/4), `s100_l15` (8/8), `s100_l25` (21/21).
- **Total diff hunks:** 36 (1 omitted line of 4 tokens + 35 notation/blind-slip hunks).

The comparison uses a single, transparent, context-free glyph bijection (`BLIND_SINGLE_MAP` + declared 2-digit/digraph pairings `BLIND_PAIR_MAP` with one deterministic guard so `m 7 2` pairs `72` rather than `mz 2`). No existing target files (`cipher_v1.tsv`, `transcription.txt`, `decryption.txt`, `key.json`, `words.tsv`, readings, translations, or counts) were modified.

## Visual Adjudication of Every Diff Hunk (4×–6× raw IIIF crops, no overlay)

| Run | Blind (raw) | Repo (`cipher_v1.tsv`) | Adjudication |
|---|---|---|---|
| `s095_l06` | `7` | `tt` | Blind slip: ink has small cross-stroke (`tt` = `g` in `agir`). |
| `s096_l31` | *(omitted)* | `df 8 ob ebar` | Phase 1 omission at bottom of p. 96 (`f54v`); clearly visible on raw 4× crop (`par S.E.`). |
| `s097_l06` | `d` | `?df` | Ambiguous ink: matches existing doubt (delta with unclear stroke in `entre[?p]rand`). Stays a hole. |
| `s097_l06` | `x? y m 2?` | `vz g mz` | Blind slip / split: 6× crop clearly shows `vz g mz` (`rand`). |
| `s097_l07` | `7 8` (→`78`) | `7b 8` | Blind notation collision: barred `7b` not separated from plain `7` in blind script (`faict`). |
| `s097_l07` | `z?` | `tt` | Blind slip: 6× crop confirms crossed `tt` (`g` in `charge`). |
| `s097_l08` | `5?` | `obq` | Blind notation: `5?` is the barred `5`/`3`-shape `obq` (`ayant`). |
| `s097_l10` | `7?` | `yb` | Blind notation: barred `y`-shape `yb` (`hier`). |
| `s097_l11` | `? ? ?` | `[del] ?yb` | Matches existing doubt: scribe's strikeout and touched sign. Stays unresolved. |
| `s097_l11` | `h?` | `?ob ?tt` | Matches existing doubt: two signs under a horizontal bar (`tal[?r][?g]on`). Stays unresolved. |
| `s097_l15` | `7` | `ubar 7b` | Blind slip: missed `ubar` (`le Roy`) as plain French `il`; `7b` = barred `7` (`fust`). |
| `s097_l15` | `4? 9?` | `A gs` | Blind slip: ink supports `A gs` (`en`). |
| `s097_l15` | `z` | `h` | Blind slip: 5× crop (`f54_ctx.png`) shows `df h d g x` (`point`). |
| `s097_l18` | `n 7 θ` | `mz vl` | Blind slip: 6× crop confirms `mz` (`d`) and looped `vl` (`u`) in `l'ad[?v]is`. |
| `s097_l19` | `7 5 3` (→`75 obq`) | `7b 53` | Blind split: ink shows `7b` (`f`) and digit pair `53` (`deffioit`). |
| `s097_l20` | `0 0` (→`oo`) | `o` | Blind pairing artifact: in `palluau` the two `o` signs are distinct (`o` + `8` + `o`). |
| `s097_l20` | `x?` | `al` | Blind slip: 4× crop confirms `al` (`e` in `plessis`). |
| `s097_l20` | `x` | `xc` | Blind notation: looped `xc` (`b` in `belliere`) written as plain `x`. |
| `s097_l21` | `x` | `xc` | Blind notation: looped `xc` (`b` in `lobseruer`) written as plain `x`. |
| `s098_l07` | `x̸?` | `tt` | Blind notation: 5× crop confirms crossed `tt` (`g` in `chagrin`). |
| `s098_l07` | `9` | `gs` | Blind notation: 5× crop confirms flat-topped `gs` (`n` in `chagrin`). |
| `s098_l26` | `4?` | `[..]` | Gutter clip: curved top of a `4`-like stroke peeks out before the binding shadow (`e[scrit]`). |
| `s100_l06` | `4` | `4^` | Blind slip: circumflex above `4` visible on raw scan (`sa`). |
| `s100_l14` | `i z` | `vz` | Blind slip: single `vz` glyph (`a` in `parle`). |
| `s100_l16` | `9` | `gs` | Blind notation: flat-topped `gs` (`n` in `gain`). |
| `s100_l16` | `7 8` (→`78`) | `7b 8` | Blind notation collision: barred `7b` not separated from plain `7` (`faire`). |
| `s100_l17` | `v?` | `sx` | Blind notation: `sx` (`s` in `pistolles`). |
| `s100_l18` | `7` | `7b` | Blind notation / matches doubt: joined loop `?7b` in `pr[?o]ffit`. Stays a hole. |
| `s100_l18` | `y 4 4` | `yb A [..]` | Blind slip + gutter clip: 6× crop confirms `yb A` with a `4` edge entering the gutter (`pie[ce]`). |
| `s100_l19` | *(missing)* | `o` | Blind slip: missed one oval in the three-oval group `oo o` (`qu` in `cinquante`). |
| `s100_l19` | `7` | `yb` | Blind notation: barred `y`-shape `yb` (`hui[c]t`). |
| `s100_l19` | `9` | `h` | Blind slip: 6× crop confirms `h` (`o` in `pour`). |
| `s100_l22` | *(missing)* | `o` | Blind slip: missed one oval in the three-oval group `oo o` (`qu` in `quatorze`). |
| `s100_l22` | `4` | `A` | Blind slip: crossed `4`/`A` (`e` in `quatorze`). |
| `s100_l23` | `y 8` | `yb 8b` | Blind notation: `yb` (`i`) and `8b` (`x`) in `six`. |
| `s100_l24` | `ð` | `d` | Blind slip: 6× crop clearly shows plain delta `d` with no diagonal slash (`ietter`). |

**Outcome:** **Zero genuine transcription errors found** in `cvg/0809sept/cipher_v1.tsv`. Every non-notation mismatch resolved in favour of the existing repository transcription on raw zoomed crops.

## Decode Replay Comparison
Replaying `cvg/key.json` on the repo transcription reproduces every line's expected plaintext cleanly (apart from the documented holes). Replaying the same key on the raw mapped blind transcript reproduces every exact line verbatim (e.g. `s095_l05`: `peyne de laisser`, `s097_l12`: `de cadillac`, `s097_l13`: `ce qui le mit dans un`, `s097_l14`: `chagrin`, `s097_l24`: `S.E. le chicane`, `s098_l27`: `cecy`, `s100_l07`: `tanque`, `s100_l15`: `par escus`, `s100_l25`: `dans le ridicule et dans le mespris`).

## Transcription doubts
- `s097_l06` (`?df`, `entre[?p]rand`): independently seen as ambiguous/delta-like without a clear slash; remains a hole (illegible).
- `s097_l11` (`[del] / ?yb / x 8 e ?ob ?tt h g`): independently flagged as struck out and barred (`? ? ?`, `h?`); remains unresolved (illegible).
- `s097_l20` (`belliere`) and `s097_l21` (`l'arrester`): independently read as `96` (`9 6`) in both positions, confirming the discrepancy with the November 1650 gloss (`96 = ra`) is in the key/usage, not a misread `97`.
- `s098_l26` (`A [..]`, `e[scrit]`) and `s100_l18` (`df yb A [..]`, `pie[ce]`): gutter clips confirmed on scans.
- `s100_l07` (`x 8 g 92`, `tanque`): all four signs independently read verbatim (4/4).
- `s100_l18` (`o ?7b 7b d x`, `pr[?o]ffit`): ambiguous joined circle/crossbar stem confirmed; remains a hole.
- `s100_l19` (`Zz o yb ?g x`, `hui[c]t`): confirmed as a clear closed `9` (`?g`), not `c` (`y`); writer's slip, remains a hole.
