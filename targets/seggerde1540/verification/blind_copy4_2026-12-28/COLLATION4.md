# Four-way collation of the cipher passages of images 35, 46 and 47, 28 December 2026

**The fourth copy.** On 28 December 2026 an AI agent with no repository access, no key and no sight of the other three
copies copied the cipher stretches of Arcinsys images 35 (May passage, f. 18r), 46 and 47 (R11-R19, ff. 24v-25r) in
sign labels of its own (31 labels between S1 and S35; S14, S28, S31 and S34 unused), and was told to keep look-alike
signs apart. Its files are `copy_35.txt`, `copy_46.txt`, `copy_47.txt`, `SIGNS.md` and `README.txt` in this folder,
not edited. Its line numbers are ours (35 ll. 13-14; 46 ll. 7-18; 47 ll. 16 and 28-30). It lists 13 pairs as "maybe
same", kept apart with the stroke difference it saw, and marks 9 signs with "?" or "a/b?". Its labels are not those
of copies 2 or 3. R01-R10 (images 41-44) were not copied again.

**The other copies.** Copy 1: `../../frozen/transcription-juillet.tsv` and `../../frozen/transcription-mai.tsv`
(key-aware, 22 and 25 Dec 2026). Copy 2: `../blind_copy_2026-12-25/` (blind, labels S1-S25, `collate.py`). Copy 3:
`../blind_copy3_2026-12-28/` (blind, labels S1-S29, `collate3.py`). `collate4.py` (output `result_collation4.txt`)
imports the alignment, mapping test, doubts and leave-one-out reading of copies 2 and 3 from those scripts
unchanged (`collate3.py` was refactored on 28 Dec 2026 so that its two reading functions and its aligner can be
called from outside; its output `result_collation3.txt` is unchanged), aligns copy 4 with copy 1 run by run in the same
way, and classes every sign of copy 1 four ways.

## Label mapping of copy 4

Built from the aligned sequences (places not next to a sign one copy lacks and doubted in no copy) and checked against
the descriptions in its `SIGNS.md`. Not signs: S1 (the "+" before the May passage, which its README calls a likely
reference mark) and S21 (free dots between the s signs of the May passage, which copy 1 treats as points).
Compounds: S17+S18 (flat z joined to an e-loop, "usually joined to S18") and S33+S18 (small r before the e-loop, once).

| Our sign (key) | Copy 4 unit (its SIGNS.md) | Places | Copy 3 | Copy 2 |
|---|---|---|---|---|
| 4 (a) | S6 four-like; S23 double-barred four once (*sachen*) | 12 + 1 | S6 | S7 |
| Cb (b) | S25 double C | 8 | S24 | S19 |
| 7 (c) | S11 "one" (short flag) and S10 seven, no dot | 4 + 3 | S10 | S12 |
| pi (d) | S2 pi-like | 6 | S2 | S2 |
| Qe (e) | S3 phi/p-like; S22 hooked phi | 29 + 6 | S3 | S3 |
| sig (f) | S16 delta | 9 | S14 | S16 |
| Hg (g) | S17+S18 flat z + e-loop | 10 | S15+S16 | S10+S17 |
| th (h) | S12 theta-like (and S5 once, *holen*) | 9 (+1) | S11 | S13 |
| ell (i) | S7 C with loop | 16 | S7 | S8 |
| Kk (k) | **S5 large S** | 4 | S5 | S5 (shared with w and h) |
| beta (l) | S19 eszett | 6 | S21 | S18 |
| phi (m) | S4 barred descender (and once for l, *holen*) | 6 (+1) | S26, S4 | S4 |
| En (n) | S20 dot-seven; S35 two-tick seven once | 24 + 1 | S17+S10 | S11 |
| Fo (o) | S15 alpha | 7 | S13 | S15 |
| 2 (r) | S9 small two; S17 alone twice (*widerabgreiffung*, *gebhart*) | 10 + 2 | S9 | S10 |
| 5 (s) | S8 five | 14 | S8 | S9 |
| 9 (t) | S13 nine | 17 | S12 | S14 |
| 3 (u) | S27 three; S26 three with tail | 4 + 2 | S25 | S20 |
| Delta (v) | S30 delta triangle; S32 blob once (*vberfeld*) | 4 + 1 | S27 | S24 |
| xi (w) | **S24 tall S with a crossbar** (*widerabgreiffung*), **S29 brace** (*wenig*), once each | 1 + 1 | S23 | S5 (shared) |
| Hz (z) | S33+S18 small r + e-loop once (*zerung*) | 1 | (S15+S16?) | (S10+S17) |

Like copy 3, copy 4 **keeps k (S5, four places) apart from w**; it gives each of the two w places a label of its own
(S24 and S29), so neither has another place, and leave one out gives them no value. Its z of *zerung* (S33+S18) is
also a unit with one place: no value. No unit of copy 4 is a merge.

**Doubt.** Copies 1-3: as in `collate3.py` (copy 1 its frozen headers and NOTES "Transcription doubts"; copy 2 a "?" or
"a/b?" and its reading of a "maybe same" pair at issue; copy 3 a "?" or "a/b?"). Copy 4: a "?" or "a/b?" mark (9
signs). Its "maybe same" notes are pairs it kept apart with a stroke difference seen; they are not counted as doubts.

**Leave one out.** The value of a copy-4 unit at a place comes from its other undoubted places, so that no place
settles itself (as for copy 3).

## Rule (set on 28 Dec 2026 by this project's session, under the maintainer's delegation of 20 Dec 2026; extended to four copies, as for delmonte1672)

A place where copies 1 and 2 agree undoubted is settled; a disagreement or doubt brought in by copy 3 or copy 4 alone
does not unsettle it. A place where copies 1 and 2 differ, or where either doubts, is settled when at least two copies
read it undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a hole
(unsettled). A word is sure when every one of its signs is settled in one of these ways and the settled signs give the
word by the key (for a word that was a hole, the sign the word needs). A place settled with another value leaves its
word a hole. Nothing is settled by a look at the image or by the decode.

## Places (236 signs of copy 1 in R11-R19 and M1-M2)

| Class | Places |
|---|---|
| agree4 (all four copies agree undoubted) | 184 |
| agreed undoubted by copies 1 and 2, copy 3 or 4 differs, doubts or gives no value (still settled) | 27 |
| settled (two or more copies agree undoubted, no other reading has as many) | 18 |
| unsettled | 7 |

Against the three-way rule, 8 places move from unsettled to settled and none from settled to unsettled.

**Settled (18).** As after three copies (10): *knecht*, *kuntschafft*, *schencken*, May *kaiser* (the k: copies 1, 3
and 4); *widerabgreiffung* signs 6-7 (a, b; copy 2 has an extra sign beside them); *bur[g]er* signs 3 and 6 (r);
*holen* sign 3 (copies 2, 3 and 4 read m for copy 1's l: settled as m, so the word is not *holen*); *aig[en]* sign 4
(n). Newly settled (8): *gar* sign 1 (g: copies 1 and 4; copy 2 r); *furstentumb* sign 9 (u: copies 1 and 4; copy 3
s); *betretten* sign 1 (b: copies 1 and 4; copies 2 and 3 doubted); *stetten* sign 3 (e: copies 1 and 4; copy 3 a);
*[J]ost* sign 1 (i: copies 3 and 4; copy 1 b doubted, copy 2's i is a reading of its "maybe same" pair at issue);
May *[n]icht* sign 1 (c: copies 3 and 4, both a 7 without a dot; the word needs n, so it stays a hole);
*a[n][g]elegen* sign 3 (g: copies 2 and 4; copy 1 z doubted); *aig[en]* sign 5 (e: copies 2 and 4; copy 1 t
doubted).

**Unsettled (7).** *widerabgreiffung* sign 1 (w: copy 2 merged, copies 3 and 4 a label with no other place);
*bur[g]er* sign 4 (g only in copy 4 undoubted; copies 2 and 3 doubted, copy 1 r doubted); *holen* sign 1 (copy 1 h,
copy 2 merged, copy 3 f, copy 4 k: no reading twice); *wenig* sign 1 (copy 3 doubted, copy 4 a label with no other
place); *vberfeld* sign 1 (copies 2 and 3 doubted, copy 4 a label with no other place); *zerung* sign 1 (copy 1 z,
copy 2 g, copy 3 doubted, copy 4 a label with no other place); May *a[n][g]elegen* sign 2 (copies 1-3 doubted, copy 4
S20? doubted).

**Brought in by copy 3 or 4 alone (27 places, still settled).** Where copies 1 and 2 agree undoubted, copy 3 or copy 4
doubts, reads otherwise or uses a label with no other place: the 19 places of copy 3 listed in
`../blind_copy3_2026-12-28/COLLATION3.md`, and in copy 4 the doubted r of *furstentumb* (S9?), the doubted n of
*betretten* (S20?), the doubted e of *bleiben*, *schencken* (S22?) and *zerung* (S3/S22?), the doubted b and g of
*vmbligenden* (S25?, S17?+S18), the doubted u of *zerung* (S26/S27?), the S35 of *monnichhausen* and the S23 of
*sachen* (labels with no other place). At none of these places do copies 3 and 4 agree on another reading; none is
unsettled by them.

## Words (R11-R19 and May)

**Become sure (6):** July *gar*, *furstentumb*, *betretten*, *stetten*, *[J]ost* (Iost, by the key: the i sign); May
*aig[en]* (aigne, by the key: n and e, "own", beside the margin's "aigen"). No word that was sure after three copies
becomes a hole.

**Stay holes (8):** July *widerabgreiffung* (its w), *bur[g]er* (its g), *holen* (copy 4 reads *komen* by the key;
copies 2-4 read m for its l; its first sign is h, f or k, no reading in two copies), *wenig* (its w), *vberfeld* (its v), *zerung* (its z);
May *[n]icht* (its first sign settled as c), *a[n][g]elegen* (its n).

The w/k words: *knecht*, *kuntschafft*, *schencken* and *kaiser* stay sure (k in copies 1, 3 and 4); *wenig* and
*widerabgreiffung* stay holes (w: copies 3 and 4 give it a label apart from k, but each a label with one place only);
*holen* stays a hole.

| | After three copies | After four copies |
|---|---|---|
| July, R11-R19 (four copies) | 17 of 28 | 22 of 28 |
| July, R01-R10 (one copy) | 28 of 32 | 28 of 32 (unchanged) |
| **July letter** | **45 of 60 (0.750)** | **50 of 60 (0.833)** |
| **May passage** | **7 of 10 (0.700)** | **8 of 10 (0.800)** |
| **Both** | **52 of 70 (0.743)** | **58 of 70 (0.829)** |
