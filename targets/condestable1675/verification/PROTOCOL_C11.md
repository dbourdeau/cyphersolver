# Held-out test C11, the Constable's cipher: written before key v8 is built and before the held-out cipher or its translation is transcribed

Written 21 Dec 2026 by the lead AI agent (Claude Opus 5.6) of the seventh Villahermosa round, working for Andrew Beling. Local only.

## Key tested: key v8
- **Training, all of it deciphered at the time:** the key v7 pairs (`pairs_v7.json`: 11 Sep, 9 Oct, 10 Apr, 27 Mar 1675, 25 Oct 1673 with its
  postscript, 9 May 1674), the former held-out C9 (17 Jun 1676, Mss/2411 no. 21), and the letters newly transcribed in this round:
  Mss/2411 no. 36 (30 Jan 1676, cipher ff. 139r-143r and postscript f. 143v, translation ff. 135r-138r), Mss/2411 no. 53 (11 Mar 1676, cipher
  ff. 218r-220r, translation ff. 221r-222r), Mss/2412 no. 24 (15 Jul 1676, cipher ff. 158r-159r, translation ff. 156r-157r), Mss/2413 no. 18
  (1 Jul 1676, cipher ff. 59r-60r, translation ff. 57r-58r) and, if its struck groups can be read, Mss/2411 no. 18 (8 Sep 1676, f. 73r-v, margin).
  Extents are corrected if the pages show otherwise. A letter that cannot be finished is left out and named.
- **Procedure.** The new cipher pages are transcribed by the lead by shape, each page saved before its translation page is opened. The monotone
  EM alignment of keys v3-v7 (`em_align2.py`), seeded with key v7, is run on all pairs with segments of up to 5 letters. Each code then gets one value
  under these rules, decided from the training alignment and its contexts only and listed in `v8/curation.tsv`:
  1. a value must be a segment the code received, or completes in context, in at least one training passage; no value is taken from a bare letter,
     from the held-out letter or from the sense of an undeciphered text;
  2. among attested segments the one that completes the words in most training occurrences is taken; where two spellings of one sound compete
     (b/v/u, c/z, i/y, j/x, ll) one normalised spelling is used;
  3. a code never seen in training gets no value. Codes whose value would follow only from the regular order of the nomenclator are listed apart
     (`v8/inferred.tsv`) and are not in key v8.
- Key v8 is frozen (sha256, FreeTSA stamp) before any decode of the held-out letter or of a bare letter.

## Held-out passage (fixed now)
The Constable to Villahermosa, Madrid 10 March 1677: Inventario VII, Mss/2414 **no. 160** ("en cifra, con su traducción", fol. 495). Cipher f. 495r from line 6
and f. 495v, to the end of cipher (volume 7 images 498 R, 499 L); translation of the time on the following leaves (images 500, 501). The lead has seen the top
half of f. 495r at 1.5x while testing the images (its first eight cipher lines) and no part of the translation. Blind reader V (one helper agent) transcribes
the cipher (pivot), then, after hashing it, the translation. The lead reads the cipher by shape and saves the file before opening V's.
Disputes: as C9 (`SETTLE_RULE_0617.md`): the pivot changes only where an enlarged crop clearly shows the other reading. If the cipher is not in this system, or
the translation does not render it, or fewer than 40 groups remain, the test is reported as not run and no other passage is substituted.
The reference is the translation of the cipher part only, normalised as in C7 and C9; clear openings and closes are left out as they stand in the cipher letter.
This letter is in a copyist's clean hand and is later than every training letter; a fail could mean a changed key as well as a bad key.

## Metric and pass rule (as C1-C9)
`tools/holdout/measure.py`, metric `char`, 200 shuffled-key controls, seed 16770310. **Pass = score >= 0.70 and >= best control + 0.30.** One measurement.

## What follows
- If C11 passes, key v8 is the counted key. The bare Constable letters are read with it, unchanged; words are counted by the conventions of the key v7 readings.
- **The recount of the four letters already counted is taken whichever way it moves** (defect 17 of the check of 21 Dec). If C11 fails, key v7 stays counted.
