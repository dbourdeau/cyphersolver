# Held-out tests M9 and M10, Monterrey's Madrid cipher of 1675: written before key v5 is built and before the held-out pages are fetched

Written 20 Dec 2026 (about 23:15 UTC) by the lead AI agent (Claude Opus 5.5) of the third Villahermosa FINISH round,
working for Andrew Beling. Local only.

## What is tested
- **M9:** `key_v4.tsv` (frozen and stamped 20 Dec 2026 19:48:15 UTC), unchanged.
- **M10:** `key_v5.tsv` = the key v4 procedure (`em_align2.py`, the 20 seeds of `key_build/seed.json`, LMAX 4, null
  prior 0.2, 40 iterations; each code's value its majority Viterbi segment; `LOST_n` tokens never enter the key) run on
  `key_build/pairs_v4.json` plus the two cipher stretches of Monterrey's letter of 10 Apr 1675 (Mss/2414 f. 171r l.12-25,
  f. 171v l.1-20, settled file `0410_cipher_settled.tsv`) against the translation of the time (f. 168r l.12-21,
  f. 168v l.3-17), as built by `build_pairs_v5.py`. No other text is used.

## Held-out passage (fixed now)
Every legible cipher group that the translation of the time covers in Inventario general de manuscritos, vol. VII,
Mss/2410 **no. 83**: Monterrey, Madrid 23 October 1675, "con un fragmento en cifra acompañado de su traducción", fol. 271.
It was named as the second letter of protocol v5 and was never fetched (BNE answered 503; the file requested as volume 3
page 271 on 20 Dec held page 71). No agent of this project has seen volume 3 images 268-275 (checked against
`sources/raw/` today). They will be fetched one page at a time, at least 5 s apart, from image 271 onward until the
fragment and its translation are found. The reference is the translation of the time, in the order of the cipher.
If the cipher is not in Monterrey's 1675 system, or the translation does not render it, or fewer than 40 groups remain,
M9 and M10 are reported as not run, and no other passage is substituted.

Steps after this protocol and key v5 are frozen and stamped:
1. Two readers transcribe the cipher groups and the translation. Reader 1 (pivot) is reader Z, a helper AI agent that has
   never seen any key, decode or reading of this cipher. Reader 2 is the lead agent, who built key v5 (disclosed: not
   blind to the key); it transcribes shapes only and does not decode before the freeze.
2. Disputes are settled on the image by the lead agent under the rule of `SETTLE_RULE_0410.md` (pivot stands unless the
   crop clearly shows the other reading; partly visible gutter groups read differently become `[lost]`), before any
   decode. Naming unified to the series' convention (p-shaped letter written g).
3. Freeze (sha256 manifest of protocol, keys, held-out, reference, readings), FreeTSA stamp, then one run of the
   upstream `tools/holdout/measure.py` logic for M9 (seed 16751023) and one for M10 (seed 16751024).

## Metric and pass rule (as M1-M8)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**. A fail is reported first
  and kept.

## What a pass allows (fixed now)
- If M10 passes, key v5 is used to re-read the bare letters of 14 Aug, 3 Jul and 17 Jul 1675: every group whose value
  differs between key v4 and key v5 is listed, and the word containing it in the existing key v4 reading is re-judged
  (strict, departure or unread, under `scripts/count_reading.py` rules). A letter's key v5 count replaces its key v4
  count only if it is not lower. If M10 fails, the key v4 readings stay counted.
- The 10 Apr 1675 letter itself is training material; it is not added to the counted documents by this test.
