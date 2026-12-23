# Held-out tests C5 and C6, the Constable of Castile's cipher (written before key v4 is built and before any held-out page is fetched)

20 Dec 2026, lead agent of the second Villahermosa FINISH follow-up (Claude Opus 5.5), for Andrew Beling. Local only.

## Key v4 (built after this file is stamped)
Pairs: `key_build/pairs_v3.json` (the key v3 pairs: 11 Sep 1675, 9 Oct 1675, 25 Oct 1673) + the C3 held-out (the 25 Oct
1673 postscript: `holdout_v3.txt` without `|` and `?`, against `reference_v3.txt`) + the C4 held-out (9 May 1674:
`holdout_v4.txt` without `|` and `?`, against `reference_v4.txt`). Procedure of key v3 unchanged (`scripts/em_align2.py`,
SEED `key_build/seed.json`, LMAX 4, P0 0.2, 40 iterations; `scripts/key_from_viterbi.py`; each code's majority Viterbi
segment). Frozen as `key_v4.tsv` with `key_v4_table.tsv`.

## Held-out letter (fixed now)
Inventario VII, Mss/2414 no. 59: the Constable, Madrid, 10 April 1675, "en cifra, con su traducción" (fol. 181), BNE Digital
volume 7 (`2b5b7bdd-08b6-420d-b885-c8aef73140c3`), pages to be found by the folio stamps. Every legible cipher group that
the translation renders, against that translation, paired by `scripts/letter_pair.py` of monterrey1674 (the cipher letter's
own clear passages dropped and the matching words removed from the translation). If no. 59 cannot be fetched, or its
translation is not found, or fewer than 150 groups are covered, the held-out is Mss/2414 no. 50 (27 March 1675, "en
cifra con su traducción", fol. 135) by the same rules; if neither, C5 and C6 are reported as not run.

## Readers
The cipher and the translation are transcribed by the lead agent (shapes only; it has built key v4 but does not open
it or any decode until the held-out files are frozen) and, if a helper is free, by a blind helper (pivot). Differences
are settled on the image under the rule of `transcription/SETTLE_RULE_0703.md` of monterrey1675 (pivot stands unless the
crop clearly shows the other reading) before any decode. With one reader only, that reader's text stands.

## Tests (each measured once)
- **C5:** key v3 (frozen 6 Dec 2026) unchanged, seed 16750410.
- **C6:** key v4, seed 16750411.
Metric char (upstream `tools/holdout/measure.py`); pass = score >= 0.70 and >= best of 200 shuffled-key controls + 0.30.

## Use
If C6 passes and scores at least C5, the 13 Sep 1673 letter is decoded with key v4 and re-read (W4 method: start from
the key v3 reading, change only what key v4 changes); the counted reading is whichever of key v3 and key v4 gives more
strict words over the letter. Otherwise key v3 stays.
