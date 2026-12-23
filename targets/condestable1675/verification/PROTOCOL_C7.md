# Held-out tests C7 and C8, the Constable's cipher of 1673-1675: written before key v5 is built and before the held-out pages are fetched

Written 20 Dec 2026 (about 23:12 UTC) by the lead AI agent (Claude Opus 5.5) of the third Villahermosa FINISH round,
working for Andrew Beling. Local only.

## What is tested
- **C7:** `key_v5.tsv` = the key v3/v4 procedure (`em_align2.py`, `key_build/seed.json`, LMAX 4, null prior 0.2,
  40 iterations; each code's value its majority Viterbi segment) run on the key v4 pairs (`key_build/pairs_v4.json`)
  plus the 10 Apr 1675 letter (the C5/C6 held-out files `holdout_v5.txt` against `reference_v5.txt`, with the heading
  "Excelentisimo senor" removed from the reference), with the naming rule `NAMING_RULE_jf.md` (j = f) applied to every
  pair. No other text is used.
- **C8:** `key_v4.tsv` (stamped 20 Dec 2026 21:26:24 UTC), unchanged, on the same passage (j = f applied to the held-out,
  so that key v4's own `f` value is used; key v4's separate `j` code is then unused).

## Held-out passage (fixed now)
Every legible cipher group covered by the translation of the time in Inventario general de manuscritos, vol. VII,
Mss/2414 **no. 50**: the Constable of Castile, Madrid 27 March 1675, "en cifra con su traducción", fol. 135 (volume 7
image 138 right = f. 135r by the volume's folio map). No agent of this project has fetched or seen volume 7 images
134-145 (checked against `sources/raw/` today). They will be fetched one page at a time, at least 5 s apart, from image
138 onward until the cipher and its translation are found. The reference is the translation of the time, in the order
of the cipher, without the heading and the subscription. If the cipher is not in the Constable's system, the translation
does not render it, or fewer than 40 groups remain, C7 and C8 are reported as not run and no passage is substituted.
Fallback fixed now only for the case that no. 50 is not on images 134-145: no. 160 (10 Mar 1677, fol. 495).

Steps: two readers (pivot reader Z, a helper AI agent blind to every key, decode and reading; reader 2 the lead agent,
who built key v5, shapes only, no decode before the freeze); disputes settled on the image under the rule of
`SETTLE_RULE_0410.md` (in `../m1675/`), j = f applied; freeze (sha256 manifest), FreeTSA stamp; one measurement each,
seeds 16750327 (C7) and 16750328 (C8).

## Metric and pass rule (as C1-C6)
Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**. A fail is reported first.

## What a pass allows (fixed now)
If C7 passes, the 13 Sep 1673 letter is decoded with key v5 and re-judged word by word where key v5 differs from key v3
(the counted key); the key v5 count replaces the key v3 count only if it is not lower. If C7 fails, key v3 stays counted.
