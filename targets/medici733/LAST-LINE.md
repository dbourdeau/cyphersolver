# A three-sign sequence on both faces of folio 741

The first three cipher signs on the last line of the verso occur together twice on the recto. The first sign is an upright at the right, with a short foot extending left and two dots to its left. Next comes a horizontal with two descending strokes, one oblique. The third is a horizontal ending in a right upright with a separate short bar above. All three include the same marks in the same places. Their values are unknown. [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

| Passage | First sign | Second sign | Third sign |
| --- | --- | --- | --- |
| Recto, cipher line 8 | r8.26 | r8.27 | r8.28 |
| Recto, cipher line 16 | r16.19 | r16.20 | r16.21 |
| Verso, cipher line 15 | v15.1 | v15.2 | v15.3 |

A bar between recto lines 15 and 16 could be counted on either line. At r15.17 it sits 32 pixels below the top of a corner, at y1116–17 in the native image. Compare the same underlined corner at r12.13, where the gap is 30–32 pixels. The two examples support assigning the bar to r15.17. The corner below it at r16.19 carries two dots on the left. A possible fourth dotted corner at r17.21 has a clear upper dot, but reverse writing obscures the lower one. It is still marked uncertain.

## Where the ink changes the count

On the last verso line, four more signs can be paired with existing exemplars. The right-terminal horizontal at v15.11 and the double cup at v15.12 match r16.21 and r6.20 respectively. The arm at v15.16 matches r4.2. At v15.24 the foreground cup and overbar match r1.18. The apparent second cup and two low uprights align with r16.3 on the reverse.

The putative sign v15.17 aligns with strokes of r16.12–13. Removing it leaves 26 candidate positions on this line. The ring at v15.18 is centered at x712 and the curled outline at v15.19 at x739. This preserves all subsequent position numbers. At v15.19 the curl, top, right side and part of the lower edge can be traced. One reader favored a bracket open on the left. Another could not distinguish that from a closed rectangle because the recto cup coincides with the left edge. Withdrawing this pairing also leaves the clearly closed rectangle at v10.23 without a confirmed second example. Other open questions, including the crossing at v15.20, are recorded against their coordinates. [Position-by-position decisions](last-line-review.tsv)

## Reproduce the comparison

In this directory, export the revised transcription and inspect the image coordinates with the existing scan tools. The first command needs only Python. For the image checks, fetch the scans with the local fetch-scans.sh script and pass their directory in place of SCANS.

```sh
python last_line.py > transcription-revised.tsv
python inspect_signs.py SCANS sequence.png r8.26 r8.27 r8.28 r16.19 r16.20 r16.21 v15.1 v15.2 v15.3
python inspect_signs.py SCANS bars.png --context r12.13 r15.17 r16.19 r16.21
python inspect_signs.py SCANS outlines.png --context v15.17 v15.18 v15.19 v10.23 v2.20
```

The first edition of this export (commit `174f1bbc`) contains 1,107 candidate positions over 38 cipher-bearing lines. Of these, 820 have been assigned to 92 repeated full shapes and 287 have a question mark. Some question marks mark clearly visible singletons. The original observations and confidence are preserved in their own columns so that readers can compare them with each later decision. OpenAI Codex (GPT-6) compared native crops, opposite-face images registered by reflection and two independent model readings of the disputed outline.

## A dotted corner followed by a zigzag

Three places on folio 741 have the same pair of signs. The first sign has its upright on the left, its foot pointing right and two vertically aligned dots below the corner. The second sign steps right, cuts back to the left and continues downward in a long stem. A separate model reading checked the corner and its dots against the registered opposite face before examining the following sign. The third signs diverge, even in the two places where their bodies resemble a seven. [Recto image](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [Verso image](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

| First sign | Zigzag | Next sign | Reading of the corner |
| --- | --- | --- | --- |
| r15.4 | r15.5 | Seven with two dots above | Clear |
| v8.1 | v8.2 | Seven with two dots below | Clear |
| v9.6 | v9.7 | Cup with a bar above | Clear |
| r13.19 | r13.20 | Crossed horizontal with upturned end | Probable. The upper dot intersects a stroke from the verso. |

The export assigns the first three corners to the family v8.1 and leaves r13.19 open. Each of the three assigned examples is followed by the zigzag r2.3. The zigzag itself occurs 19 times and has several other predecessors. For comparison, the foot at r23.19 points left even though it also has two dots below. The corner at r8.26 has its dots at the side. These differences matter when searching for the sequence.

Two further repeated shapes can now be traced. At r9.6, v9.11 and v10.4, two shallow dips sit between horizontal arms, with two upright ticks above. At r9.6 the recto ticks lie at x307–319. The apparent pair to their left is darker on the reverse. At r20.4 and v8.12 a plain curl opens left. The isolated point below r20.4 is about 13 pixels above the crown of the next line's ring, r21.5, and about 31 below the curl. The crossing at v8.19 leaves a possible third curl uncertain.

These and three assignments to existing families brought the transcription at `ce3a9604` to **831 of 1,107 positions assigned to 95 repeated shapes** over 38 lines. The 276 remaining question marks include singletons and disputed readings. The pair gives a constraint for testing a proposed key. Its plaintext value is unknown. [Coordinate decisions](last-line-review.tsv)

```sh
python last_line.py > transcription-revised.tsv
python inspect_signs.py SCANS dotted-corner.png --context r15.4 r15.5 r15.6 v8.1 v8.2 v8.3 v9.6 v9.7 v9.8 r13.19 r13.20 r13.21
python inspect_signs.py SCANS ticks.png --context r9.6 r10.6 v9.11 v10.4 r6.20
python inspect_signs.py SCANS curls.png --context r20.4 r21.5 v8.12 v8.19
```

## Two sign boundaries and a four-sign comparison

At r9.13–14 the horizontal extends to a short upright near x550, with two stacked dots below the bar. That is one foreground sign matching r15.16. A ring and two high ticks show through from v9.16 and v9.15. Immediately to its left, the apparent central downstroke at r9.12 belongs to the fork on v9.17, leaving a plain horizontal dash on the recto. At v7.2–3, the foreground horizontal continues out of the double curve. What looks like a separate terminal at v7.3 is the upright at r7.30 seen through the page. The coordinate export now omits r9.14 and v7.3, preserving the earlier IDs for looking up the scans. A separate model reader counted four foreground signs in each of the five-position spans r9.12–16 and v7.1–5. [Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

Recto r11.4–7 and verso v2.20–23 share four base shapes in order. The first, second and fourth signs also share their marks. The **third** has a short detached stroke above a bar with a right upright. At r11.6 the upper stroke is horizontal. At v2.22 it bends down to form a seven. This is a place to test whether a proposed key can account for two otherwise matching passages. The plaintext values of both marks are unknown.

Another apparent match shows the limit of filling gaps from context. At r9.30 and r19.14 the preceding sign and the next three signs are identical in the full transcription. Yet r9.30 has a closed ring with an overbar, while r19.14 has a long horizontal with a shorter stroke above its right half. The opposite face obscures their junction. The r19.14 position remains unassigned.

At commit `7d7ecc786` the export had **834 of 1,105 positions** in 95 repeated families, with 271 unassigned. To find the four-sign comparison, group fully classified passages of four by their base shapes, then compare the full sign families. Exactly one full sign differs in eight pairs of windows, including r11.4 and v2.20. The preceding edition had seven matching pairs among 375 fully classified windows. The only new pair among the 381 windows at that commit starts at r11.4 and v2.20. A separate enumeration reproduced both counts. Some windows overlap within longer repeated passages. Run these commands in the target directory.

```sh
python last_line.py | python one_mark.py
python inspect_signs.py SCANS boundaries.png --context r9.12 r9.13 r9.14 v9.15 v9.16 v9.17 v7.2 v7.3 r7.30
python inspect_signs.py SCANS marks.png r11.4 r11.5 r11.6 r11.7 v2.20 v2.21 v2.22 v2.23
python inspect_signs.py SCANS uncertain.png --context r9.30 r19.14
```

## Where two repeated passages end (11 December 2026)

Seven consecutive signs at the end of recto line 6 (r6.21–27) also appear on verso line 2 (v2.16–22). At the start of the next recto line, r7.1 has a long upright with a small loop to the right. At v2.23 the scribe drew a flat-topped arch with an overbar. Copying an eighth sign from the other passage would give the wrong shape. A reader working from the images found a second looped upright at r12.5. Both match the established examples r4.25 and v3.13. The transverse stroke at r7.1 is clearer on the reverse. At r8.16 one low crossbar belongs to the upright, as at v1.2. A second, shorter horizontal there shows through from the verso. [Folio 741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [Folio 741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

The same check settles the *start* of another repeat. The five signs at r10.25–29 recur at v5.13–17. At r10.24, immediately before them, the round stroke is open at the left, as at r4.12 and v8.12. The apparent knot closing the opening is stronger on the verso. At v5.12 a descending stroke passes through the bowl and projects below it. This distinguishes the two signs at the edge of the [five-sign passage](BASE-PASSAGES.md#a-twelve-sign-passage-across-the-first-line-break).

A fourth sign at r19.31 probably completes the match between r19.28–31 and v3.15–18. A slanted stroke crosses a horizontal and a shorter stroke descends farther right. The ink is faded where the reverse photograph ends partway across r19.31. The assignment retains the ledger’s medium confidence. At r12.32 the horizontal and its right upright are clear, but the ownership of two high spots remains uncertain. That sign stays open.

A reader also compared 36 shuffled crops with their aligned reverses, then checked the disputed marks in wider views. At r5.14 and r8.1 the same horizontal and right upright have a detached inverted T above them. The wider view shows two low spots to the right of the first sign. The upper spot is clearer on the verso and the lower spot on the recto. Their ownership could change the classification, so neither position receives a family on this evidence. Conversely, at r13.17 the lower horizontal survives comparison with the reverse. It completes the barred bracket also seen at v14.29, where the overbar lies farther to the right.

The [coordinate table](last-line-review.tsv) records **20 additional assignments**, bringing the export to **854 of 1,105 positions in 95 recurring sign families** with 251 unassigned. Among 661 within-line adjacencies with both signs assigned, none contains two identical full signs.

To inspect the repeat boundaries and the disputed marks, use the two archive scans verified by `source-images.sha256` in the target directory.

```sh
python inspect_signs.py SCANS loop.png --context r7.1 r12.5 r4.25 v3.13 v2.23 r8.16 v1.2
python inspect_signs.py SCANS curl.png --context r10.24 r4.12 v8.12 r20.4 v5.12
python inspect_signs.py SCANS edge.png --context r19.31 v3.18 r6.23 r12.32
python inspect_signs.py SCANS mark.png --context r5.14 r8.1
```

## Testing the repeats with transitions preserved

Run `python repeat_control.py` in this directory. In the reviewed
export, 33, 15, 7, 3 and 1 cross-face occurrence pairs match over
lengths three through seven, respectively. Those totals include
overlapping windows. Shuffling transitions within each short assigned
run leaves much of the original order intact. In particular, the
seven-sign repeat survives all 1,000 trials of that earlier control.

The wider control pools each face separately. It represents each
assigned run as a walk from and to a shared boundary. A randomized
Euler circuit preserves each directed sign pair, the run starts and
ends as multisets, and the number of runs. It can redistribute pairs
between runs, so run lengths and eligible window counts can change.
The script reports eligible counts alongside repeat counts to show
the size of this effect.

In 3,000 trials with seed 2395, the largest cross-face repeat counts
were 21, 5, 2, 1 and 0 for lengths three through seven. The mean
numbers of eligible seven-sign windows were 140.5 recto and 51.3
verso, against 146 and 55 in the manuscript transcription. This
shows that the cross-face repeats exceed this wider randomized
comparison even when adjacent sign counts are preserved. The sample
uses randomized edge order, with no assumption of a uniform draw from
all possible circuits. The transcription was partly revised using
the repeats themselves. The control does not infer a key or establish
a particular cipher system.

## A bar counted twice on recto line 8

At r8.24–25 the foreground horizontal continues from the oblique
crossing near x998 to the angular hook near x1026. The round shape
at the left and the dots below the hook have darker counterparts
on the verso. The joined silhouette agrees with r9.29 and r15.22.
The [review table](last-line-review.tsv) retains r8.25 as the
position identifier, centres the joined sign at x1012 and omits
r8.24 from the export. The next sign, r8.26, is a separate dotted
corner. [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

The matching four-sign context at r9.25–28 and v8.14–17 suggests
checking v8.18 against r9.29. Its initial diagonal crosses a
horizontal, but two darker perpendicular strokes on the reverse
obscure the terminal. I leave that family unassigned. Context
alone does not decide the form.

Run `python inspect_signs.py SCANS crop.png r8.24 r8.25 r8.26
r9.29 r15.22 v8.18` and `python last_line.py` from this directory.
The revised export assigns 855 of 1,104 positions to 95 recurring
families. The observed counts of exact cross-face repeats of
lengths three through seven stay at 33, 15, 7, 3 and 1. The
transition-preserving control still reaches none of them in
3,000 trials, with maxima of 21, 6, 3, 1 and 0.

## The plain ring on verso line 3

At v3.25 (x1060, y322), the small closed ring is darker on the verso.
The two spots above it align with the darker pair below the bar at
r2.2 on the recto. The spots also sit farther below r2.2 than the
top of that bar, as recorded in its shape description. The verso
ring matches the unmarked v2.28 and receives family r2.17.
The current export has 856 assignments in 1,104 positions.

The comparison leaves two other rings open. At v8.6 the reverse
shows a stronger angular box in the same area as the apparent ring.
At r8.29 the dark ring, inverted T above and two dots below are
separable on the recto, but no second ring with both marks has been
established. The inverted T and two low dots do accompany an
angular base at v6.6. That comparison supports the description of
the marks, without supplying a full ring family.

Reproduce the views with `python inspect_signs.py SCANS rings.png
--context v3.25 r2.2 v2.28 v8.6 r8.29 v6.6`. The coordinates refer
to the original archive scans. Replaying the shuffled comparison
leaves all five observed exact-repeat counts above their respective
control maxima.

At v10.8 (x432, y767), the low spot and adjacent short upright
coincide with the darker angular sign and its dots at r10.20.
The closed ring is stronger on the verso and fits the unmarked
family r2.17. At v1.8 the darker recto strokes run through the
interior of a foreground ring, but the closed outline and central
ink cannot yet be separated securely. At r12.19 the ring is clear
above a strip of reverse-side handwriting. The crowded lower
edge prevents ruling out a mark there. Both positions stay open.
The curl below r2.9 is darker on the recto, so it cannot be
grouped with the known ring bearing a curl above.

To check the new assignment, run `python inspect_signs.py SCANS
lower-ring.png v10.8 r10.20 r10.21 v2.28`. The export now assigns
857 of 1,104 positions.

## Two curled forms on the verso

At v1.23 (x961, y189), the left upright sends an arm to the right
and has a rising curl above it, as at r7.30. The oblique descending
below the arm coincides with darker recto writing. At v7.14
(x600, y590), the upright rises from a horizontal foot extending left,
and bears a rising curl above and to the right, as at r5.17. A
recto upright overlaps the right end of the foot. The assignment
at v7.14 is probable because of that overlap. At v1.26, only one
lower dot is clearly separable, so the sign stays outside the
family with two dots below.

Run `python inspect_signs.py SCANS curled.png v1.23 r7.30 v7.14
r5.17 v1.26 v3.5` to reproduce the comparison, and `python
last_line.py` for the resulting 859 assignments in 1,104 positions.

## A plain cross and a crossed seven on the verso

At v4.25 (x1048, y389), a long foreground horizontal crosses an
upright. The shorter line below it aligns with the lower edge of
the darker recto bracket. The remaining cross matches r1.3 and
v1.13. At v9.5 (x274, y701), the sign has an angular shoulder and
a projecting diagonal consistent with the crossed seven at
v3.14. The two low spots belong to the recto. The crossing is
less clear where the long reverse horizontal overlaps it, so
the latter assignment is provisional.

Run `python inspect_signs.py SCANS crossed.png --context v4.25
r1.3 v9.5 v3.14 r17.5` to compare both faces. The export now
assigns 861 of 1,104 positions. The observed cross-face repeat
counts are unchanged. In the rerun of `repeat_control.py`, one
of 3,000 controls reaches the observed count at length seven,
and none reaches the observed counts at lengths three to six.

## Two overbars visible through overlapping ink

At r13.26 (x1068, y956), a short foreground upright passes through
a horizontal below a detached overbar. A longer hooked stroke
belongs to the verso. The resulting form matches the overbarred
cross at r2.23. At v11.10 (x497, y831), the foreground horizontal
ends at a right upright and bears an overbar, as at r16.21.
The two upper ticks and the lower loop have darker recto
counterparts and were excluded.

The proposed pair of curled squares at v10.23 and v15.19 stays
open. At v10.23 the tall stroke along the square's left edge
continues into reverse-side ink. At v15.19 the visible lower box
and top strokes do not establish that same junction. The curl
alone is insufficient to pair them.

Run `python inspect_signs.py SCANS overbars.png --context
r13.26 r2.23 v11.10 r16.21 v10.23 v15.19` for the views.
The export now classifies 863 of 1,104 positions. The repeat
control reproduces the same observed counts, with one of 3,000
controls matching the length-seven count and none reaching the
counts at lengths three through six.
