# Three-way collation of the cipher passages of images 35, 46 and 47, 28 December 2026

**The third copy.** On 28 December 2026 an AI agent with no repository access, no key and no sight of the first two
copies copied the cipher stretches of Arcinsys images 35 (May passage, f. 18r), 46 and 47 (R11-R19, ff. 24v-25r) in
sign labels of its own, S1-S29, and was told to keep look-alike signs apart. Its files are `copy_35.txt`,
`copy_46.txt`, `copy_47.txt`, `SIGNS.md` and `README.txt` in this folder, not edited. Its image-35 lines 17-18 are our
ll. 13-14; its labels are not those of the second copy. R01-R10 (images 41-44) were not copied again.

**The other copies.** Copy 1: `../../frozen/transcription-juillet.tsv` and `../../frozen/transcription-mai.tsv`
(key-aware, 22 and 25 Dec 2026). Copy 2: `../blind_copy_2026-12-25/` (blind, labels S1-S25), aligned by its
`collate.py`, whose alignment and mapping are imported unchanged by `collate3.py` (`build()`; its output
`result_collation.txt` is unchanged).

`collate3.py` (output `result_collation3.txt`) aligns copy 3 with copy 1 run by run in the way `collate.py` aligned
copy 2, then classifies every sign of copy 1 three ways.

## Label mapping of copy 3

Built from the aligned sequences (places not next to a sign one copy lacks and doubted in no copy) and checked against
the descriptions in `SIGNS.md`. Not signs: S1 (the "+" reference mark), S22 (a free dash it calls "maybe a ligature
stroke") and a free dot S17 that is not followed by S10 (the dots after the s signs of the May passage, which copy 1
treats as points; one dot in R11 *widerabgreiffung*). Compounds: a dot or colon before the 7-like sign (S17+S10,
S18+S10) and the flat z with a following loop (S15+S16, S15+S20).

| Our sign (key) | Copy 3 unit (SIGNS.md) | Places | Copy 2 label |
|---|---|---|---|
| 4 (a) | S6 figure 4 | 13 (+1 e, *stetten*) | S7 |
| Cb (b) | S24 C with a bar on top | 5 | S19 |
| 7 (c) | S10 7-like, no dot | 6 | S12 |
| pi (d) | S2 pi | 6 | S2 |
| Qe (e) | S3 p/phi-like | 36 | S3 |
| sig (f) | S14 delta-like | 9 (+1 h, *holen*) | S16 |
| Hg (g) | S15+S16 flat z + e-loop; S15 alone 2 (and once r) | 8 + 2 | S10+S17 |
| th (h) | S11 theta | 9 | S13 |
| ell (i) | S7 double loop | 16 | S8 |
| Kk (k) | **S5 large S** | 4 | S5 (shared with w and h) |
| beta (l) | S21 eszett-like | 5 | S18 |
| phi (m) | S26 plain slanting stroke; S4 f-like once | 3 + 1 (+1 l, *holen*) | S4 |
| En (n) | S17+S10 dot + 7; S18+S10 colon + 7; S10 alone twice; S28 once | 18 + 2 + 2 + 1 | S11 |
| Fo (o) | S13 alpha | 7 | S15 |
| 2 (r) | S9 small 2 | 12 | S10 |
| 5 (s) | S8 figure 5 | 13 (+1 u, *furstentumb*) | S9 |
| 9 (t) | S12 figure 9 | 17 | S14 |
| 3 (u) | S25 figure 3 | 6 | S20 |
| Delta (v) | S27 delta | 4 | S24 |
| xi (w) | **S23 S with a bar across the top** | 1 | S5 (shared with k and h) |
| Hz (z) | (S15+S16?, doubted, *zerung*) | 0 | (S10+S17, *zerung*) |

Labels with no undoubted place, so no value: S15+S20 (*bur[g]er*, *wenig*, *a[n][g]elegen*, all doubted), S19
(*im*, doubted; *aig[en]* sign 5, a place copy 1 doubts), S20 alone (*bleiben*, doubted), S29 (*vberfeld*, doubted).
The point of the third copy is that it **keeps the k sign (S5) and the w sign (S23) apart**, which copy 2 did not (its
S5 covers both). Its README lists S23/S5 as a "maybe same" pair with a stroke difference seen (S23 has a bar across the
top), and the bar matches the ξ of the key sheet's w; S5 stands for k at all four of its undoubted places.

**Doubt.** Copy 1: its frozen headers and NOTES "Transcription doubts" (`FIRST_DOUBT` of `collate.py`). Copy 2: a "?"
or "a/b?" mark, and its reading of a pair that its SIGNS.md calls "maybe same" where copies 1 and 2 differ on that very
pair (the rule of 25 Dec 2026; its README calls S8/S19 and S11/S12 hard to separate at this resolution). Copy 3: a "?"
or "a/b?" mark. Copy 3's "maybe same" notes are recorded as pairs with a stroke difference seen and are kept apart at
each place; they are not counted as doubts, but a label standing for two signs of ours would be a merge (none is).

**Leave one out.** The value of a copy-3 label at a place comes from its other undoubted places, so that no place
settles itself. This takes the value from S23 in *widerabgreiffung* (its only place) and from S15 alone in *gar* (its
other places tie: g in *gebhart*, r in *widerabgreiffung*).

## Rule (set on 28 Dec 2026 by this project's session, under the maintainer's delegation of 20 Dec 2026)

A place where copies 1 and 2 differ, or where either doubts, is settled when copy 3 reads it undoubted and agrees with
an undoubted reading of copy 1 or copy 2, so that two of three copies agree undoubted; otherwise it stays a hole
(unsettled). A place where copies 1 and 2 agree undoubted stays settled whatever copy 3 reads: a disagreement brought
in by copy 3 alone does not unsettle it (two of three still agree). A word is sure when every one of its signs is
settled in one of these ways and the settled signs give the word by the key. Nothing is settled by a look at the image.

## Places (236 signs of copy 1 in R11-R19 and M1-M2)

| Class | Places |
|---|---|
| agree3 (all three copies agree undoubted) | 192 |
| agreed undoubted by copies 1 and 2, copy 3 differs, doubts or gives no value (still settled) | 19 |
| settled 2-of-3 | 10 |
| unsettled | 15 |

**Settled 2-of-3 (10).** *knecht*, *kuntschafft*, *schencken* and May *kaiser*: the k (copy 1 k, copy 2 S5 merged, copy
3 S5 = k). *widerabgreiffung* signs 6-7 (a, b): copy 2 has an extra sign beside them, copies 1 and 3 have none.
*bur[g]er* signs 3 and 6 (r; copy 1 doubts sign 3, copy 2 doubts sign 6). *holen* sign 3: copies 2 and 3 read m for
copy 1's l, so the place is settled as m and the word is not *holen*. *aig[en]* sign 4: n (copy 1 doubts it; copies 2
and 3 read n).

**Unsettled (15).** *widerabgreiffung* sign 1 (w: copy 2 merged, copy 3's S23 has no other place); *bur[g]er* sign 4
(copy 2 doubted, copy 3 S15+S20?, doubted); *holen* sign 1 (h, S5 merged, f: three readings); *gar* sign 1 (copy 2 r,
copy 3 S15 with tied other places); *wenig* sign 1 (copy 3 S5?, doubted); *furstentumb* sign 9 (copy 1 u, copy 2
S9/S20? doubted, copy 3 s); *betretten* sign 1 (copy 2 S19/S8?, copy 3 S7?, both doubted); *vberfeld* sign 1 (copy 2
S25?, copy 3 S29?, both doubted); *stetten* sign 3 (copy 2 S3?, doubted; copy 3 a); *zerung* sign 1 (copy 1 z, copy 2
g, copy 3 S15+S16? g, doubted); *[J]ost* sign 1 (copy 1 b, doubted; copies 2 and 3 read i, but copy 2's i is a reading
of its "maybe same" pair S8/S19 against copy 1's b, so it counts as doubted); May *[n]icht* sign 1 (copy 1 c, doubted;
copy 2 n, its "maybe same" pair at issue; copy 3 c, S10 without a dot); *a[n][g]elegen* sign 2 (copy 3 S17?+S10, the
dot doubted) and sign 3 (copy 1 z doubted, copy 2 g, copy 3 S15+S20, no value); *aig[en]* sign 5 (copy 1 t, doubted;
copy 2 e; copy 3 S19, no value).

**Brought in by copy 3 alone (19 places, still settled).** It doubts or reads otherwise, where copies 1 and 2 agree
undoubted: n read without its dot (S10) in *monnichhausen* and *seine*, the colon or doubted dot of n in *holen*,
*knecht*, *widerabgreiffung*, *monnichhausen* (its c), r or g as S15 alone in *widerabgreiffung* and *gebhart* (tied, no
value), S28 for n in *betretten*, the doubted m of *im* (S19?) and *vmbligenden* (S4?), the doubted b of *furstentumb*,
*vmbligenden* (S24?) and *bleiben* (S20?), the doubted g of *wenig* (S15+S20?), the doubted e of *dem* (S3?), the m of
*dem* (S4, which has no other undoubted place), the doubted s of *kaiser* (S8?) and the doubted l of *angelegen* (S21?). None of
these unsettles a place.

## Words (R11-R19 and May)

**Become sure (4):** July *knecht*, *kuntschafft*, *schencken*; May *kaiser*. No word that was sure after two copies
becomes a hole.

**Stay holes (14):** July *widerabgreiffung*, *bur[g]er*, *holen*, *gar*, *wenig*, *furstentumb*, *betretten*,
*vberfeld*, *stetten*, *zerung*, *[J]ost*; May *[n]icht*, *a[n][g]elegen*, *aig[en]*.

| | After two copies (25 Dec) | After three copies (28 Dec) |
|---|---|---|
| July, R11-R19 (three copies) | 14 of 28 | 17 of 28 |
| July, R01-R10 (one copy) | 28 of 32 | 28 of 32 (unchanged) |
| **July letter** | **42 of 60 (0.700)** | **45 of 60 (0.750)** |
| **May passage** | **6 of 10 (0.600)** | **7 of 10 (0.700)** |
| **Both** | **48 of 70 (0.686)** | **52 of 70 (0.743)** |

Were copy 2's i in *[J]ost* taken as undoubted (it carries no "?"), copies 2 and 3 would settle it and the total would
be 53 of 70 (0.757); it is not used. Either way the figure is under the 80% of the "read in part, open avenues" tier.
