# Held-out test C12, the Constable's cipher: written before key v9 is built and before any page named here is fetched

22 Dec 2026 (about 01:10 UTC), lead agent (Claude Opus 5.5), eighth Villahermosa round, working for Andrew Beling. Local only.

## Key tested: key v9
- **Training, all of it deciphered at the time:** the key v8 pairs (`c1675/v8/pairs_v8.json`), the former held-out C11 (10 Mar 1677,
  Mss/2414 no. 160, `verification/holdout_v11.txt` / `reference_v11.txt`), and the letters with a translation of the time named in the
  Inventario and not yet used: Mss/2411 no. 2 (26 Feb 1676, translation f. 3r = vol. 4 image 5 R; cipher later in the volume),
  Mss/2412 no. 88 (29 Jul 1676, fol. 420), Mss/2414 no. 37 (13 Mar 1675, fol. 99, "fragmentos en cifra traducidos"). A letter
  that proves not to be in this cipher, or whose pages cannot be fetched, is left out and named.
- **Procedure.** Each new cipher page is transcribed by the lead by shape and hashed before its translation page is opened.
  The monotone EM alignment of keys v3-v8 (`em_align2.py`), seeded with key v8, 40 iterations, null prior 0.2, is run on all pairs,
  with segments of up to **8** letters (key v8 used 5; codes standing for whole words, such as 108, gan, nen, van, 81, 87, tros, bon,
  received truncated segments). Each code's value is its majority Viterbi segment; the curation rules of PROTOCOL_C11 apply
  unchanged (a value must be a segment the code received in training; no value from a bare letter, the held-out or sense; a code
  never seen in training gets no value). Key v9 is frozen (sha256, FreeTSA stamp) before the held-out cipher is decoded.

## Held-out passage (fixed now)
The Constable to Villahermosa, Madrid 13 January 1677: Inventario VII, Mss/2414 **no. 210** ("en cifra, con su traducción",
fol. 654; volume 7, where image N right is f. N-3 recto, so about image 657). The cipher part, against the translation of the time,
the part rendering the cipher only. The cipher is transcribed by the lead by shape and hashed and stamped before the translation page
is opened and before key v9 is frozen; a single reader (no blind helper in this step; stated as a limit). If the letter is not in
this cipher, has no translation of the time, or fewer than 40 groups, the test is reported as not run; no other passage is substituted.

## Metric and pass rule (as C1-C11)
`tools/holdout/measure.py`, metric `char`, 200 shuffled-key controls, seed 16770113. **Pass = score >= 0.70 and >= best control + 0.30.**
One measurement. If C12 fails, key v8 stays the counted key.

## What follows
If C12 passes, every counted bare letter is judged again against key v9 with `scripts/judge.py`, whichever way each count moves.
Values that would follow from sense alone are never counted.
