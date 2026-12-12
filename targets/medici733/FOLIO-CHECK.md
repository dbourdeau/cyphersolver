# A barred curl on both faces of Medici 733

The [combined coordinate export](NOTES.md#combined-transcription-12-december-2026)
assigns 886 of 1,104 positions to 98 families. Counts with other
denominators below refer to earlier stages of the image review.

On folio 741, the scribe twice drew a rounded stroke opening to the left, with a short bar above it. One copy occurs at recto line 19, position 5. The other is across the sheet at verso line 9, position 2, outside the repeated passage that first drew attention to the recto sign. Both the curl and its bar are darker on the face being read. The second occurrence supports keeping this shape distinct when testing keys. Its sound or meaning remains unknown. [Florence archive record](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)

The three copies of the surrounding recto passage put different signs in the corresponding place. At r9.22 the opening points upward and there is a bar above it. At r19.5 the opening points left and the bar is visible. At v8.12 reverse ink overlaps the curl and a separate overbar is uncertain. A more angular sign at r15.1 also opens left and carries a bar, but its horizontal arms meet at a squared end. An independent model reading of the paired images grouped r19.5 with v9.2 before seeing the proposed match. [Earlier three-way comparison](three-way.tsv)

| Accepted family | Newly assigned positions | Diagnostic strokes |
| --- | --- | --- |
| Left-open curl with an overbar | r19.5, v9.2 | Single rounded lobe, open at left, separate bar above |
| Seven with two overbars | r14.25 | Both bars persist above the top stroke, as at v8.28 and r22.30 |
| Upright on a horizontal base with two dots below | r17.22 | Horizontal projects on both sides of the upright, dots stacked immediately below |
| Right-open bracket with an underline | v8.25, since withdrawn | The wider crop in the bracket review below shows a second detached mark above. |

The first edition of these additions brought coverage to **805 of 1,110 positions** in 90 families, with 512 of 692 positions classified on the recto and 293 of 418 on the verso. Of the 305 still open, r3.19 probably matches the dotted upright. Its second apparent upright is stronger on the reverse. At r5.21 and r23.28 the upper and lower marks resemble each other, but a stroke crosses the lower mark at r5.21. Neither comparison adds an assignment. [First-edition assignments](https://github.com/minimumnz/cyphersolver/blob/0336943c14a4414a00157eea1ea5ff8d058b7e3a/targets/medici733/folio-check.tsv)

## What precedes the loop with two ticks below?

Seven of the eight catalogued occurrences follow an upper-left corner. In three examples the corner carries a rising curl (r4.16, r15.8, v9.26). Three corners are plain (r15.26, v5.27, v14.19). At r11.21 the corner carries a small angular seven. The eighth loop, v2.7, follows a full-size seven with a detached bar at v2.6. Its top extends left from a descending stroke at the right. On r11.21 the large corner descends at the left and the small seven sits *above* it. The distinction survives comparison with the reverse.

The exception rules out requiring this particular corner before every instance of the loop. Whether the adjacent shapes encode separate values is still open. The eight were collected in part by looking for matching pairs, so seven in eight is a description of this transcription and should not be used to estimate a frequency for the remaining manuscript. [Corner observations](corner-check.tsv) · [Original concordance](concordance.tsv) · [Earlier additions](further-shapes.tsv)


## Squares, crossed stems and underlined brackets

The [last-line review](LAST-LINE.md) withdraws the v15.19 pairing below because the left edge coincides with a recto cup. The following paragraph records the earlier classification.

On 741v the writer twice draws a small closed square with a detached rising curl, at v10.23 and v15.19. The ink of the facing recto accounts for the apparent tall left side at v10.23 and for the crossed uprights immediately to the right of v15.19. The plain rectangle at r13.28 supplies a comparison. At r13.13 a straight overbar sits above a closed square. That possible third form still lacks a checked second occurrence. At v2.21 the stroke descends from the box itself and the high curl belongs to the preceding sign.

Two tall hooked stems at v1.2 and v4.1 share a short horizontal stroke through the lower stem. It is visible on the verso at both positions. At v4.1 a displaced bar is also visible on the registered reverse. The short bar distinguishes the pair from the ordinary looped stem at v3.13. Its position is part of the drawn base in the sign table.

Inspecting three rows together changes one earlier assignment. At v8.25 there is a short underline **and a detached inverted T above** a right-open bracket. At v7.6 both marks accompany a left-open bracket. The upper strokes are sharp on the verso, centered over the respective brackets, and separated from the complete signs on the line above. The previously proposed model for v8.25, r7.25, has only the underline. Its apparent upper-left dash is darker on the reverse. R11.18 also has the underline. V8.25 returns to the unclassified stream, and v7.6 stays open. The two brackets face opposite ways. Their matching arrangement of marks is evidence to preserve in testing future keys.

| Checked form | Newly included occurrences |
| --- | --- |
| Closed square with raised curl | v10.23, v15.19 |
| Looped stem crossed low | v1.2, v4.1 |
| Bowl with leftward foot, as at r10.18 | v5.24, v7.5 |
| Plain top bar with central downstroke, as at r7.29 | r10.7 |
| Plain ring, as at r2.17 | v2.26 |
| Left-open bracket with two dots beneath, as at r7.33 | r20.21, v4.6 |
| Seven with two dots above, as at r8.3 | r10.6 |

A separate model reader compared the native photographs and their registered reverses before seeing the proposed square, crossed-stem and bowl matches. Both readers withheld r11.15. The spots above its seven-like base continue toward the preceding row and are strong on both faces. At v2.26 the curved stroke above the ring is appreciably stronger on the recto. At revision `17ce4e1a`, the eleven additions and one withdrawal brought the classified stream to **815 of 1,110 positions in 92 repeated full-shape families**, 515 of 692 on the recto and 300 of 418 on the verso. The subsequent [doublet check](DOUBLETS.md) revised two boundaries on r12 and resolved v14.4. The identifications concern shapes only. [Current assignments](folio-check.tsv) · [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

## Reproduce from the archive scans

Download the scans with the existing script. The upper panel of each pair shows the numbered face and the lower panel shows the aligned opposite face. The original and 800-position editions remain available for the published solver trials.

```sh
sh fetch-scans.sh
python inspect_signs.py . curl.png r19.5 v9.2 r9.22 v8.12 r15.1
python inspect_signs.py . marks.png r14.25 v8.28 r17.22 v3.5 v8.25 r7.25
python inspect_signs.py . loop.png v2.6 v2.7 r11.21 r11.22
python inspect_signs.py . eight-loops.png --family r15.9
python inspect_signs.py . squares.png v10.23 v15.19 r13.28 r13.13 v2.21
python inspect_signs.py . stems.png v1.2 v4.1 v3.13
python inspect_signs.py . brackets.png v7.6 v8.25 r7.25 r11.18 --context
python sign_stream.py --latest > latest.tsv
```

### The pointed arch at v14.1

The best comparison for the first sign of verso line 14
is **r16.28**, already in the triangle-on-baseline family
represented by **r13.11**. Both have a pointed outline,
a horizontal projecting to the right, and a stroke
descending from the horizontal under the right side of
the peak. On the registered reverse the tall curving
line above v14.1 is darker than on the verso and does
not enter its classification. The lower dots near the
peaked form at v5.18 also have clearer counterparts on
the reverse. The squared junction at r19.28 remains
distinct. The triangle comparison adds one classified
position without extending the three-sign repeat.

Run `python inspect_signs.py /path/to/scans arches.png v14.1 r16.28 r13.11 v5.18 r19.28`
to view the foreground and aligned reverse together.
The latest ledger now covers **818 of 1,108** positions
in **93** full-form families.

### Two more peaked signs on the recto

At **r10.10** and **r11.17** the pointed outline rises
above a horizontal, as in **r13.11**. On r10.10 the
small loop under the horizontal is darker on the
registered reverse. At r11.17 the small strokes above
the sign align with the neighboring group to its left,
and there is no distinct detached mark over the peak.
The two recto positions join the unmarked triangle
family. The apparent triangle in the same area as
**r5.11** belongs to the reverse, where the peak of
**v5.18** is clear. The dark crossing at v6.21 remains
unresolved.

Run `python inspect_signs.py /path/to/scans arches.png --context r10.10 r11.17 r13.11 r5.11 v5.18 v6.21`.
After these checks the latest ledger covers **820 of
1,108** positions in **93** full-form families.

### The downward cup at r5.11

The mark at **r5.11** has its own foreground strokes:
a horizontal crossed by a short rising upright, with
an angular bowl below. The pointed outline rising on
the opposite face at v5.18 is a separate trace. The
rounded, smaller loop at r6.21 has no such upright.
R10.28 has a small rounded loop and two detached upper
ticks. R2.19 has a similar downward outline, but its two
uprights and dark overlap remain hard to separate across
the two scans. Record r5.11 as a singleton and leave
r2.19 unclassified. This raises the classified count to
**821 of 1,108**, in **94** full-form families.

Run `python inspect_signs.py /path/to/scans cups.png r5.11 r2.19 r6.21 r10.28 v5.18`
for the underlying comparison.

A direct comparison with the facing sign **v2.8**
clarifies the overlap at **r2.19**. The longer stroke
at the right of the recto crop, which crosses the
horizontal and continues below, is darkest when read
from the verso. The shorter upright to its left and
the downward angular bowl are clearer on the recto.
Those features reproduce the body of **r5.11**.
Assign r2.19 to that family provisionally, retaining
v2.8 as unresolved. The family now has two occurrences.
The latest ledger has **822 of 1,108** positions
classified in **94** full-form families.

Replay with `python inspect_signs.py /path/to/scans cups.png r2.19 v2.8 r5.11 v5.18`.

### The right-hand loop behind the angular cup

At **v2.8** the long stem continues down to the left
of the ink overlap, and the right-hand return is
visible next to the stem. The angular dark area
farther right coincides with the recto cup at r2.19.
The surviving verso strokes resemble **v3.3** and
**v3.23**, both in the right-loop family represented
by v3.13. The registered crop does not show the
distinct lower transverse bar seen in the crossed
examples v1.2 and v4.1. Assign v2.8 to v3.13
provisionally because the overlap obscures part
of its loop.

At **r12.5** the foreground also shows the tall
stem, right-hand loop and descender. The crossing
to its right belongs to the following sign. The
faint loops nearer its foot are darker on the
reverse. Assign r12.5 to the same family and retain
the more overlapped r17.13 as unclassified.
The ledger now covers **824 of 1,108** positions
in **94** families.

Run `python inspect_signs.py /path/to/scans loops.png v2.8 v3.3 v3.23 v1.2 v4.1 r12.5 r17.13`.

### Bare ring at v3.25

The ring at **v3.25** is stronger on the verso. The
pair of oblique dots above it is stronger on the
recto and sits directly under a dark recto corner.
On the verso that corner is a pale trace. This
placement and the change in contrast support
attributing the dots to the reverse. There is no
distinct foreground mark above the ring comparable
to the dot at v14.2. Assign v3.25 to the bare ring
represented by **r2.17** and also seen at v2.26.
The third sign of the proposed r12.5 / v3.23 repeat
is now classified as a different family on each
face. The latest ledger covers **825 of 1,108**
positions in **94** full-form families.

Run `python inspect_signs.py /path/to/scans rings.png --context v3.25 r2.17 v2.26 v14.2 r12.7`.

### The apparent upper ticks at r9.6

The two short strokes above **r9.6** coincide with
the upper ticks of the double cup **v9.22**, where
both ticks and the cup are darker. The two strokes
farther right belong to the next recto sign, **r9.7**,
and are darker on the recto. This distinguishes the
two pairs of ticks. A horizontal remains visible at
r9.6, but its lower contour overlaps the verso cup
and the low dot's attachment is unclear. Keep r9.6
unclassified. This rules out using the apparent
upper ticks as evidence for the marked loop family.
The written foreground still differs from the
descending corner at v2.6.

Run `python inspect_signs.py /path/to/scans loop.png r9.6 v9.22 r9.7 r6.21 v2.6`.

## Zigzag with two lower crossbars

At v3.27 two dark horizontal strokes cross the descending stem of
the angular zigzag. Both are stronger on the verso, and neither
coincides with a stronger recto stroke. Compare the unmarked r2.3
and v2.11 and the apparent cross-stroke at r14.5, which lines up
with stronger reverse ink. The lower turn at r8.16 is rounded and
crowded by reverse strokes. It remains open.

The neighboring family context predicts r7.27, a loop with a
long curved tail, whereas v3.27 has angular turns and the two
crossbars. The export requires two examples for each family.
Keep v3.27 open in that export until a second example is found.

```sh
python inspect_signs.py /path/to/scans zigzag.png v3.26 v3.27 r8.16 r2.3 r14.5 v2.11 r7.27
```

The wider crop of **r8.16** resolves the lowest bar. It extends
to the left and crosses the dark recto descender. The shorter
parallel strokes above it coincide with stronger verso ink.
The dark upright curves into a rounded right loop, as at
**v1.2** and **v4.1**, where a single low bar also crosses
the descender. Assign r8.16 provisionally to their family.
At **v10.12**, the dark stroke cluster lies directly over
strong recto ink, so its family remains open. No second
example of the angular form with two lower bars was found
among the compared signs.

```sh
python inspect_signs.py /path/to/scans crossed-loop.png --context r8.16 v3.27 v1.2 v4.1 v10.12
```

## Unbarred right loop at v14.25

In the wider crops the short mark above v14.25 and the
horizontal strokes across its middle coincide with darker
recto ink. The verso retains a rounded right loop and
descending stroke, as at v3.13 and v13.6. Assign it
provisionally to the v3.13 family. The following crossed
seven is already classified at v14.26. This gives a sixth
within-line occurrence of the two-sign sequence, after
r8.9, r9.8, r23.20, v3.13 and v4.28. The surrounding
families differ between the new occurrence and v3.13.

```sh
python inspect_signs.py /path/to/scans right-loop.png --context v14.24 v14.25 v14.26 v3.13 v13.6
```

### How often does the loop precede a crossed seven?

Among within-line pairs with both signs classified, the crossed
seven follows the unbarred right loop in **3 of 4** recto
examples and **3 of 8** verso examples. Its overall frequency as
the second sign is **15 of 429** on the recto and **8 of 247**
on the verso. Another two loop examples have an unresolved
successor. The six matches describe the current transcription.
The incomplete sign coverage and inspection of this particular
pair preclude treating the counts as an independent test of
its plaintext value.

Six other classified crossed sevens have an unresolved
predecessor within the same line. Only v11.16 was recorded as
a looped staff in the source observations. There, darker recto
strokes line up with the apparent fork and descend into the
same area as the verso loop. Even with a wider comparison
against v3.13, v14.25 and r23.20, the lower outline remains
uncertain. The common successor is insufficient to assign it.

~~~sh
python inspect_signs.py /path/to/scans staff-candidate.png --context v11.16 v11.17 v3.13 v14.25 r23.20
python - <<'PY'
from collections import Counter
from itertools import pairwise

from last_line import transcription

within_line = [(a, b) for a, b in pairwise(transcription()) if a[:2] == b[:2]]
for face in "rv":
    pairs = [(a[5], b[5]) for a, b in within_line if a[0] == face and "?" not in (a[5], b[5])]
    successors = Counter(b for a, b in pairs if a == "v3.13")
    print(face, len(pairs), sum(b == "r17.5" for _, b in pairs), successors)
print([(a[2], b[2]) for a, b in within_line if (a[5], b[5]) == ("?", "r17.5")])
PY
~~~

### The repeated three-sign sequence on the verso

Two occurrences share a preceding sign. At v4.27–29 and
v14.24–26 the sequence is a horizontal bar with a raised
seven, an unbarred right loop, then a crossed seven.
At v14.24 the stronger verso seven sits above the
horizontal bar. An apparent terminal upright belongs
to the aligned recto writing. At v3.12, the predecessor
of another loop and crossed seven, the terminal upright
is in the verso ink and distinguishes that sign.

The repeated triple has different flanks on both sides.
On the left, v4.26 is a right arm with a rising curl and
v14.23 is a right bowl with a foot. On the right, v5.1
across the line break is a right-ending bar with a curl,
and v14.27 is a ring with a dot above it. The unresolved
successors at r8.11 and r9.10 are crowded by reverse
strokes and give no secure right extension of the pair.

~~~sh
python inspect_signs.py /path/to/scans triple.png v4.27 v14.24 v1.12 v3.12 v4.26 v14.23 v5.1 v14.27 r8.11 r9.10
python - <<'PY'
from last_line import transcription

rows = list(transcription())
for a, b, c in zip(rows, rows[1:], rows[2:]):
    if a[:2] == b[:2] == c[:2] and (a[5], b[5], c[5]) == ("v1.12", "v3.13", "r17.5"):
        print(a[2], b[2], c[2])
PY
~~~

### Different middle signs in the same verso context

At v13.29–v14.2 and v14.23–27, the same right bowl
and raised-seven bar precede two differing signs. The
same dotted ring follows them. The first middle pair
is a cup with two upper ticks and a triangle on a
baseline. The second is the unbarred right loop and
crossed seven. The first passage crosses a line break.
The separate upper ticks at v13.31 and closed peak at
v14.1 are visible in the manuscript. The unclassified
v14.28 prevents a second classified match to the right.

This is one of **five** disjoint pairs of fully classified
five-sign windows with the first two and last signs
equal and both middle signs different. There are 402
eligible windows, allowing line breaks within each
face. In the three loop and crossed-seven occurrences
with both immediate flanks classified, no other place
has the same flanks around a single sign. The shared
context supports a comparison between two sequences,
while their values remain unknown.

~~~sh
python inspect_signs.py /path/to/scans middle-pair.png v13.29 v13.30 v13.31 v14.1 v14.2 v14.23 v14.24 v14.25 v14.26 v14.27
python - <<'PY'
from collections import defaultdict
from itertools import combinations

from last_line import transcription

rows = list(transcription())
groups = defaultdict(list)
for i in range(len(rows) - 4):
    window = rows[i:i + 5]
    forms = tuple(row[5] for row in window)
    if window[0][0] == window[-1][0] and "?" not in forms:
        groups[forms[:2] + forms[4:]].append((i, window[0][2], forms[2:4]))
print("Eligible windows", sum(map(len, groups.values())))
for group in groups.values():
    for (i, left, first), (j, right, second) in combinations(group, 2):
        if j - i >= 5 and all(a != b for a, b in zip(first, second)):
            print(left, right, first, second)
PY
~~~

### Checking one more sign to the right

The next sign in the passage that crosses lines 13–14,
v14.3, has a horizontal and two descending strokes.
At v14.28 the two dark horizontal strokes are on the
verso. The dark upright at the right joins the separate
bracket v14.29. The paired bars at v14.28 therefore
give no manuscript support for extending the match
with v14.3. A superficially similar pair at v15.17 was
already excluded as reverse ink. The upper bar at
v14.28 still lacks a confirmed counterpart elsewhere.

The other four five-sign comparisons also have no
supported extension to the right. Two already have
different classified signs, r12.31/r23.16 and
r23.25/v3.18. At r2.6 the foreground triangle and
lower baseline differ from the barred cup at r11.1.
At v5.21 the horizontal crosses descending strokes
in a crowded area. The open cup and detached upper
bar at r16.11 have no visible counterpart there.

To reproduce the list of extensions, add
`rows[i + 5][2:6]` to each entry in `groups` in the
previous recipe, with a guard for the end of the
stream and for a change of face. The comparisons
above exclude any change of face.

~~~sh
python inspect_signs.py /path/to/scans extensions.png v14.3 v14.28 v14.29 v15.17 r2.6 r11.1 r16.11 v5.21
~~~

### Testing equal values for the two middle pairs

If the two middle pairs encode the same two letters,
there are two alignments to test. The in-order
alignment equates the ticked cup with the right loop
and the triangle with the crossed seven. The reversed
alignment equates the ticked cup with the crossed seven
and the triangle with the right loop.

Outside the two passages used to choose the families,
the in-order alignment creates no new disjoint exact
repeat of length four or more. The reversed alignment
creates one four-sign match, **r19.27–30 / v3.14–17**.
Only its first sign differs in the manuscript. At r19.27
the curving cup and two detached ticks are visible.
At v3.14 the angular crossed seven is visible above
a ring from the reverse. The other three signs agree.
This repeat tests the cup and crossed-seven equivalence
alone. It leaves the triangle and right-loop equivalence
untested by the new match.

~~~sh
python inspect_signs.py /path/to/scans candidate-equivalence.png r19.27 r19.28 r19.29 r19.30 v3.14 v3.15 v3.16 v3.17
python - <<'PY'
from collections import defaultdict
from itertools import combinations

from last_line import transcription

rows = list(transcription())
training = [next(i for i, row in enumerate(rows) if row[2] == start)
            for start in ("v13.29", "v14.23")]
for mapping in ({"r19.27": "v3.13", "r13.11": "r17.5"},
                {"r19.27": "r17.5", "r13.11": "v3.13"}):
    for width in range(4, 9):
        groups = defaultdict(list)
        for i in range(len(rows) - width + 1):
            window = rows[i:i + width]
            forms = tuple(row[5] for row in window)
            if window[0][0] == window[-1][0] and "?" not in forms:
                groups[tuple(mapping.get(x, x) for x in forms)].append((i, forms))
        matches = [(rows[i][2], rows[j][2])
                   for group in groups.values()
                   for (i, a), (j, b) in combinations(group, 2)
                   if j - i >= width and a != b
                   and not all(pos <= start + 4 and start < pos + width
                               for pos, start in zip((i, j), training))]
        print(mapping, width, matches)
PY
~~~

### Control against all single-family mergers

Of the 4,656 unordered pairs of classified families,
41 can produce a new disjoint four-sign repeat if
treated as equal. Thirteen produce a new five-sign
repeat, nine a six-sign repeat, and six a seven-sign
repeat. The ticked cup and crossed seven produce one
four-sign repeat, with no longer repeat in this test.
Among the 66 pairs whose two families each occur at
least 17 times, four produce a four-sign repeat. The
cup occurs 17 times and the crossed seven 29. This
frequency cutoff describes the candidate's comparison
set and supplies no significance level. The two forms
are never adjacent, including across line breaks on
the same face, so equating them adds no doublet.

~~~python
from collections import Counter
from itertools import combinations, pairwise

from last_line import transcription

rows = list(transcription())
freq = Counter(row[5] for row in rows if row[5] != "?")
candidate = ("r17.5", "r19.27")
common = {tuple(sorted(pair)) for pair in combinations(freq, 2)
          if min(freq[family] for family in pair) >= 17}
print("Family pairs", len(tuple(combinations(freq, 2))), "common pairs", len(common))
for width in range(4, 8):
    windows = []
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        forms = tuple(row[5] for row in window)
        if window[0][0] == window[-1][0] and "?" not in forms:
            windows.append((i, forms))
    counts = Counter()
    for (i, a), (j, b) in combinations(windows, 2):
        if j - i >= width:
            differences = {tuple(sorted((x, y))) for x, y in zip(a, b) if x != y}
            if len(differences) == 1:
                counts[next(iter(differences))] += 1
    print(width, len(windows), len(counts), len(common & counts.keys()), counts[candidate])
print("Adjacent", [(a[2], b[2]) for a, b in pairwise(rows)
                   if a[0] == b[0] and tuple(sorted((a[5], b[5]))) == candidate])
~~~

### Two predictions between classified neighbors

The current family contexts predict a raised seven
over a bar at v15.8, using v14.24 as the witness.
The shared neighbors are the right bowl and the
unbarred right loop. The manuscript keeps the
middle signs distinct. At v15.8 the overbar lies
above a rounded three with a descender. At v14.24
the upper seven is angular and the lower mark is
a horizontal bar. The candidate v13.22 has a
rounded lower tail with dark reverse ink through
its upper body and gives no secure second example
of the full v15.8 form.

At r4.26 the predicted crossed three has two curved
lobes and a low descending stroke. The apparent
overbar coincides with a darker bar on the registered
verso. The foreground shape agrees with r5.2 and
v13.7. Assign r4.26 provisionally to r5.2. This
makes r4.25–27 and v13.6–8 an exact three-sign
match in the current export. The assignment rests
on the visible figure as well as the matching neighbors.

~~~sh
python inspect_signs.py /path/to/scans flank-signs.png --context r4.25 r4.26 r4.27 r5.2 v13.7 v15.8 v14.24 v13.22
~~~

### Extending the cross-face repeat one sign to the left

At r4.24 the two apparent upper ticks coincide
with much darker ticks on the registered verso.
The foreground retains a rounded right bowl, its
descending stem and a short foot projecting to
the left. These features match r10.18 and v13.5.
Assign r4.24 provisionally to that family. The
match now runs **r4.24–27 / v13.5–8**. The next
sign to the left is a ring on the recto and an
overbarred double cup on the verso. The first
sign to the right is a right arm with a rising
curl on the recto and a three with two ticks on
the verso. Neither boundary extends the repeat.

~~~sh
python inspect_signs.py /path/to/scans four-sign-flanks.png --context r4.23 r4.24 r4.28 r10.18 v13.4 v13.5 v13.9
~~~

### Searching for a third copy of the four-sign repeat

Scan each four-sign window on a single face,
including windows that cross lines. The two known
copies are the only exact base-shape matches.
They are also the only family matches allowing
either one differing classified sign or up to
two unresolved positions with all other signs
matching. This rules out an immediate third
copy under those allowances in the current
export.

Two other predictions on recto line 9 remain
open. At r9.17 the shared horizontal and dark
reverse terminal overlap the site where the
predicted seven would turn. At r9.6 the left
foot and underside needed for the underlined
bracket at r7.25 are obscured by reverse strokes.
Neither prediction warrants a family assignment.

~~~sh
python inspect_signs.py /path/to/scans recto-nine.png --context r9.17 r15.6 r8.3 r9.6 r7.25 r11.18
python - <<'PY'
from last_line import transcription

rows = list(transcription())
target = ("r10.18", "v3.13", "r5.2", "r18.14")
bases = tuple(next(row[6] for row in rows if row[5] == family) for family in target)
for i in range(len(rows) - 3):
    window = rows[i:i + 4]
    if window[0][0] != window[-1][0]:
        continue
    families = tuple(row[5] for row in window)
    matches = sum(a == b for a, b in zip(families, target))
    if (tuple(row[6] for row in window) == bases or matches >= 3
            or matches >= 2 and all(a in ("?", b) for a, b in zip(families, target))):
        print(window[0][2], window[-1][2], families)
PY
~~~

### Testing the possible third bowl-centered triple

Two classified occurrences of the sequence
`r10.17 r10.18 r10.19` begin at r10.17 and v5.4.
They agree for three more signs on the right.
The same two flanks surround unresolved r7.23.
If the gap is the right bowl with foot, this
would give a third copy of the triple. The signs
immediately outside the triple differ from both
witnesses, limiting that proposed match to three.

The tighter crop shows a dark rounded top at
r7.23, compatible with the bowl. The lower-left
foot would lie where a dark reverse horizontal
and upright meet. The recently assigned r4.24
provides a comparison where the foot and descender
remain visible after rejecting separate reverse
ticks. At r7.23 the corresponding lower outline
is crowded by the reverse stroke. Keep the
rounded top as evidence and leave the family open.

~~~sh
python inspect_signs.py /path/to/scans possible-third-bowl.png r7.22 r7.23 r7.24 r4.24 r10.18 v5.5
python - <<'PY'

from last_line import transcription

rows = list(transcription())
for i, row in enumerate(rows[1:-1], 1):
    a, b = rows[i - 1], rows[i + 1]
    if a[:2] == row[:2] == b[:2] and (a[5], b[5]) == ("r10.17", "r10.19"):
        print(row[2], row[5], rows[i - 2][5], rows[i + 2][5])
PY
~~~

### Testing the crossed terminal at v14.10

The flanks `r10.25` and `r15.3` surround
`r12.9` at r9.32 and r19.16, and surround
unresolved v14.10. The recto witnesses sit in
the already documented offset repeat. Their
agreement therefore gives one repeated context
for comparison with the verso. The next sign
on the right differs in all three passages.

At v14.10 the dark horizontal and rising stroke
are visible, but the second upright coincides
with a strong reverse terminal. The downward
mark at the first junction also overlaps reverse
ink. In r9.32 the oblique and right terminal
are individually clear. The comparison at
r6.14 shows the family with a less oblique
crossing. The verso crop does not securely
distinguish this construction from two uprights
crossing a baseline, so v14.10 remains unassigned.

~~~sh
python inspect_signs.py /path/to/scans terminal.png v14.10 r9.32 r19.16 r6.14 r10.19 v5.20
python - <<'PY'
from last_line import transcription

rows = list(transcription())
for i in range(2, len(rows) - 2):
    a, b, c = rows[i - 1:i + 2]
    if a[0] == b[0] == c[0] and (a[5], c[5]) == ("r10.25", "r15.3"):
        print(a[2], b[2], c[2], b[5], rows[i - 2][5], rows[i + 2][5])
PY
~~~

### Longer repeats with one unresolved sign

A scan of disjoint windows on either face finds four
six-sign comparisons with exactly one unresolved sign
and all other families equal. Their unresolved positions
are r7.1, r19.11, v8.18 and r10.24, all previously
inspected. At width five there are six comparisons,
adding r19.14 as an unresolved position. At width
four there are 17 comparisons. Two suggest different
families for r8.29. Neither is a ring.

The wider crop of r8.29 shows a closed ring and
two lower dots, like r12.21 and r15.11. The upright
on a foot between lines 7 and 8 is also foreground.
It lies horizontally between the ring and the bracket
r7.35. This leaves the attachment of the upright
open, even though the two context-predicted bodies
can be excluded. The ring stays unassigned.

~~~sh
python inspect_signs.py /path/to/scans ring-context.png --context r7.35 r8.29 r8.30 r12.21 r15.11 r16.22 v15.4
python - <<'PY'
from itertools import combinations

from last_line import transcription

rows = list(transcription())
for width in (6, 5, 4):
    windows = []
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        forms = tuple(r[5] for r in window)
        if window[0][0] == window[-1][0] and forms.count("?") <= 1:
            windows.append((i, forms))
    matches = []
    for (i, a), (j, b) in combinations(windows, 2):
        if j - i < width or a.count("?") + b.count("?") != 1:
            continue
        if all(x == y or "?" in (x, y) for x, y in zip(a, b)):
            gap = next(k for k, (x, y) in enumerate(zip(a, b)) if x != y)
            matches.append((rows[i + gap][2], rows[j + gap][2], a[gap], b[gap]))
    print(width, len(matches), matches)
PY
~~~

### Locating the footed upright between recto lines 7 and 8

The stem of the interline upright is near x1195,
closer horizontally to r7.35 (x1200) than to
r8.29 (x1181). Its foot sits near y619, closer
vertically to the lower line's nominal center
(y645) than to the upper one's (y583). The stem
rises toward the bracket, and the foot extends
over the left-hand ring. The separate short bar
above r8.30 sits farther right and lower.

The darker foreground upright is visible on
an uncluttered part of the recto. Its position
gives opposing horizontal and vertical cues.
The detached upright at v8.27 supplies an example
of a similar shape above another body, though
its own attachment is uncertain. The ring and
two dots at r8.29 match the main body of r12.21,
but the interline upright leaves the complete
family assignment open.

~~~sh
python inspect_signs.py /path/to/scans interline.png --context r7.35 r8.29 r8.30 v8.27 r12.21
~~~

### Testing the interline stroke as an attachment or a separate sign

If the footed upright belongs to the upper bracket,
the lower ring can be tested as the two-dot family
r12.21. If the upright stands alone, test it as the
unmarked upright on a base, r16.12, either at the
end of line 7 or before the ring in line 8. If it
belongs to the ring, the composite remains
unclassified. These are trial readings only.

None of the three trials that assign a known family
to the ring creates a disjoint repeat of two through
six signs involving that ring or the inserted
upright. The lower-attachment trial contributes no
classified sign to compare. Repetition therefore
gives no positive reason to choose an attachment
or add a standalone position.

~~~python
from collections import defaultdict
from itertools import combinations

from last_line import transcription

baseline = [(r[0], r[2], r[5]) for r in transcription()]
for label, ring, after in (("upper attachment", True, None),
                           ("lower attachment", False, None),
                           ("separate on line 7", True, "r7.35"),
                           ("separate on line 8", True, "r8.28")):
    rows = []
    for face, pos, family in baseline:
        rows.append((face, pos, "r12.21" if ring and pos == "r8.29" else family))
        if pos == after:
            rows.append((face, "interline", "r16.12"))
    for width in range(2, 7):
        groups = defaultdict(list)
        for i in range(len(rows) - width + 1):
            window = rows[i:i + width]
            forms = tuple(r[2] for r in window)
            if window[0][0] == window[-1][0] and "?" not in forms:
                tracked = any(r[1] in ("r8.29", "interline") for r in window)
                groups[forms].append((i, tracked))
        count = sum(j - i >= width and (a or b) for group in groups.values()
                    for (i, a), (j, b) in combinations(group, 2))
        print(label, width, count)
~~~

### Checking the nearest barred-three candidates

The two candidates closest to the barred descending
three at v15.8 are v13.22 and the unresolved v10.17.
At v13.22 the long stroke through the middle of
the body belongs to the recto. The verso's lower
tail curves left along the baseline and the
detached overbar remains visible. This agrees
with the existing classification as a barred
three without a descender. At v10.17 the raised
horizontal and much of the upright align with
darker recto ink. The part visible on the verso
does not supply a secure detached bar above a
descending three. The clearest comparison at
v15.8 has both features on the verso. It remains
the only confirmed example of that combination.

~~~sh
python inspect_signs.py /path/to/scans descending-three.png --context v13.22 v10.17 v15.8 v9.29 v12.2 v15.13
python last_line.py | awk -F '\t' '$3 ~ /^(v10\.17|v13\.22|v15\.8)$/ {print $3, $6, $7, $8, $11}'
~~~

### A third copy of the first three signs with an intervening form

At v15.7–10 the right bowl, unbarred right loop and
crossed three occur in the same order as the first
three signs of r4.24–27 and v13.5–8. The barred
descending three at **v15.8** intervenes between
the bowl and loop. It is the only one-position
internal skip in the current export that yields
that triple. The next sign, v15.11, is a ring
with two dots below. It differs from the right
terminal that follows the two exact copies.
There is no corresponding one-skip copy of
the full four-sign sequence.

The extra form is clearly in the foreground.
The repeated order makes this a candidate for
testing an insertion or a null value, while its
single occurrence and differing right flank
leave its function open.

~~~python
from last_line import transcription

rows = list(transcription())
full = ("r10.18", "v3.13", "r5.2", "r18.14")
for target in (full[:3], full):
    for i in range(len(rows) - len(target)):
        window = rows[i:i + len(target) + 1]
        if window[0][0] != window[-1][0]:
            continue
        forms = tuple(row[5] for row in window)
        for skip in range(1, len(target)):
            if forms[:skip] + forms[skip + 1:] == target:
                print(window[0][2], window[skip][2], window[-1][2])
~~~

### A four-sign match after omitting v15.8

Extending the comparison left reveals an overbarred
double cup at both v13.4 and v15.6. With v15.8
omitted, **v15.6–10** now matches **v13.4–7**
at four positions. This is a different four-sign
sequence from the exact r4.24–27 / v13.5–8 repeat.
It starts one sign earlier. The native crops show
the upper bar and two rounded lobes at both
starting positions. The right flank still differs.

In a scan over all possible internal one-position
skips, two skipped positions yield a disjoint
four-sign match. They are v15.8 and r1.21. The
latter also gives a five-sign match in the known
reordered passage. No internal skip yields a match
of six or seven signs. Among skips of unresolved
positions, only v15.8 yields a match of three or
more signs. This establishes where a null hypothesis
would create a longer repeat. Its cipher value
remains unverified.

~~~sh
python inspect_signs.py /path/to/scans skip.png v13.4 v13.5 v13.6 v13.7 v13.8 v15.6 v15.7 v15.8 v15.9 v15.10 v15.11
python - <<'PY'
from collections import defaultdict

from last_line import transcription

rows = list(transcription())
for width in range(3, 8):
    exact = defaultdict(list)
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        forms = tuple(r[5] for r in window)
        if window[0][0] == window[-1][0] and "?" not in forms:
            exact[forms].append(i)
    skips = defaultdict(set)
    for i in range(len(rows) - width):
        window = rows[i:i + width + 1]
        if window[0][0] != window[-1][0]:
            continue
        forms = tuple(r[5] for r in window)
        for k in range(1, width):
            for j in exact.get(forms[:k] + forms[k + 1:], ()):
                if j + width <= i or j >= i + width + 1:
                    skips[window[k][2]].add(rows[j][2])
    print(width, len(skips), sorted(skips.items()) if width >= 4 else skips.get("v15.8"))
PY
~~~

### How often a single-gap four-sign match appears after shuffling

Shuffle sign families within each face, keeping the
unresolved positions fixed. Move blocks of one,
two or three classified signs using the existing
permutation routine. In 2,000 trials per block
size, count whether any four-sign window matches
another window exactly, or does so after skipping
one internal unresolved position.

| Block size | Trials with an exact repeat | Trials with an unresolved-sign skip |
| --- | ---: | ---: |
| 1 | 12 | 10 |
| 2 | 102 | 28 |
| 3 | 272 | 130 |

The observed transcription has both kinds of
match. The skip result grows more common when
the shuffle preserves short sequences, reaching
130 of 2,000 with blocks of three. The comparison
shows that the v15.8 pattern is compatible with
chance under these controls. The result depends
on the shuffle model and does not identify the
sign's cipher value.

~~~python
from collections import defaultdict
from random import Random
from last_line import transcription
from repeat_shuffle import has_repeat, permute

def skipped_repeat(faces, width):
    exact = defaultdict(list)
    for face, signs in faces.items():
        for i in range(len(signs) - width + 1):
            window = tuple(signs[i:i + width])
            if "?" not in window:
                exact[window].append((face, i))
    for face, signs in faces.items():
        for i in range(len(signs) - width):
            window = tuple(signs[i:i + width + 1])
            if window.count("?") != 1:
                continue
            k = window.index("?")
            if 0 < k < width and any(
                other != face or j + width <= i or j >= i + width + 1
                for other, j in exact.get(window[:k] + window[k + 1:], ())
            ):
                return True
    return False

faces = defaultdict(list)
for row in transcription():
    faces[row[0]].append(row[5])
print("observed", has_repeat(faces, 4), skipped_repeat(faces, 4))
for block in (1, 2, 3):
    rng = Random(733)
    exact = skips = 0
    for _ in range(2000):
        shuffled = {face: permute(signs, rng, block) for face, signs in faces.items()}
        exact += has_repeat(shuffled, 4)
        skips += skipped_repeat(shuffled, 4)
    print(block, exact, skips)
~~~

### Omission control with known nulls in document 734

Run the same internal-skip search on the 259 active
signs in the [decipherment of document 734](../medici1521/decryption-tokens.tsv).
Keep all 21 nulls as recorded sign families during
the search, and inspect the recorded status of each
position that can be skipped.

| Width after the skip | Distinct null positions | Distinct letter positions |
| --- | ---: | ---: |
| 3 | 4 | 31 |
| 4 | 1 | 8 |
| 5 | 0 | 2 |
| 6–7 | 0 | 0 |

The known null at 05.9 transforms `E W N O W`
into `E W N W`, matching the window at 11.17–20.
The copied sequence itself still includes a null,
`N`. Eight ordinary letter positions also yield a
four-sign match when skipped. The one-skip pattern
can therefore arise from a known null or an ordinary
letter in a neighboring letter with an established
key. This weakens the use of the v15.8 repeat alone
as a discriminator. The two documents use different
ciphers and have different transcription coverage.

~~~python
from collections import Counter, defaultdict
import csv
from pathlib import Path

with Path("../medici1521/decryption-tokens.tsv").open(encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))
for width in range(3, 8):
    exact = defaultdict(list)
    for i in range(len(rows) - width + 1):
        exact[tuple(r["sign"] for r in rows[i:i + width])].append(i)
    hits = defaultdict(set)
    for i in range(len(rows) - width):
        forms = tuple(r["sign"] for r in rows[i:i + width + 1])
        for k in range(1, width):
            for j in exact.get(forms[:k] + forms[k + 1:], ()):
                if j + width <= i or j >= i + width + 1:
                    hits[i + k].add(j)
    print(width, Counter(rows[i]["status"] for i in hits))
~~~

### What the same test finds after applying the 734 key

Repeat the internal-skip search in document 734
using decoded values. First keep nulls as
`<NULL>` tokens. Then remove them. Count unique
skipped positions as in the sign-level comparison.

| Remaining width | Key applied, nulls retained | Key applied, nulls removed |
| --- | --- | --- |
| 3 | 39 letters, 5 nulls | 42 letters |
| 4 | 13 letters, 4 nulls | 14 letters |
| 5 | 3 letters, 2 nulls | 6 letters |
| 6 | 2 nulls | 1 letter |
| 7 | 1 null | 1 letter |

At 07.14 the recorded null interrupts `omesser`,
which is continuous at 08.2 onward after decoding.
The seven-letter match appears under the key even
though there is no seven-sign omission match.
After removing all known nulls, skipping the
ordinary **d** at 07.9 also produces a
seven-letter match with the start of line 8.
The control illustrates how homophones can hide
repeats at sign level and how genuine letters can
still produce omission matches at value level.
It leaves the function of v15.8 open.

~~~python
import csv
from collections import defaultdict,Counter
from pathlib import Path
with Path('../medici1521/decryption-tokens.tsv').open() as h:
 rows=list(csv.DictReader(h,delimiter='\t'))
for stream, field in ((rows,'sign'),(rows,'value'),([r for r in rows if r['status']!='null'],'value')):
 print(field,len(stream))
 for n in range(3,8):
  exact=defaultdict(list)
  for i in range(len(stream)-n+1):
   exact[tuple(r[field] for r in stream[i:i+n])].append(i)
  hits=set()
  for i in range(len(stream)-n):
   f=tuple(r[field] for r in stream[i:i+n+1])
   for k in range(1,n):
    if any(j+n<=i or j>=i+n+1 for j in exact.get(f[:k]+f[k+1:],())):hits.add(i+k)
  print(n,Counter(stream[i]['status'] for i in hits))
~~~

### Letter-value controls for sign substitutions

Remove the recorded nulls from document 734. Compare
disjoint windows that differ by exactly one cipher
sign. Use the key to check whether the two differing
signs represent the same letter.

| Width | Same decoded letters | Different decoded letters |
| --- | ---: | ---: |
| 4 | 6 | 79 |
| 5 | 3 | 11 |
| 6 | 2 | 2 |
| 7 | 1 | 0 |
| 8 | 0 | 0 |

The only seven-sign pair, beginning at 07.10 and
08.2, decodes to `omesser` in both copies. Its two
signs **AA** and **W** both give **s**. At width four,
the majority of single differences survive decoding
as genuine letter differences. This gives a keyed
comparison for the Medici 733 substitutions.
The longer widths in 734 contain too few examples
to estimate a general rate across ciphers.

~~~python
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path
with Path('../medici1521/decryption-tokens.tsv').open() as h:
 rows=[r for r in csv.DictReader(h,delimiter='\t') if r['status']!='null']
for n in range(4,9):
 windows=[(i,tuple(r['sign'] for r in rows[i:i+n]),tuple(r['value'] for r in rows[i:i+n])) for i in range(len(rows)-n+1)]
 c=Counter(); pairs=[]
 for (i,a,pa),(j,b,pb) in combinations(windows,2):
  if j-i>=n and sum(x!=y for x,y in zip(a,b))==1:
   c[pa==pb]+=1
   if n>=7:pairs.append((rows[i]['line'],rows[i]['position'],rows[j]['line'],rows[j]['position'],a,b))
 print(n,c,pairs)
~~~

### The different signs before the seven-sign cross-face repeat

The longest exact cross-face repeat at r6.21 and
v2.16 has a classified predecessor in each copy.
At r6.20 the double cup and two upper ticks are
foreground. At v2.14 the upper seven and right
terminal are foreground. These are genuinely
different forms. The intervening label v2.15 has
already been excluded from the verso stream as
recto show-through.

Equating the predecessor families would create
an eight-sign repeat. In the current export there
are eight distinct pairs of positions where these
two families differ within an otherwise matching
two-sign window. Only r6.20/v2.14 survives at
widths three through eight. There is therefore no
second longer context to corroborate the proposed
equivalence.

~~~sh
python inspect_signs.py /path/to/scans repeat-predecessors.png r6.19 r6.20 r6.21 v2.13 v2.14 v2.15 v2.16
python - <<'PY'
from collections import defaultdict
from itertools import combinations

from last_line import transcription

rows = list(transcription())
pair = {"r6.20", "v2.22"}
for width in range(2, 9):
    groups = defaultdict(list)
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        forms = tuple(r[5] for r in window)
        if window[0][0] == window[-1][0] and "?" not in forms:
            merged = tuple("r6.20" if f in pair else f for f in forms)
            groups[merged].append((i, forms))
    witnesses = set()
    for group in groups.values():
        for (i, a), (j, b) in combinations(group, 2):
            differences = [k for k, (x, y) in enumerate(zip(a, b)) if x != y]
            if j - i >= width and len(differences) == 1:
                k = differences[0]
                witnesses.add((rows[i + k][2], rows[j + k][2]))
    print(width, sorted(witnesses))
PY
~~~

### Comparing repeated sequences of bases and marks

Compare disjoint fully classified windows after
projecting each sign to its base or to its mark.
For the marks, require at least three marked signs
in the window to avoid counting runs of unmarked
forms. The entries below count window pairs.

| Width | Same bases | Same marks | Same marks but different full signs |
| --- | ---: | ---: | ---: |
| 4 | 31 | 20 | 17 |
| 5 | 16 | 6 | 4 |
| 6 | 6 | 7 | 5 |
| 7 | 3 | 5 | 4 |
| 8 | 1 | 2 | 2 |
| 9 | 0 | 1 | 1 |
| 10 | 0 | 0 | 0 |

The longest sequence of matching marks is the
nine-sign comparison at r9.19/r19.2. Its only
differing bases are the overbarred cup and
overbarred curl. At width seven the comparison
at r10.16/v5.3 also preserves every mark, with
the sole base difference at its opening
left-open or right-open curled bracket. All
mark matches at widths six through nine have
at most one full-sign difference. Much of the
long agreement in marks therefore accompanies
agreement in the whole shapes. The count
supplies no independent decoding of the marks.

~~~python
from collections import Counter, defaultdict
from itertools import combinations

from last_line import transcription

rows = list(transcription())
for width in range(4, 11):
    for column in (6, 7):
        groups = defaultdict(list)
        for i in range(len(rows) - width + 1):
            window = rows[i:i + width]
            forms = tuple(row[5] for row in window)
            components = tuple(row[column] for row in window)
            if window[0][0] == window[-1][0] and "?" not in forms:
                if column == 6 or sum(c != "none" for c in components) >= 3:
                    groups[components].append((i, forms))
        counts = Counter(sum(x != y for x, y in zip(a, b)) for group in groups.values()
                         for (i, a), (j, b) in combinations(group, 2) if j - i >= width)
        print(width, column, sum(counts.values()), sum(counts.values()) - counts[0])
~~~

### Left- and right-open curled brackets in matching contexts

The seven-sign comparison r10.16–22 / v5.3–9
differs only in the initial bracket. The oblique
curl is foreground in both crops. The opening at
v5.3 is on the left. At r10.16 the lower arm
extends right from the dark upright, consistent
with the right-open family. The cleaner r12.23
shows that arm and the upright more clearly.

Equating the two bracket families produces one
other three-sign comparison, r12.22–24 / v5.2–4.
The shared signs there are a crossed seven before
the bracket and a dotted right arm after it.
This comparison uses another recto occurrence
but reuses the same verso bracket, v5.3. A
separate two-sign comparison at r12.22 / r21.21
also places the two brackets after a crossed
seven. Only r10.16 / v5.3 extends to four or
more signs. The forms remain separate in the
transcription and equality of value is open.

~~~sh
python inspect_signs.py /path/to/scans curled-brackets.png r10.16 v5.3 r12.23 r21.22 r12.22 v5.2 r21.21
~~~

To reproduce the substitution search, use the recipe
under [the differing predecessors](#the-different-signs-before-the-seven-sign-cross-face-repeat),
with the pair `{"r12.23", "v2.20"}` and replace
both families by `r12.23` in the trial stream.

### Does opening direction matter across bracket marks?

Five marks occur with both opening directions in
the classified brackets, counting absence of a mark.
Temporarily ignore opening direction while retaining
each mark. Search for disjoint windows made equal
by this change, including windows with several
bracket substitutions.

| Mark | Left-open signs | Right-open signs | Longest new match |
| --- | ---: | ---: | ---: |
| Curl | 15 | 4 | 7 |
| Bar below | 5 | 2 | 2 |
| Bar above | 10 | 2 | None of width 2 or more |
| Dots below | 13 | 7 | None of width 2 or more |
| No mark | 5 | 7 | None of width 2 or more |

The two new width-three comparisons and every longer
match come from the curled pair discussed above.
At width two there are four curl comparisons and
two with a bar below. The longer results for
curled brackets therefore give no parallel for
ignoring opening direction across the alphabet.
Keep both directions in the transcription.

~~~python
from collections import Counter, defaultdict
from itertools import combinations

from last_line import transcription

rows = list(transcription())
brackets = {"left_open_bracket", "right_open_bracket"}
for width in range(2, 9):
    groups = defaultdict(list)
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        families = tuple(r[5] for r in window)
        if window[0][0] == window[-1][0] and "?" not in families:
            forms = tuple(("bracket", r[7]) if r[6] in brackets else r[5] for r in window)
            groups[forms].append((i, families))
    counts = Counter()
    for group in groups.values():
        for (i, a), (j, b) in combinations(group, 2):
            if j - i >= width and a != b:
                marks = {rows[i + k][7] for k, (x, y) in enumerate(zip(a, b)) if x != y}
                counts[tuple(sorted(marks))] += 1
    print(width, counts)
~~~

### Bracket boundaries in three crowded passages

At v9.13 the lower spots are visible on both
registered faces, and a heavy reverse upright
overlaps the expected right edge of the bracket.
At v10.25 the upper and lower arms appear to
extend left, but the large loop on the reverse
crosses their junction. The two lower spots also
have counterparts in the reverse crop. Compare
r17.17 for a clear unmarked bracket and r7.33
for a left-open bracket with two detached dots.
Neither crowded verso example establishes the
full dotted form.

At r11.10 the top and left edges of the
right-open bracket survive. The apparent interior
arm and lower edge lie in the overlap with a
dark reverse junction. The cleaner open square
r10.26 and the underlined bracket r7.25 show
the boundary distinctions that cannot be
reconstructed securely at r11.10. All three
positions remain open.

~~~sh
python inspect_signs.py /path/to/scans crowded-brackets.png --context v9.13 v10.25 r17.17 r7.33 r11.10 r10.26 r7.25
~~~

### An unbarred arch at r5.20

The recto shows a flat cap and two descending
legs. The apparent dot above its right side
is stronger on the registered verso and aligns
with the reverse marks. The horizontal in that
reverse group also extends to both sides of
its junction, while the recto cap stops at the
two legs. The resulting foreground shape agrees
with the unbarred arch r17.7. Compare the
detached overbar at r22.29 and the oblique
stroke through the cap at r10.25. Neither
modifier is visible in the foreground at r5.20.
Assign r5.20 provisionally to the unbarred arch.

~~~sh
python inspect_signs.py /path/to/scans plain-arch.png --context r5.19 r5.20 r5.21 r17.7 r22.29 r10.25
~~~

### Additional arch and crossed-cap candidates

At v4.14 the two apparent upper dots align with
recto dots. The legs of the apparent cap also
coincide with a dark reverse terminal, leaving
too little of the foreground to identify an
unbarred arch. At v6.11 both downstrokes are
dark. The right one reaches above the cap,
where an upright on the reverse overlaps it.
The crop leaves its relationship to the cap
less clear than at v3.15, which shows the
oblique crossing securely.

At r13.15 the curved outline and low spots
overlap a long loop and letter strokes on the
reverse. The spots do not supply the same
clear pair as at r19.22 or v11.9. This leaves
the rounded arch comparison open as well.
The three observations provide no additional
family assignment.

~~~sh
python inspect_signs.py /path/to/scans arch-candidates.png --context v4.14 v6.11 v3.15 r5.20 r13.15 r19.22 v11.9
~~~

### A double cup with lower ticks at r13.14

At r13.14 the two shallow lobes curve upward
separately, and two short strokes sit side by
side beneath them. Both low ticks and the
right lobe are darker on the recto. The
continuous writing on the reverse passes
through the left edge of the body, but its
strokes do not account for the paired ticks.
The shape agrees with r1.10, r11.8 and
v15.22. Assign r13.14 provisionally to the
same family. The crowded outline at r11.16
still leaves its single or double cup open.

~~~sh
python inspect_signs.py /path/to/scans lower-ticks.png --context r13.13 r13.14 r13.15 r1.10 r11.8 v15.22 r11.16
~~~

### The signs immediately before the four lower-ticked cups

The first two classified examples of the
lower-ticked cup follow the overbarred arch
r22.29, at r1.9 and r11.7. The sign before
the new r13.14 assignment, r13.13, also has
a foreground overbar and two sides. Its lower
edge lies over dark verso writing. The existing
closed-square observation therefore remains
plausible, with an open-bottom arch as a
competing reading. No third copy of the
two-sign sequence is entered in the export.

The remaining predecessor, v15.21, gives
no clear arch. Its visible horizontal lies
beneath a curve and overlaps a dark reverse
upright. The following signs of the two
classified pairs differ, so the confirmed
repeat remains two signs long.

~~~sh
python inspect_signs.py /path/to/scans cup-predecessors.png r1.9 r11.7 r13.13 r22.29 r13.28 v15.21
python - <<'PY'
from last_line import transcription

rows = list(transcription())
for i, row in enumerate(rows[1:-1], 1):
    if row[5] == "r1.10":
        print([(r[2], r[5]) for r in rows[i - 1:i + 2]])
PY
~~~

### Testing whether the double-cup marks share a value

In the current export, four double cups carry
two ticks below, 28 carry two ticks above and
16 carry a bar above. Temporarily equate the
three families, keeping all other families
and unresolved positions fixed.

This produces 14 new disjoint two-sign
comparisons. Every one substitutes the cup
with upper ticks for the cup with an upper
bar. None involves the lower-ticked form.
There is no new repeat of three through
eight signs, and no two double-cup forms
are adjacent on the same face. The newly
classified r13.14 therefore supplies another
graphic witness without corroborating a shared
letter value across these marks.

~~~python
from collections import Counter, defaultdict
from itertools import combinations, pairwise

from last_line import transcription

rows = list(transcription())
cups = {r[5] for r in rows if r[6] == "double_cup"}
print(Counter(r[5] for r in rows if r[5] in cups))
for width in range(2, 9):
    groups = defaultdict(list)
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        forms = tuple(r[5] for r in window)
        if window[0][0] == window[-1][0] and "?" not in forms:
            merged = tuple("double_cup" if f in cups else f for f in forms)
            groups[merged].append((i, forms))
    changes = Counter()
    for group in groups.values():
        for (i, a), (j, b) in combinations(group, 2):
            if j - i >= width and a != b:
                changes[tuple(sorted({tuple(sorted((x, y))) for x, y in zip(a, b) if x != y}))] += 1
    print(width, changes)
print("Adjacent", [(a[2], b[2]) for a, b in pairwise(rows)
                   if a[0] == b[0] and a[5] in cups and b[5] in cups])
~~~

### Two gaps in the apparent line 3 and line 12 repeat

At r12.16–20 and r3.11–15, the three classified signs
match. Filling both gaps from line 3 would predict a
cup with ticks below at r12.17 and a right-projecting
arm with dots below at r12.18. The manuscript gives
two dark dots **above** r12.17, with the top of a
corner-like stroke beneath. Dark reverse writing crosses
the lower part of both gaps. At r12.18 it obscures the
parts needed to check for the arm and its detached dots.
The ring immediately to the right is separately recorded
at r12.19. Leave both gaps unassigned. In particular,
the position of the dots at r12.17 argues against
restoring the five-sign repeat from line 3.

~~~sh
python inspect_signs.py SCANS line12-gaps.png --context \
    r12.16 r12.17 r12.18 r12.19 r12.20 r3.11 r3.12 r3.13 r3.14 r3.15
~~~

~~~python
from last_line import transcription

families = {r[2]: r[5] for r in transcription()}
for line, start in (("r12", 16), ("r3", 11)):
    print([families[f"{line}.{i}"] for i in range(start, start + 5)])
~~~

### Comparing the dots above the corner at r12.17

The two suggested counterparts are r6.1 and v12.5
in the independent corner ledger. At r12.17 the
two dark dots are nearly vertically aligned and close
together on the recto. At r6.1 the upper speck is
farther from the lower one, and the stroke below
the corner has a foot. At v12.5 the darker reversed
corner meets the area of one apparent dot. The
foreground corner there has already been grouped
with the plain corners r15.26 and v5.27. The
assigned dotted corner r10.20 has its dots beneath
the arm. This comparison leaves r12.17 without
a second example for the full observed form.

~~~sh
python inspect_signs.py SCANS line12-corner.png \
    r12.17 r6.1 v12.5 r15.26 v5.27 r10.20
~~~

### Two more right-hand bowls with left feet

At r17.11 and v10.7, the foreground has a broad
right-hand bowl, a short descending stem and a short
horizontal projection to the left. The longer hooked
stroke below r17.11 and the oblique at v10.7 are
darker on their respective reverse faces. The short
stems and left feet match r3.10, r7.34 and v5.12 in
family r10.18. The tall staffs at v3.13 and v1.2
have smaller loops relative to their stems. Add
r17.11 and v10.7 to r10.18. The coordinate export
now assigns 868 of 1,107 signs in 97 families.

~~~sh
python inspect_signs.py SCANS bowls.png \
    r17.11 v10.7 r3.10 r7.34 v5.12 v3.13 v1.2
python last_line.py > reviewed.tsv
~~~

### Unmarked cups near the latest bowl assignments

The two new bowl assignments produce no exact repeat
of length three or more that includes either position.
At r17.12, immediately after one of the bowls, a
cup-like shape overlaps a dark reversed upright and
handwriting along its base. Two clearer unmarked cups
occur at r20.2 and v9.3. At r20.2 the cup's rim and
bottom are individually visible, above the dense
reversed writing. At v9.3 the apparent detached bar
and extension to the right are clearer on the
reverse. The foreground U is open at the top.
Record the pair as a new plain single-cup family and
keep r17.12 open. This brings the export to 870
assigned positions in 98 families.

~~~sh
python inspect_signs.py SCANS plain-cups.png \
    r17.12 r20.2 v9.3 r1.18 r19.27 r16.3
python last_line.py > reviewed.tsv
~~~

### Testing whether single-cup marks share a value

The export contains 46 single cups across five families.
The plain pair at r20.2 and v9.3 has different immediate
neighbors on both sides. Folding all five families to one
label creates 21 additional matching pairs of two-sign
windows. All involve the overbar, upper ticks or lower
ticks. Neither the plain cup nor the cup with a raised
seven contributes a new matching pair.

The only new match at length three or greater is the
extension of r1.14–17 and v6.16–19 by one cup. The
recto ends in an overbarred cup and the verso ends in a
cup with upper ticks. The shorter matches at lengths
three and four are suffixes of this same comparison.
There is no new match of six through eight signs.
This leaves one passage where the two upper marks
could have the same value. The plain cups still have
no contextual evidence tying them to a marked form.

~~~python
from collections import defaultdict
from itertools import combinations

from last_line import transcription

rows = list(transcription())
for width in range(2, 9):
    groups = defaultdict(list)
    for start in range(len(rows) - width + 1):
        window = rows[start:start + width]
        forms = tuple(r[5] for r in window)
        if window[0][0] == window[-1][0] and "?" not in forms:
            folded = tuple("cup" if r[6] == "cup" else r[5] for r in window)
            groups[folded].append((start, forms))
    additions = [(rows[i][2], rows[j][2])
                 for group in groups.values()
                 for (i, a), (j, b) in combinations(group, 2)
                 if j - i >= width and a != b]
    print(width, len(additions), additions if width >= 3 else "")
~~~

### Checking the five-sign cup alignment against both faces

The upper stroke at r1.18 is a short, nearly horizontal
bar. At v6.20 two short uprights stand above the cup,
as at r19.27. An extra rising stroke to their right
coincides with the upright of a dark recto sign. The
difference between bar and ticks is visible on the
foreground of each face.

Extending the alignment past the cups would require
a short-stem right bowl at v6.21 and an obliquely
crossed cap at v6.22. Both verso sites overlap dark
recto strokes. The visible outline at v6.21 gives
no secure bowl with a left foot, and the basal stroke
at v6.22 cannot establish the two parallel strokes
of the recto cap. The next classified sign, v6.23,
has a right upright and detached curl. Its aligned
recto sign r1.21 is a looped bar with two upper ticks.
The scan thus supports comparing the two cup marks
in one repeated context, with no secure continuation
beyond the cups.

~~~sh
python inspect_signs.py SCANS cup-marks.png r1.18 v6.20 r19.27
python inspect_signs.py SCANS cup-flanks.png --context \
    r1.19 r1.20 r1.21 v6.21 v6.22 v6.23
~~~

### Two-upright candidates in the loan passage

Compare v13.11, v13.23 and v15.15 with the baseline
crossed by two uprights at r10.19 and v5.20. At
v13.11 the bars on the two faces sit at different
heights, but their uprights overlap. The lower dot
is darker on the recto. At v13.23 both the pair of
uprights and a nearby low dot coincide with dark
recto ink. At v15.15 the long bar and the left
upright are prominent on both faces, while the
close right-hand strokes descend noticeably on the
verso. They give no secure counterpart to the
longer uprights above the baseline at v5.20. The
variant with a cap at r1.20 also has a clearly
rising oblique that cannot be traced at v15.15.
Keep all three positions unresolved. The reverse
comparison leaves a candidate outline at each
position without establishing its full sign family.

~~~sh
python inspect_signs.py SCANS loan-uprights.png \
    v13.11 v13.23 v15.15 r10.19 v5.20 r1.8 r1.20
~~~

### Loop and cup outlines under opposing ink

Use the single cup with two upper ticks at r19.27
and the double cup with two upper ticks at r6.20 as
controls. At r14.10, r11.16 and r19.12 the upper
ticks are stronger on the recto, but the reverse
crosses the portion of each base where the two lobes
would meet. In particular, the apparent central
upright at r14.10 overlaps the recto-facing image
of a reverse upright. Counting the visible ticks
alone cannot determine the cup family.

A separate comparison of the plain looped bar at
r6.21, r18.17 and v2.16 shows a possible related
base at r3.22. Its short top stroke lies close to
the top edge of a darker reverse bracket, while
the hanging portion of the loop is stronger on the
recto. The registration does not isolate the two
upper edges clearly enough to decide whether it
has an overbar of its own. At r7.16 and r13.9 the
reverse also crosses the hanging loop. The combined export keeps the provisional assignments from
#1809 for r14.10 and r11.16 (single cups with high ticks) and
r13.9 (plain loop). The overlap limits confidence in each.
The other three remain unassigned.

~~~sh
python inspect_signs.py SCANS ticked-cups.png \
    r14.10 r11.16 r19.12 r19.27 r6.20
python inspect_signs.py SCANS hanging-loops.png \
    r3.22 r7.16 r13.9 r6.21 r18.17 v2.16
~~~
