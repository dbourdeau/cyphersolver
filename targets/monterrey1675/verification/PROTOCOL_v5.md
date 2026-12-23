# Held-out tests M5 and M6, Monterrey's Madrid cipher of 1675: written before key v4 is built and before the held-out pages are fetched

Written 20 Dec 2026 by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only.

## What is tested
- **M5:** `key_v3.tsv` (frozen and stamped 6 Dec 2026 02:28:10 UTC), unchanged.
- **M6:** `key_v4.tsv` = the same monotone EM alignment as keys v1-v3 (`em_align2.py`, the same 20 seeds of `key_build/seed.json`,
  LMAX 4, null prior 0.2, 40 iterations; each code's value its majority Viterbi segment; tokens `LOST_n` for groups lost
  at the gutter never enter the key) run on the key v3 pairs, plus the M3/M4 marginal clear of 8 May 1675 (f. 139v,
  burnt), plus the cipher stretches of 11 Sep and 9 Oct 1675 against their contemporary clear copies (Mss/2408
  ff. 115r-116r; Mss/2410 ff. 221r-222r), as listed in `copy_stretches.txt`. No other text is used.

## Held-out passage (fixed now)
Every legible cipher group that a translation of the time covers in two Monterrey letters listed in the printed Inventario
general de manuscritos, vol. VII, for Mss/2410: **no. 21** ("con fragmentos en cifra precedidos de su traducción", Madrid,
31 July 1675, fol. 69) and **no. 83** ("con un fragmento en cifra acompañado de su traducción", Madrid, 23 October 1675,
fol. 271). No agent of this project has fetched or seen these pages (checked against `sources/raw/` today: volume 3 images
69-75 and 268-275 were never fetched). They will be fetched one page at a time, at least 5 s apart. The reference is the
translation of the time, in the order of the cipher. If a letter's cipher is not in Monterrey's 1675 system, or its
translation does not render the cipher, that letter is dropped and the reason given; if fewer than 40 groups remain,
M5 and M6 are reported as not run, and no other passage is substituted.

Steps after this protocol and key v4 are frozen and stamped:
1. Two readers transcribe the cipher groups and the translation under the conventions of the earlier rounds. Reader 1
   (pivot) is a helper AI agent that has never seen any key, decode or reading of this cipher. Reader 2 is the lead
   agent, who built key v4 (disclosed: not blind to the key); it transcribes shapes only and does not decode before the freeze.
2. Disputes are settled on the image by the lead agent before any decode; where the image does not decide, the pivot stands.
3. Freeze (`tools/holdout/freeze.py`), FreeTSA stamp of the manifest, local commit, one run of `tools/holdout/measure.py`
   for PROTOCOL_v5.json (key v3) and one for PROTOCOL_v6.json (key v4).

## Metric and pass rule (as M1-M4)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seeds 16750731 (M5) and
  16750732 (M6). The score against the README's 0.85 is reported too. A fail is reported first and kept.
