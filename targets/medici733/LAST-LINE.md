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

Two further repeated shapes can now be traced. At v9.11 and v10.4, two shallow dips sit between horizontal arms, with two upright ticks above. The earlier proposed third example at r9.6 was withdrawn after the [opposite-face comparison](FOLIO-CHECK.md#the-apparent-upper-ticks-at-r96). The recto ticks at x307–319 belong to r9.7. At r20.4 and v8.12 a plain curl opens left. The isolated point below r20.4 is about 13 pixels above the crown of the next line's ring, r21.5, and about 31 below the curl. The crossing at v8.19 leaves a possible third curl uncertain.

These and three assignments to existing families bring the transcription to **831 of 1,107 positions assigned to 95 repeated shapes** over 38 lines. The 276 remaining question marks include singletons and disputed readings. The pair gives a constraint for testing a proposed key. Its plaintext value is unknown. [Coordinate decisions](last-line-review.tsv)

```sh
python last_line.py > transcription-revised.tsv
python inspect_signs.py SCANS dotted-corner.png --context r15.4 r15.5 r15.6 v8.1 v8.2 v8.3 v9.6 v9.7 v9.8 r13.19 r13.20 r13.21
python inspect_signs.py SCANS ticks.png --context r9.6 r10.6 v9.11 v10.4 r6.20
python inspect_signs.py SCANS curls.png --context r20.4 r21.5 v8.12 v8.19
```

### A second short repeat on the final verso line

The latest export contains the adjacent pair `r1.18 r19.22`
at **r19.21–22** and **v15.24–25**. There are no other exact
occurrences in the classified stream. The initial form is an
open cup with an overbar and the next form is an arch with
two dots below. In the colour JPGs the following signs differ:
r19.23 has straight legs and a flat cap, while v15.26 is a
three-shaped sign with two ticks above. The repeat therefore
gives an alignment of two signs without a third. It is
separate from the three-sign repeat at the start of v15.

Compare the native boxes (850,1306)–(977,1370) on 741r and
(950,1111)–(1108,1180) on 741v. From this directory,
`python inspect_signs.py SCANS /tmp/medici733-final-pair.png
r19.21 r19.22 r19.23 v15.24 v15.25 v15.26` also shows
the registered opposite faces.

To check the occurrence count:

```python
from last_line import transcription

rows = list(transcription())
for left, right in zip(rows, rows[1:]):
    if left[:2] == right[:2] and (left[5], right[5]) == ("r1.18", "r19.22"):
        print(left[2], right[2])
```


### Corrected attribution of the r9.6 ticks

The family ledger and coordinate export now both leave
r9.6 unclassified. The coordinate export previously
assigned it to v10.4 by counting the same recto ticks
for r9.6 and its neighbor r9.7. Its other apparent
ticks belong to v9.22 on the verso. The two clear
verso examples of v10.4 remain in that family.

Replaying `python last_line.py` gives **851 of
1,107 positions** classified in **97** families.
The known last-line triple and both full-form
triples touching the loan continuation still appear
in the coordinate search.

### Which signs follow the three copies?

In the coordinate export, the fourth sign in the
r16.19 copy is a horizontal with a raised seven.
In the v15.1 copy it is a horizontal with a central
downstroke and detached overbar. Both forms are
visible in the foreground scans. The r8.26 copy
has an unresolved ring with two lower dots and an
interline upright at the fourth position. The ring
body differs from either of the other fourth signs
regardless of where the upright is attached.

The **sixth** positions of the r16.19 and v15.1
copies do agree at **r16.24** and **v15.6**. Both
are a double cup with an overbar. Their fifth
positions are a left-open bracket with an overbar
at r16.23 and an unresolved shape under a raised
seven at v15.5. Omitting just the fourth sign
from each sequence therefore leaves no verified
extension of the triple. The extra agreement at
the sixth position is useful as a separate check
on a candidate reading, but the intervening
signs give no evidence that the passages are
identical.

From the target directory:

~~~sh
python last_line.py | awk -F '\t' '$3 ~ /^(r8\.(26|27|28|29|30)|r16\.(19|20|21|22|23|24)|v15\.[1-6])$/ {print $3, $6, $7, $8}'
python inspect_signs.py SCANS fourth.png r8.29 r16.22 v15.4
python inspect_signs.py SCANS later.png r16.23 r16.24 v15.5 v15.6
~~~

### The raised seven at v15.5

In the native verso crop the angular seven spans
approximately x282–304. It is darker on the verso
than in the registered recto image. The recto seven
above r16.22 appears farther right in that registered
view, near x317–334. They are separate strokes.
The stacked outline under the verso seven, in
contrast, overlaps the recto bracket at r16.23.
The clearest controls for a seven over a single
horizontal are v13.30 and v14.24. The v15.5 crop
does not resolve the foreground body well enough
to match either control or to copy the shape of
r16.23 into its transcription. Retain the seven
as an observation and leave the full form open.

To inspect the attribution, take the native verso
box (224, 1114, 353, 1176) and compare it with the
same box in the recto registered into verso
coordinates. The position-based equivalent is
`python inspect_signs.py SCANS sevens.png --context v15.5 r16.22 r16.23 v13.30 v14.24`.

### Separating the three, its stem and its upper bar

At **v15.8** the upper bar is much darker in the verso
image than on the registered recto. The rounded lobes
and long descender are visible beneath it. This differs
from the plain crossed three at **v15.10**, **v13.7**
and **r5.2**, and from the stemless three with an
upper bar at **v15.13**. Keep the overbar and
descender in the coordinate observation. The comparison
supplies no second example of the entire form.

At **v15.15** the apparent double downstroke overlaps
two dark upright strokes on the registered recto, so
the resemblance to **r6.23** cannot establish the
foreground outline. At **v15.23**, the short lower
horizontal and tall crossing upright align with recto
ink. The verso's two low curves remain visible, but a
comparison with **v7.2** shows no comparable raised
seven. Both positions stay unclassified.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-last-line-threes.jpg \
    v15.8 v15.10 v13.7 r5.2 v15.13 v13.22
python targets/medici733/inspect_signs.py SCANS /tmp/medici-last-line-bars.jpg \
    v15.15 r6.23 v3.18 v15.23 v7.2
~~~

### Can the preceding arm identify the ring?

With the corrected center at x712, the body of v15.18
is visible as a ring. Two high spots lie near the
preceding line. The short bar immediately above the
ring aligns with stronger recto ink. The dark downward
stroke beside the ring also shows on the recto. These
overlaps leave the ownership of the marks uncertain.

The preceding cipher position, v15.16, is a right arm
in family r4.2. Its immediate successor is the ring
because v15.17 was omitted as reverse ink. The reviewed
stream contains five classified ring families. None
occurs immediately after r4.2 anywhere else on either
face. This also rules out extending a fully classified
repeat through the arm and ring under any of those
five assignments. Keep v15.18 open.

~~~sh
python inspect_signs.py SCANS ring-context.png --context \
    v15.16 v15.18 v15.19 r16.11 r16.12
~~~

~~~python
from itertools import pairwise
from last_line import transcription

rows = list(transcription())
print(sorted({(r[5], r[7]) for r in rows if r[6] == "ring"}))
print([(a[2], b[2]) for a, b in pairwise(rows)
       if a[0] == b[0] and a[5] == "r4.2" and b[6] == "ring"])
~~~

### Treating the preceding arm as a possible filler

Family r4.2 has five classified occurrences. Temporarily
omit all five and search for nonoverlapping repeats
of two through eight fully classified signs. No repeat
uses a new adjacency created by the omissions.
For the terminal ring specifically, dropping v15.16
leaves the unresolved v15.15 as its predecessor.
Dropping v15.15 as well would put the ring after the
dotted left-open bracket v15.14, but that bracket has
no classified ring immediately after it elsewhere.
The trial supplies no basis for treating the arm as
filler or assigning the ring.

~~~python
from collections import defaultdict
from itertools import combinations

from last_line import transcription

rows = [(i, r) for i, r in enumerate(transcription()) if r[5] != "r4.2"]
for width in range(2, 9):
    groups = defaultdict(list)
    for i in range(len(rows) - width + 1):
        window = rows[i:i + width]
        families = tuple(r[5] for _, r in window)
        if window[0][1][0] == window[-1][1][0] and "?" not in families:
            joined = window[-1][0] - window[0][0] >= width
            groups[families].append((i, joined))
    print(width, [(i, j) for group in groups.values()
                  for (i, joined_a), (j, joined_b) in combinations(group, 2)
                  if j - i >= width and (joined_a or joined_b)])
~~~
