# Visual Relabel Checks — `targets/baldovino1555` (#2345)

Every change between frozen Blind Pass 1 (`verification/holdout_v2_target2345.txt`, built mechanically from `blind_pass1_reader_a.txt`) and the final word table (`words_c678v_c679r.tsv`) falls into two explicitly separated categories:

## Part 1 — Visual Digit / Dot Relabels (8 tokens across 1,116 glyphs; each verified on 3x–6x crops of ASF 2000×2829 px DeepZoom images)

- `b 5 7` -> `b 37` (c. 678v L20, word 7 *et*) - read: Reader A/B had `57` (Reader A noted `[5/3?]`); checked: image `m443_c678v` (4x crop), curved double-belly `3` joined to diagonal `7`, no horizontal flat top bar of `5`; clearly `37` (`et`).
- `b 02 9` -> `b 02 59 9` (c. 678v L20, word 9 *cercato*, marked `AC`) - read: Reader A/B saw `b 02 9` at the inner binding gutter; checked: image `m443_c678v` (4x gutter crop), two descending tails (`59` + `9`) curve into the binding crease immediately after `02`; marked `AC` (gutter-affected) rather than pure `W`.
- `9 9 01 9` -> `29 9 01 9` (c. 679r L01, word 13 *poco*) - read: Reader A omitted the initial `2` after `12.`, reading `9 9 01 9`; checked: image `m443_c679r` (3x crop) and Blind Reader B (who already read `29 9 01 9` independently), clear arched `2` with flat base immediately before `9 9 01 9`.
- `b 59 03` -> `b 59 13` (c. 679r L01, word 19 *solamente*) - read: Reader A/B read `03` at line end; checked: image `m443_c679r` (4x crop), open vertical stroke `1` sweeping into `3` (not a closed oval `0`), clearly `13` (`e`).
- `b 19` -> `b 59` (c. 679r L03, word 30 *ostination*) - read: Reader A/B read `19` after `9 49 b`; checked: image `m443_c679r` (4x crop), distinct top-right horizontal hook and curved lower belly of `5` matching the adjacent `5` in `5 45`, clearly `59` (`t`).
- `b 12` -> `b 22.` (c. 679r L03, word 35 *che*) - read: Reader A/B read `12` (Reader B noted dot); checked: image `m443_c679r` (3x side-by-side crop against `12.` in L01 and P05), clear horizontal flat base on the first digit plus crisp overdot, matching `22.` (`che`) and distinct from straight-stem `12.`.
- `b 59 b 4 39` -> `b 59 04 39` (c. 679r L05, word 48 *star*) - read: Reader A read spurious `b 4 39` and Reader B read `4 39` (noting the descending stroke belonged to `4` on L04 above); checked: image `m443_c679r` (4x crop), crisp narrow closed oval `0` between `9` and `4`, with the line-above descender from L04 `4` crossing above `9`; clearly `04 39` (`ar`).
- `b 12.` -> `b 22.` (c. 679r P01, word 67 *che*) - read: Reader A/B read `12.` after `b 58.` (Reader A flagged narrow `[1./2.?]`); checked: image `m443_c679r` (3x crop), curved top arch and distinct horizontal flat base on the first digit identical to the following `2` plus crisp overdot; clearly `22.` (`che`).

*(One further glyph, `c. 679r L03` word 34 `b 42.` = Sanesi, kept the exact digits `42` and confirmed on 3x crop that the overdot sits squarely over `4`, distinguishing dotted `42.` = Sanesi from undotted `42` in L04, which is left as an explicit hole.)*

## Part 2 — Mechanical Boundary Re-Segmentations (ZERO raw digits changed)

In the 1555 short-vowel style, consecutive single-digit vowels `5` (`i`) + `9` (`o`) look identical as raw characters to `59` (`t`), and `3` (`e`) + `39` (`r`) look identical to `33` (`f`) + `9` (`o`). The key-blind DP tokenizer used to generate `verification/holdout_v2_target2345.txt` greedily preferred two-digit codes (`59`, `33`) and split the unwitnessed code `72` as `7 ?`. In the final word table, the following 16 occurrences are re-segmented without changing a single manuscript digit:

- **`59` -> `5 9` (`io`, 11 occurrences):** word 1 (`c678v_L20` *Ascanio*), word 27 (`c679r_L02` *prouisioni*), word 30 (`c679r_L03` *ostination*), word 43 (`c679r_L04` *aciòche*), word 78 (`c679r_P03` *Ambrosio*), word 85 (`c679r_P03` *prouisioni*), word 91 (`c679r_P04` *defension*), word 94 (`c679r_P04` *aciòche*), word 103 (`c679r_P06` *ostinatione*), word 117 (`c679r_P07` *Piombino*), word 128 (`c679r_P09` *Fiorenza*).
- **`33 9` -> `3 39` (`er`, 4 occurrences):** word 9 (`c678v_L20` *cercato*), word 22 (`c679r_L02` *uoler*), word 28 (`c679r_L03` *meter*), word 38 (`c679r_L04` *tener*).
- **`7 ?` -> `72` (1 occurrence):** word 74 (`c679r_P02` `[72]`, explicit unwitnessed nomenclator hole; both Blind Reader A and Blind Reader B already transcribed `b 72`).

## Part 3 — Preserved Manuscript Scribal Slip (NOT altered)

- `b 03 9` (c. 679r P01, word 62 *da [MS: do]*): checked on 3x crop; ink unequivocally shows `03 9` (`do`, long descender on `9`), a scribal slip for `03 02` (`da`). Kept verbatim as `03 9` -> `do` in `words_c678v_c679r.tsv` and counted as `S_slip`, NOT `W`.
