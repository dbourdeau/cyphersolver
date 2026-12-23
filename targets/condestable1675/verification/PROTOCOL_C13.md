# Held-out test C13, the Constable's cipher: written before key v10 is built and before any page of the fragments is fetched or opened

22 Dec 2026 (about 03:35 UTC), lead agent (Claude Opus 5.5), eighth Villahermosa round, working for Andrew Beling. Local only.

## Inventario check (done before this protocol)
All items of Inventario VII (Mss/2408-2415) with "tradu" were listed with "El mismo" resolved to its writer
(`../inventario_translated.tsv`). Constable items with a translation of the time not yet in any key: Mss/2411 no. 18 (8 Sep 1676,
fol. 73, "fragmentos en cifra traducidos"), Mss/2414 no. 37 (13 Mar 1675, fol. 99, "fragmentos en cifra traducidos"), Mss/2414 no. 79
(3 Jul 1675, fol. 243, "un fragmento en cifra traducido"). The 13 Jan 1677 letter (no. 210, held-out C12) is now free for training.

## Held-out passage (fixed now)
**Mss/2414 no. 37** (13 Mar 1675; vol. 7, f. 99 = about image 102 R), all its cipher fragments, against their translation of the time.
The lead transcribes the cipher by shape, hashes and stamps it before the translation is read. If the translation is written beside or
between the cipher lines so that the cipher cannot be transcribed without reading it, no. 37 cannot be held out: then **Mss/2414 no. 79**
(3 Jul 1675, f. 243) is the held-out under the same rule; if both fail that condition, or the chosen fragment has fewer than 40 groups, C13
is reported as not run and key v10 is not counted. Mss/2411 no. 18 (8 Sep 1676) has its translation in the margin (seen at viewing size in
round 7), so it can only be training.

## Key v10
Training: the key v9 pairs + the C12 letter (13 Jan 1677) + whichever fragments are not held out. Same procedure as key v9 (EM seeded with
key v9, LMAX 8, P0 0.2, 40 iterations; majority Viterbi segment; curation rules of PROTOCOL_C11). Frozen and stamped before the held-out
translation is read.

## Metric and pass rule (as C1-C12)
`tools/holdout/measure.py`, metric `char`, 200 shuffled-key controls, seed 16750313. Pass = score >= 0.70 and >= best control + 0.30. One
measurement. A fragment test is short; its score is reported as it comes. **Key v10 replaces key v9 as the counted key only if C13 passes
and the recount of the thirteen letters with key v10 is higher than with key v9; otherwise key v9 stays and this is said.**
