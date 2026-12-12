# Five recurring bases on the recto of folio 741

The [combined coordinate export](NOTES.md#combined-transcription-12-december-2026)
assigns 886 of 1,104 positions to 98 families. Counts with other
denominators below refer to earlier stages of the image review.

On lines 15 and 23, five consecutive signs share their bases in order. Only the first and third also share every observed mark. The sign before the run differs, as does the sign after it. An independent reader checked the marks and the boundaries against the reverse side. Among 250 fully classified windows of five signs, 16 pairs share all five bases. This pair alone has three mark changes. The count includes overlapping windows within longer repeated passages. The words remain unknown.

| Place in run | Base | Recto line 15 | Recto line 23 |
| --- | --- | --- | --- |
| 1 | Upper-left corner | r15.8, rising curl | r23.11, rising curl |
| 2 | Horizontal with shallow central loop | r15.9, two ticks below | r23.12, two ticks above |
| 3 | Right-projecting arm crossed by a second upright | r15.10, bare | r23.13, bare |
| 4 | Ring | r15.11, two points below | r23.14, bare |
| 5 | Horizontal ending in a right upright | r15.12, underline | r23.15, bare |

The reverse writing overlaps the loop and ring on line 15. The marks below both signs remain visible on the recto. High points near r15.10 and between r23.11 and r23.12 come from arches on the preceding lines. To inspect both faces at native coordinates, run the following command from this target directory with the scans listed in [the scan guide](WORKLOG.md).

```sh
python inspect_signs.py /path/to/scans five.png --passage five_base_variants
```

## A recurring corner followed by a loop

The same two base shapes can carry several different combinations of marks. These eight examples include three repeats of one fully marked pair, three of another and two of a third. The two parts have their own centers in the ledger. Their use as independent cipher units remains open.

| Corner | Following loop | First position of each pair |
| --- | --- | --- |
| Rising curl above | Two ticks below | r4.16, r15.8, v9.26 |
| Plain | Two ticks below | r15.26, v5.27, v14.19 |
| Underline projecting left | Two ticks above | r12.13, r15.17 |

The supposed bar over v14.19 appears darker on the opposite face. At r12.13 the lower bar is foreground and the possible high curl belongs to the reverse. At r11.10 a further short stroke at the foot of the upright makes the outline uncertain. At r13.7 a reverse-side stroke crosses the bracket near its lower arm. Neither ambiguous position enters the new pairs. Each group can be inspected with the comparison name from [the passage table](further-passages.tsv). The [independent corner and bracket check](corner-check.tsv) gives 36 observations, including additional combinations, competing assignments and marks shared between lines. For example, the upright on a foot between r7.35 and r8.29 occurs only once on the page. Its attachment is unresolved. At r22.23, the independent observer calls the first sign a corner, while the concordance retains a projecting arm. That example is outside the eight tabulated here.

## Updated sign stream

The [additional assignments](further-shapes.tsv) identify 29 previously unclassified signs. The [correction ledger](revised-shapes.tsv) changes four previous assignments. At v6.12 the two points under the bracket persist on the verso. At r10.16 and v2.9 the lower arm of a bracket distinguishes it from the simpler corner at r15.8. The revised stream identifies **800 of 1,110** foreground positions under 89 full-shape exemplars, leaving 310 open. Coverage is 509/692 on the recto and 291/418 on the verso. The two-lobed horizontal with a raised seven occurs at v7.2, v10.30 and v15.27. The long horizontal and shallow double sag distinguish it from a free-standing double cup.

```sh
python sign_stream.py --extended > extended.tsv
python sign_stream.py --bases > bases.tsv
```

Running the script without an option still reproduces the original 771-assignment stream used for the first letter and mark trials.

## Do the bases alone give Italian?

A trial on the revised stream assigns one Italian letter per base shape and discards its marks. It uses the same 60 restarts, 60,000 proposals and Machiavelli four-gram model as [the full-sign trial](LETTER-TESTS.md). All spans in both comparison tables and the earlier repeat table are masked before fitting and testing. Unclassified and masked units break the language-model context. The patchy manuscript transcription draws on both faces.

| Fit → test | Held-out positions | Log score per position | Mean after shuffling the test rows | One-sided randomization p |
| --- | ---: | ---: | ---: | ---: |
| Recto → verso | 238 | −2.965 | −3.139 | .052 |
| Verso → recto | 424 | −3.254 | −3.340 | .123 |

For each of 999 trials the fitted key stays fixed and its predicted letters are shuffled across the supported places in each test row. Both scores are above their shuffle means. The independently fitted keys agree on just **2 of 36** shared base assignments. The result is sensitive to small changes in the transcription. Before adding the three right-open bracket groups at the end of the supplement and revising r10.16 and v2.9, the shuffle p values were .011 and .009, and only one base assignment agreed.

A second comparison keeps each full sign at its actual position and instead randomizes which full forms share a base. Forms are sorted by total frequency on the unmasked faces. Base labels are shuffled within successive bands of ten forms, and each of 39 alternative groupings is fitted from scratch on each face. For this comparison, every run scores exactly the positions whose full form occurred in training. The observed grouping ranks **18th of 40** fitting the recto and **14th of 40** fitting the verso. Neither comparison establishes that a base carries a particular letter. Rankings depend on the model, the optimizer and the grouping control.

```sh
python letter_trial/bases.py /path/to/pg56498.txt --group-controls 39
```

## A twelve-sign passage across the first line break

Read from r1.13 to the end of the line, then continue through the first three signs of r2. All twelve base shapes recur at v5.6–17. A horizontal with a shallow loop and two high strokes comes just before the recto line break. On the verso it comes two places later. Putting that one sign in the corresponding place makes eleven of the twelve full forms agree. The remaining difference is above the right-projecting arm at r1.17 and v5.10. [Recto scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [Verso scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

| Part of the passage | Recto | Verso |
|---|---|---|
| First four forms | r1.13–16 | v5.6–9, same four forms. One lower dot at r1.14 is faint. |
| Right-projecting arm | r1.17, rising curl above | v5.10, dots above. One dot is clear and the lower one overlaps writing from the reverse. |
| Next three forms | r1.18–20, overbarred cup, loop with a foot, crossed cap | v5.11–13, same order |
| Three forms in differing order | r1.21 loop with high ticks at the line end, then r2.1 bracket, r2.2 seven with dots below | v5.14 bracket, v5.15 seven with dots below, v5.16 loop with high ticks |
| Last form | r2.3, tall zigzag | v5.17, tall zigzag |

Both immediate flanks differ. A third passage at r10.25–29 gives the crossed cap, bracket, dotted seven, ticked loop and zigzag in the verso order. The preceding round form at r10.24 remains unassigned. The reverse overlaps its left contour, leaving uncertain whether the loop closes. An independent model reader compared the original and reflected faces and recovered the three observed orders. About 50 native pixels of visible paper follow the last recto sign and 145 precede the first sign of the next line. Neither margin shows another foreground sign. The ordering assumes that the scribe continued from one line to the next. [Image comparison tool](inspect_signs.py)

Run `python order_check.py` here. It compares all windows of twelve fully classified signs, joining lines within each face and breaking at the clear Italian passage between v11 and v12. A window containing an unclassified position is excluded. There are 91 eligible windows and 3,721 nonoverlapping pairs. Only this pair contains the same inventory of twelve bases, counting repetitions. Moving the ninth sign to eleventh place gives the verso order. At width 11 the only two inventory matches are overlapping portions of this passage. At width 13 there are none. A separate implementation reproduced the 12-sign counts. The length was selected after inspecting the passage. The count describes this transcription and gives no probability that the phrases have the same meaning.

**A test for a candidate key.** Suppose the two twelve-sign passages read identically, and every full sign always gives one letter or nothing. The differently marked arms must give the same output, since they occupy the same position and everything else is a rearrangement of the same signs. The loop, bracket and dotted seven then have to read identically in both orders. If the loop is silent, that follows immediately. If it gives a letter, each of the two signs it crosses must either be silent or give that same letter. A key giving all three different letters therefore predicts different plaintext in the two passages. The missing key still leaves open which prediction is right. Even three identical letters cannot be rejected on spelling grounds alone. The clear dateline on this very letter contains *xiiij*. [Dateline on 741 bis recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134187)

A stricter key can be tested on two short stretches elsewhere on the verso. Suppose, in addition, that the writer used each letter’s alternate signs once each in a fixed rotation, with no reset inside the stretch. In that case two spellings of one letter cannot include two occurrences of one spelling with none of the other in between.

- **v5.4–10.** The dotted arm occurs at both ends. The five intervening forms include no curled arm. If the two twelve-sign passages have identical plaintext, the two arms must therefore both be silent under this stricter key.
- **v11.6–8.** Two copies of the loop with high ticks surround a single tall zigzag. The bracket and the dotted seven are both absent between the loops. Under the same hypotheses the loop must therefore be silent, or both the bracket and the dotted seven must be silent. The apparent lower ticks on the second loop are stronger on the recto.

These predictions apply to the joint hypotheses of identical readings, fixed letter-or-null values and strict rotation. A writer who chose alternate spellings freely could produce different results. For a direct image comparison run `python inspect_signs.py /path/to/scans check.png v11.6 v11.7 v11.8 v5.4 v5.10 r1.17`. [Earlier rotation test and its control on 734](DOUBLETS.md#did-the-writer-rotate-through-alternate-signs-for-each-letter) · [Verso scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

### Does the loop disappear in other copies of a phrase?

The change of order makes the marked loop a candidate for a silent sign. To test that suggestion on fresh material, exclude both twelve-sign passages and the five-sign parallel at r10.25–29 from both sides of the comparison. At each remaining occurrence of the loop, remove it and look for the resulting sequence of flanking signs, consecutive and in the same order, on the opposite face. Compare complete forms including their marks. Each source position counts once however many matches it has. Break at unclassified positions, excluded passages, and the Italian between v11 and v12. Ordinary cipher line breaks are continuous as in the twelve-sign search.

| Full signs taken on each side | Loop positions matching / eligible | All other centers matching / eligible |
|---|---:|---:|
| One | 0 / 10 | 18 / 456 |
| Two | 0 / 6 | 0 / 286 |
| Three | 0 / 3 | 0 / 186 |

The transcript contains 29 copies of the marked loop. After the exclusions, only ten have a known immediate neighbor on either side. None of those ten has its two neighbors together on the other face. Even among other signs the match is rare. The comparison supplies no independent example of the loop dropping out and leaves its value unresolved. A separate implementation reproduced all six counts. Run `python loop_context.py` in this directory.

## Does the seven-sign repeat extend across the line break?

With the latest coordinate export, there is one pair of
nonoverlapping eight-position windows with seven exact sign-family
matches and one unresolved position. It starts at **r6.21** and
**v2.16**. The eighth positions are **r7.1** and **v2.23**.
No nine-position pair meets the same criterion. The search keeps
the two faces separate and breaks at the clear passage on v12.

The comparison does not support extending the repeat. At v2.23
the flat head connects two short straight legs, with a separate
bar above, as at its classified counterpart r22.29. At r7.1
the visible post projects above and below the middle of the
mark, and the middle horizontal stroke touches the neighboring
ink. A separate overbar and two short legs cannot be made out.
Keep r7.1 unresolved. For the three native crops, take
`(x-31, y-28, x+48, y+31)` around (148,583) on 741r,
(972,256) on 741v and (1089,1515) on 741r. This comparison
leaves the seven-sign recurrence as the longest exact one.

Run from this directory:

```python
from collections import defaultdict
from itertools import combinations

from last_line import transcription

sections = defaultdict(list)
for face, line, reference, _, _, family, *_ in transcription():
    sections[face, face == "v" and int(line) >= 12].append((reference, family))

for width in (8, 9):
    windows = []
    for section, entries in sections.items():
        for start in range(len(entries) - width + 1):
            window = entries[start:start + width]
            if sum(family == "?" for _, family in window) <= 1:
                windows.append((section, start, window))
    for (a, i, first), (b, j, second) in combinations(windows, 2):
        if a == b and j - i < width:
            continue
        pairs = list(zip(first, second))
        matches = sum(left[1] == right[1] != "?" for left, right in pairs)
        gaps = [(left, right) for left, right in pairs if "?" in (left[1], right[1])]
        if matches == width - 1 and len(gaps) == 1:
            print(width, first[0][0], second[0][0], gaps)
```

## Ordered base repeats in the revised coordinate export

Ignoring dots, bars and curls above the bases gives one repeat of
eight consecutive base shapes and none of nine. The eight start
at **r1.13** and **v5.6**, within the previously identified
twelve-sign passage. Only the arm at **r1.17/v5.10** differs in
its recorded mark, a curl on the recto and dots on the verso.
The next positions break the exact order when the ticked loop
changes place.

When the same twelve base shapes may occur in a different order,
the revised export still gives only the known pair, among 11,530
nonoverlapping comparisons. The earlier export gave 3,721
comparisons at that length. Adding the later classifications
therefore exposes more complete stretches but no second example
of the same length. This result describes the surviving classified
positions. It does not establish that the arm's marks are redundant.

```sh
python order_check.py --coordinate-export --ordered --width 8
python order_check.py --coordinate-export --ordered --width 9
python order_check.py --coordinate-export --width 12
```

### Physical lines and repeated runs

Across the two faces, the current coordinate export gives nine
maximal exact runs of at least four classified signs and eleven
when just the ordered bases are compared. A run is maximal here
if it cannot be extended by another classified match at either
end. A question mark stops the match. The search allows a run
to cross an ordinary cipher line ending and breaks at the clear
Italian between v11 and v12.

All nine exact runs stay within lines. Two finish at a recto line
end but inside a verso line, r6.21–27 / v2.16–22 and r19.28–31 /
v3.15–18. The latter extends one place across the recto break if
marks are ignored. The right-terminal bars at r20.1 and v3.19
then agree. This is the only base run crossing a line end.
The eight-base
run at r1.13/v5.6 also stays within the lines, although the
twelve-sign comparison discussed above crosses a recto line
break once the loop's change of order is allowed. The physical
line endings give no common division for these occurrences.
This test concerns sign runs and supplies no plaintext word
boundaries.

Replay from this directory.

~~~python
from collections import defaultdict
from itertools import combinations

from last_line import transcription

sections = defaultdict(list)
for row in transcription():
    face, line = row[:2]
    sections[face, face == "v" and int(line) >= 12].append(row)

for field in (5, 6):
    starts = defaultdict(list)
    for section, rows in sections.items():
        for i in range(len(rows) - 3):
            signature = tuple(row[field] for row in rows[i:i+4])
            if "?" not in signature:
                starts[signature].append((section, i))

    def boundaries(rows, start, end):
        return (rows[start][2], rows[end - 1][2],
                rows[start][1] != rows[end - 1][1],
                end == len(rows) or rows[end][1] != rows[end - 1][1])

    print("full signs" if field == 5 else "bases")
    for bucket in starts.values():
        for (a, i), (b, j) in combinations(bucket, 2):
            if a[0] == b[0]:
                continue
            x, y = sections[a], sections[b]
            if i and j and x[i - 1][field] == y[j - 1][field] != "?":
                continue
            length = 4
            while (i + length < len(x) and j + length < len(y)
                   and x[i + length][field] == y[j + length][field] != "?"):
                length += 1
            print(length, boundaries(x, i, i + length),
                  boundaries(y, j, j + length))
~~~

### Could the three-way repeat share a silent sign?

Take the common `crossed_right_arm` and `crossed_three` as
anchors in the [three-way comparison](three-way.tsv). Between
them, r9.22–23 has the barred cup followed by the right bowl
with a foot. At r19.5–6 the barred left-open curl is followed
by the same bowl. At v8.12 there is just a plain left-open curl.
Under a fixed key with one letter or silence per sign, making
these three intervals read identically with exactly one silent
family requires the shared bowl to be silent and all three
remaining forms to give the same letter. This follows from
the lengths of the intervals and the bowl being the only
shared sign in the two longer intervals.

The replay checks the bowl elsewhere by removing it and
looking for its two immediate neighbors together on the
opposite face. It excludes the entire three-way comparison
and the previously described parallels on r1–2, r10 and v5.
The flanks match in 0 of 10 eligible occurrences of the
bowl and in 14 of 407 occurrences of other signs. The
small count supplies no positive witness for dropping the
bowl. This tests exact written neighbors. If the neighbors use
different signs for the same letter, a true silent sign could
still fail the test.

Allowing the two neighbors to match by base alone gives
4 of 10 for the bowl and 97 of 407 for the controls.
For instance, the flanks of r19.25 recur at v4.17–18.
The ring changes from dots below to a curl, and the
following bar keeps its seven-shaped mark. The other
candidates are v13.29, v14.7 and v14.23. These are
possible comparisons if marks can vary within a
plaintext value. Nearly a quarter of the controls
also match at this setting, and there is no known
reading to establish that the four matches are
deliberate omissions.

With two signs on each side, the base-only matches disappear
in all six eligible bowl occurrences and all 230 eligible
controls. Three of the four immediate bowl matches have
classifiable outer neighbors on the source line and fail the
longer test. The fourth, v14.23, is blocked by unclassified
signs at v14.21 and v14.25. For example, r19.25 has a cup
after its right-hand bar, while the candidate sequence at
v4.17–18 continues with a different form. The wider test is
too sparse to distinguish the bowl from controls, but the
immediate matches do not extend to four written bases.

~~~python
from collections import Counter, defaultdict
from itertools import groupby

from last_line import transcription

excluded = ((9, 18, 33), (19, 1, 17), (1, 13, 21), (2, 1, 3), (10, 17, 29))
excluded_verso = ((8, 6, 21), (5, 4, 17))


def check(match_field, radius):
    lines = defaultdict(list)
    for row in transcription():
        face, line, ref = row[:3]
        position = int(ref.split(".")[1])
        spans = excluded if face == "r" else excluded_verso
        if any(int(line) == number and first <= position <= last
               for number, first, last in spans):
            lines[face, line].append((ref, "?", "?"))
        else:
            lines[face, line].append((ref, row[5], row[match_field]))
    pairs = defaultdict(lambda: defaultdict(list))
    triples = []
    for (face, _), entries in lines.items():
        for classified, group in groupby(entries, lambda row: row[1] != "?"):
            if not classified:
                continue
            run = list(group)
            values = tuple(entry[2] for entry in run)
            width = 2 * radius
            for start in range(len(run) - width + 1):
                pairs[face][values[start:start + width]].append(run[start][0])
            for middle in range(radius, len(run) - radius):
                ref, family, _ = run[middle]
                flanks = values[middle - radius:middle] + values[middle + 1:middle + 1 + radius]
                triples.append((face, ref, family, flanks))

    trials = Counter()
    hits = Counter()
    bowl = "r10.18"
    for face, ref, family, flanks in triples:
        partners = pairs["v" if face == "r" else "r"].get(flanks, [])
        trials[family] += 1
        hits[family] += bool(partners)
        if partners and family == bowl:
            print(ref, partners)
    print(match_field, radius, hits[bowl], trials[bowl],
          sum(hits.values()) - hits[bowl], sum(trials.values()) - trials[bowl])


for radius in (1, 2, 3):
    check(5, radius)  # Full signs.
    check(6, radius)  # Match only the bases of the flanking signs.
~~~

The two unresolved outer signs of v14.23 can be compared
directly with the two recto candidates. At v14.21
(x932, y1081), a horizontal with a short descending stem
is visible above two vertically spaced dots. There is
another horizontal and upright higher up, near a dark
reverse-side stroke. The lower foreground strokes do not
show the two descending sides of the flat arch at r11.7.
At r3.3 the upright sits at the left end of its arm,
whereas the short descending stem at v14.21 sits well
inside its horizontal. At v14.25 (x1088, y1081) the
foreground staff has a rounded projection and a long
descending stroke, overlapping dark strokes on the reverse.
It offers no clear match for the barred cross at r3.6.
The alternative right edge, r11.10, is itself unresolved.
These comparisons give no positive four-sign extension
for the fourth bowl candidate. A later inspection provisionally
classified v14.25 as an unbarred right loop.
[Wider crop comparison](FOLIO-CHECK.md#unbarred-right-loop-at-v1425)
[Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

Recreate the paired crops with
`python inspect_signs.py /path/to/scans bowl-outer.png v14.21 r3.3 r11.7 v14.25 r3.6 r11.10`.

### Reading the obscured end of the three-way passage

At r19.11 (x527, y1330) the short overbar and the longer
horizontal beneath it are visibly darker on the recto.
The lower part of the putative descending stroke overlaps
a dark rounded letter on the verso. Compare r9.28 and
v8.17, both classified as the overbarred seven, with
r10.22 as an additional example. In r10.22 the lower
diagonal can be followed away from the bar. In r19.11
the dark lower ink gives no similarly secure end to the
stroke. The top is compatible with an overbarred seven
without establishing the whole sign.

At r19.12 the two tall ticks are distinct in the recto
crop. The dark rounded body and descending stroke below
them largely coincide with the reverse. At r19.14 a long
horizontal is visible, but the dark patch above it is
also present on the reverse and the outline does not
show the closed ring of r9.30 or r4.21. The verso
candidate v8.20 is itself crossed by dark reverse ink.

The reproducible match at this point remains four
signs across r9.24–27, r19.7–10 and v8.13–16.
Assigning r19.11 to the overbarred seven would extend
it to five. The current graphic evidence keeps that
extension provisional and leaves r19.12 and r19.14
unassigned.
[Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

Recreate the aligned crops with
`python inspect_signs.py /path/to/scans r19-end.png r19.11 r19.12 r9.28 v8.17 r10.22 r19.14 r9.30 v8.20 r4.21`.

### What the possible overbarred seven would change

A trial assignment of r19.11 to the overbarred seven
extends the three-way repeat to five full signs at
r9.24–28, r19.7–11 and v8.13–17. The two recto copies
would additionally agree on the preceding bowl, giving
a six-sign repeat beginning at r9.23 and r19.6.
The verso has no equivalent bowl immediately before
its copy. No seven-sign repeat is added by the trial,
and the longest confirmed exact repeat stays at seven.

The comparison holds the rest of the export fixed
and checks only contiguous positions on the same
physical line. It exposes which matches rely on the
unclassified r19.11 rather than using those matches
to certify that sign.

Replay from this directory.

~~~python
from collections import defaultdict
from last_line import transcription

rows = list(transcription())
for width in range(4, 8):
    variants = []
    for trial in (False, True):
        matches = defaultdict(list)
        for start in range(len(rows) - width + 1):
            window = rows[start:start + width]
            if window[0][:2] != window[-1][:2]:
                continue
            key = tuple("r10.22" if trial and row[2] == "r19.11" else row[5]
                        for row in window)
            if "?" not in key:
                matches[key].append(window[0][2])
        variants.append(matches)
    current, trial = variants
    print(width, [(current.get(key, []), refs) for key, refs in trial.items()
                  if len(refs) > 1 and current.get(key, []) != refs])
~~~

### Testing unclassified middle signs with classified neighbors

For each unclassified position, compare the ordered
neighbors on both sides with those around each
classified position. Use exact marked forms and
keep the middle out of the comparison. Require at
least one sign on either side. Within physical
lines, just two pairs share three such neighbors.
One is the already compared r19.14/r9.30 alignment.
The other matches r11.6 to v2.22. No pair has two
matching signs on each side. Joining physical lines
adds two three-neighbor pairs, r12.32/r21.9 and
r15.20/r10.30, both on the recto.

At r11.6 the writing shows a horizontal that ends
in a right upright, as at v2.22. The upper mark at
r11.6 looks like a detached bar. At v2.22 it has a
clear diagonal descent and looks like a seven.
The context therefore supports looking for a
right-terminal bar at r11.6. The full family stays
unassigned. The two joined-line candidates have
different middle shapes. The first compares a
terminal bar with a left-opening bracket. The
second compares a shallow double curl on a bar with
a crossed bar ending in an upward hook. Those
matches give no grounds to fill either gap.

Crop around the coordinates in the current export
using the archive images named in
`source-images.sha256`. In particular r11.6 is
at (284, 831) in A0001669 and v2.22 at (934, 259)
in A0001670. A crop extending 55 pixels horizontally
and 30 above to 25 below shows the different upper
marks. [Recto scan](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137/A0001669.ptif/full/full/0/default.jpg)
· [Verso scan](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137/A0001670.ptif/full/full/0/default.jpg)

Replay from this directory.

~~~python
from collections import defaultdict
from itertools import groupby
from last_line import transcription

for grouping in (2, 1):
    streams = [list(g) for _, g in groupby(transcription(), lambda row: row[:grouping])]
    for left, right in ((1, 2), (2, 1), (2, 2)):
        known = defaultdict(list)
        gaps = []
        for line in streams:
            for i in range(left, len(line) - right):
                context = tuple(row[5] for row in line[i-left:i] + line[i+1:i+right+1])
                if "?" in context:
                    continue
                ref, family = line[i][2], line[i][5]
                if family == "?":
                    gaps.append((ref, context))
                else:
                    known[context].append(ref)
        print(grouping, left, right,
              [(ref, match) for ref, context in gaps for match in known[context]])
~~~

### Resolving the upper bar at r11.6

A second comparison used the opposite face registered
to r11.6 and three instances of a right-terminal bar
with a detached upper bar. The recto shows the
detached stroke in the same position as r3.28 and
v6.25, with a similar slight downward slope to the
right. The opposite face accounts for the darker
curl below the bar and the loop just to its right.
It has no comparably dark stroke that would account
for the upper bar. The comparator v2.22 instead has
a diagonal descending from the right of its upper
stroke. Assign r11.6 to the existing r16.21 family
in the [coordinate export](last-line-review.tsv).
This supersedes the open reading in the comparison
above. The three common neighbors therefore surround
two forms of the same base with different marks.

```sh
python inspect_signs.py /path/to/scans r11-terminal-bars.png r11.6 r3.28 r16.21 r20.1 v6.25 v2.22
python last_line.py
```

The export now classifies **832 of 1,107** positions,
with **95** repeated full forms and **275** unclassified
positions. Within-line exact sequences common to both
faces still number 12, 7, 3, 1 and 0 at lengths four
through eight, respectively. Adding r11.6 contributes
two newly classified adjacent pairs, neither with
equal forms or bases. There are now 636 classified
adjacent pairs.

### Three more right-terminal bars

Comparing the original and registered opposite faces
supports three further assignments to existing families.

| Position | Family | Foreground and reverse strokes |
| --- | --- | --- |
| r12.32 | r18.14 | Plain right-terminal bar, as in r5.35. The curve at the left coincides with a dark loop on the verso. The crossed upright below belongs to the next recto line. |
| r17.18 | v7.21 | Right-terminal bar with a detached bar below, as in r5.13. The large descending curl crossing the left side is dark on the verso. |
| v11.10 | r16.21 | Right-terminal bar with a detached bar above, as in v15.3. The two strokes above that bar and the loop at the right end coincide with dark recto ink. |

The joined-line neighbor match for r12.32 points to
a bracket at r21.9. The new assignment confirms
that the center of that match has a different form.
At r13.17 and r16.25 the overlaid lines still leave
which strokes belong together uncertain. At v11.20
several dark reverse strokes pass through the center
and upper mark. Those positions remain unassigned.

```sh
python inspect_signs.py /path/to/scans terminal-bars.png r12.32 r5.35 r17.18 r5.13 v11.10 v15.3 r13.17 r16.25 v11.20
python last_line.py
```

The export classifies **835 of 1,107** positions in 95
full families. The distinct exact sequences common to
both faces still number 12, 7, 3, 1 and 0 at lengths
four through eight, within physical lines. Among 640
classified adjacent pairs, zero repeat the full form
and five repeat the base with a different mark.

### A raised curl on the recto

The two established right-terminal bars with a detached
rising curl are v5.1 and v6.23. At r14.7 the same curled
stroke rises above a short right-terminal bar. The
straight stroke immediately below the curl coincides
with dark ink on the registered verso. The recto
therefore supplies a third occurrence of this family.
At r5.14 the mark above the terminal bar is shaped
like a short upright on a base. The apparent parallel
at r8.1 is dark on the registered reverse, so it gives
no secure second occurrence. The dots around v7.19
also coincide with ink on the other side. Those
two doubtful comparisons remain open.

```sh
python inspect_signs.py /path/to/scans terminal-curls.png r14.7 v5.1 v6.23 r5.14 r8.1 v7.19
python last_line.py
```

The transcription now classifies **836 of 1,107**
positions in 95 full families. The new assignment adds
one classified within-line adjacent pair, for a total
of 641. The exact cross-face sequence counts at lengths
four through eight remain 12, 7, 3, 1 and 0.

### The ring over reverse handwriting on r12

At r12.19 the recto shows a dark closed ring.
The registered reverse places the darkest run
of ordinary cursive along the lower edge.
No attached dot or bar remains visible beyond
those interfering strokes. Compare the plain
ring at r11.28 and the lower dots in the
marked ring two places later at r12.21.
The comparison supports assigning r12.19 to
the plain ring family r2.17, as anticipated
by the probable reading in the shape table.

The same inspection leaves several distinct
doubts. At r20.26 the rounded body has a break
at the top under its detached bar. At r8.29
the two dots below and the raised upright on
a bar both appear to be foreground, but the
upright lies between lines. At v1.8 the spot
inside the ring aligns with dark reverse ink,
and some of the outer contour also coincides
with that shadow. Their full sign assignments
remain open.

```sh
python inspect_signs.py /path/to/scans ring-comparison.png r12.19 r11.28 r12.21 r20.26 r4.21 r8.29 v1.8 --context
python last_line.py
```

The export now classifies **837 of 1,107**
positions in 95 families. One additional
classified adjacent pair brings the total to
642, with no exact repetition and five
same-base pairs. The exact cross-face counts
at lengths four to eight remain 12, 7, 3, 1
and 0, respectively.

### Two left-opening brackets

At r2.25 the foreground has a short upper and
lower bar extending left from a right upright.
The longer rising stroke near the right of the
bracket is dark on the registered reverse.
Compare the plain left-opening bracket at
r17.17. The r2.25 contour supports assigning
it to that family.

The last group of v14 has the same opening
direction and an upper bar displaced slightly
to the right, as can be seen on the wider
unregistered crop. The preceding horizontal
has a separate upper bar farther left. Compare
the detached mark of r15.1. The reverse image
is incomplete near the outside edge, but the
two marks and their separate host signs are
visible on the original verso. Assign v14.29
to the overbarred family r15.1.

The lower arm at r14.9 coincides with a dark
reverse stroke. Its curl is visible, but the
base remains uncertain. The inverted T marks
at v7.6 and v8.25 still prevent grouping them
with the simple underlined brackets.

```sh
python inspect_signs.py /path/to/scans bracket-comparison.png r2.25 r17.17 v14.29 r15.1 r14.9 r12.23 --context
python last_line.py
```

The coordinate export now classifies **839 of
1,107** positions in 95 families. There are
643 classified within-line adjacent pairs,
five with the same base and none with the
same full form. The exact cross-face repeat
counts at lengths four through eight remain
12, 7, 3, 1 and 0.

### Two stem-and-bar assignments

The upright at r16.5 rises from a horizontal
bar. A second bar and part of a curved stroke
are darker on the registered verso and cross
the area below the recto base. The lower
dots also align with the verso ink. Compare
the unmarked r16.12 on the same line. The
foreground at r16.5 fits its family.

At v11.5 a central stroke goes down from
the top bar, with a detached short underline
below. The apparent pair of arms projecting
to the right are dark on the registered recto.
Compare the underlined downstroke at v13.1,
in family v7.1. The unclassified r20.27 has
an underline but its principal stem rises
above the bar. Its clean appearance near the
margin does not make it a member of the
underlined downstroke family. The overlapped
v9.10 and v9.20 also stay open.

```sh
python inspect_signs.py /path/to/scans upright-comparison.png r16.5 r16.12 v11.5 v13.1 r20.27 v9.20
python last_line.py
```

The coordinate export classifies **841 of
1,107** positions in 95 families. Among
646 within-line classified adjacent pairs,
five repeat a base and zero repeat the full
form. The exact cross-face counts at lengths
four through eight remain 12, 7, 3, 1 and 0.

### Spacing around the seven-sign repeat

Use native horizontal sign centers from the coordinate
export, excluding reverse ink as the export does. The
six successive center distances inside the r6 copy
are **45, 42, 45, 35, 28, 38 pixels**. Inside v2
they are **40, 43, 48, 32, 25, 44 pixels**. The
within-line medians, with unclassified foreground
positions included, are 40 and 37.5 pixels,
respectively. The third internal gap is the widest
in the verso copy and ties for widest in the recto
copy. The fifth is the narrowest in both. The close
correspondence can reflect the sizes and pen spacing
of the repeated forms. The source crop shows no
distinct delimiter at the third gap.

The gap leading into the recto copy is **47
pixels**, larger than its internal gaps. The one
leading into the verso copy is **61 pixels**, its
line's largest center gap. A ring visible within
that gap is reverse ink at x671. At the end of the
verso copy the next foreground center is only
**38 pixels** away, close to its line median.
The recto copy ends at the physical line ending.
Thus both copies have relatively wide spacing
before the first repeated sign. Only one face
allows a same-line comparison after the last.
The distances are between centers, so they include
part of each adjacent sign's width and cannot
establish a word division by themselves.

```sh
python inspect_repeat.py /path/to/scans repeat-spacing.png
```

Replay the coordinate distances from this directory.

~~~python
from itertools import groupby, pairwise
from statistics import median
from last_line import transcription

lines = {key: list(group) for key, group in groupby(transcription(), lambda row: row[:2])}
for face, line, start, end in (("r", "6", 945, 1178), ("v", "2", 702, 934)):
    centers = [int(row[3]) for row in lines[face, line]]
    spacings = [b - a for a, b in pairwise(centers)]
    first, last = centers.index(start), centers.index(end)
    print(face, line, median(spacings), max(spacings), spacings[first:last])
    print("preceding", spacings[first-1], "following", spacings[last:last+1])
~~~

### Leading and trailing gaps at the other exact repeats

There are seven pairs of maximal, within-line exact
repeats of four or more signs between the two faces.
For each gap, rank its center distance among all
foreground center distances on the same line.
A rank of 23/26 means that 23 of the 26 gaps are
strictly smaller. Unclassified foreground signs
are included when measuring the gaps.

| Starts | Length | Leading ranks, recto and verso | Trailing ranks, recto and verso |
| --- | ---: | --- | --- |
| r1.13, v5.6 | 4 | 3/20, 2/27 | 12/20, 5/27 |
| r1.14, v6.16 | 4 | 19/20, 19/27 | 18/20, 20/27 |
| r6.21, v2.16 | 7 | 23/26, 27/28 | line end, 14/28 |
| r9.24, v8.13 | 5 | 2/32, 1/28 | 29/32, 26/28 |
| r19.7, v8.13 | 4 | 7/30, 1/28 | 27/30, 15/28 |
| r10.17, v5.4 | 6 | 10/29, 6/27 | 2/29, 5/27 |
| r10.25, v5.13 | 5 | 24/29, 7/27 | 19/29, 15/27 |

The seven-sign repeat is the only one in this set
with both leading ranks above three quarters.
The five-sign r9.24/v8.13 pair shows the opposite
pattern. On the scan the marks immediately before
those starts belong to different foreground
signs, despite their short center distances of
22 and 26 pixels. The six-sign r10.17/v5.4 pair
has neither wide leading nor wide trailing gaps.
The comparison shows that the wide lead of the
longest repeat is unusual among these repeats.
It provides no general spacing rule for word
boundaries. Some rows share positions and the
ranks are descriptive.

```sh
python inspect_signs.py /path/to/scans repeat-flanks.png r9.23 r9.24 r9.28 r9.29 v8.12 v8.13 v8.17 v8.18
```

Replay from the target directory.

~~~python
from collections import defaultdict
from itertools import combinations, groupby, pairwise
from last_line import transcription

lines = {key: list(rows) for key, rows in groupby(transcription(), lambda row: row[:2])}
distances = {key: [int(b[3]) - int(a[3]) for a, b in pairwise(rows)]
             for key, rows in lines.items()}
starts = defaultdict(list)
for key, rows in lines.items():
    for i in range(len(rows) - 3):
        signature = tuple(row[5] for row in rows[i:i+4])
        if "?" not in signature:
            starts[signature].append((key, i))

def gap(key, i):
    if not 0 <= i < len(distances[key]):
        return None
    within = distances[key]
    value = within[i]
    return value, sum(d < value for d in within), len(within)

for bucket in starts.values():
    for (a, i), (b, j) in combinations(bucket, 2):
        if a[0] == b[0]:
            continue
        x, y = lines[a], lines[b]
        if i and j and x[i-1][5] == y[j-1][5] != "?":
            continue
        size = 4
        while i+size < len(x) and j+size < len(y) and x[i+size][5] == y[j+size][5] != "?":
            size += 1
        print(size, x[i][2], y[j][2], gap(a, i-1), gap(b, j-1),
              gap(a, i+size-1), gap(b, j+size-1))
~~~

### The relative order of the two faces

Using left-to-right coordinate order on each
written line, there are 24 distinct full-form
triples common to the two faces and 12 common
four-sign sequences. No fully classified recto
triple or longer sequence reappears in reverse
order on the verso. Collapsing marks to bases
gives three reversed triples, but no reversed
run of four or more bases.

Repeat the comparison with exactly one
unclassified position across the two candidate
windows. This counts pairs of occurrences rather
than distinct sequences.

| Compared forms | Length | Same order | Reverse order |
| --- | ---: | ---: | ---: |
| Full signs | 4 | 8 | 0 |
| Full signs | 5 | 3 | 0 |
| Full signs | 6 | 2 | 0 |
| Bases | 4 | 17 | 4 |
| Bases | 5 | 5 | 0 |
| Bases | 6 | 3 | 0 |

The full-form four-sign matches link six
recto–verso line pairs. These joins form three
disjoint groups of two, three and four lines.
A trial that reverses one entire face would
therefore lose multiple separated matches.
This checks relative reading order. Reversing
both faces preserves the matches, so the test
does not establish absolute reading direction
or rule out local rearrangements.

Replay from the target directory.

~~~python
from itertools import groupby, product
from last_line import transcription

lines = [list(g) for _, g in groupby(transcription(), lambda row: row[:2])]
for field in (5, 6):
    for size in range(3, 8):
        windows = {
            face: [tuple(row[field] for row in line[i:i+size])
                   for line in lines if line[0][0] == face
                   for i in range(len(line) - size + 1)]
            for face in ("r", "v")
        }
        for reverse in (False, True):
            recto = windows["r"]
            verso = [seq[::-1] if reverse else seq for seq in windows["v"]]
            exact = ({seq for seq in recto if "?" not in seq}
                     & {seq for seq in verso if "?" not in seq})
            r = [seq for seq in recto if seq.count("?") <= 1]
            v = [seq for seq in verso if seq.count("?") <= 1]
            partial = sum(a.count("?") + b.count("?") == 1
                          and all(x == y or "?" in (x, y)
                                  for x, y in zip(a, b, strict=True))
                          for a, b in product(r, v))
            print(field, size, reverse, len(exact), partial)
~~~

### 12 December 2026 — Three uncertain signs in the loan continuation

At v12.5 the downward stroke at the left and its
rightward cap are darker on the written face. The
opposing bracket and nearest upper point register
with dark ink on the reverse. The visible foreground
shape matches the plain upper-left corners at r15.26
and v5.27, so add v12.5 to that family.

At v12.3 several strokes lie across the foreground
position, including an opposing bracket clear on the
reverse. The lower foreground form is still obscured.
At v12.9 a diagonal crosses a horizontal with no visible
right hook or upright. The controls r15.22 and r12.9
have those endings, and r10.25 has an additional
left leg. Keep both forms unclassified.

Replay the registered comparisons from this directory.

~~~sh
python inspect_signs.py /path/to/scans /tmp/loan-corners.png \
    v12.3 v12.5 r15.26 v5.27 v14.19 r15.17 r10.20 v6.6
python inspect_signs.py /path/to/scans /tmp/loan-bars.png \
    v12.9 r15.22 r12.9 r10.25 r3.5 r7.29 r17.5
python last_line.py
~~~

The export now classifies 842 of 1,107 positions in
95 families. The only repeats among the first 17 positions
of the continuation remain v12.4/v13.3 and v12.1/v13.4.

### 12 December 2026 — Withdrawing the match to the plain crossed bar

The diagonal at r8.24 crosses a bar like v12.9. In the wider crop,
the bar continues to the right hook at r8.25. The [joined sign](LAST-LINE.md#a-bar-counted-twice-on-recto-line-8)
takes the r15.22 family. This removes the only proposed partner
of v12.9, which returns to the unassigned positions.

The previous candidates r8.10 and r7.18 have an angular
descending terminal. At v13.12 the reverse is dark across
the center and right of the form, where a second horizontal
or a terminal stroke may lie. Leave that last comparison
unresolved. Replay from this directory.

~~~sh
python inspect_signs.py /path/to/scans /tmp/crossed-bars.png --context \
    v12.9 r8.24 r8.10 r7.18 v13.12
python last_line.py
~~~

The combined export classifies 886 of 1,104 positions in 98 families.
The new pair adds no shared adjacent pair or longer exact
cross-face sequence. The first 15 signs of the loan
continuation still have no repeated assigned family.

### Repeats involving the two newly classified right-hand loops

The assignment at r12.5 creates a two-sign repeat at
**r12.5–6** and **v3.23–24**. The loop at v2.8 adds
one more two-sign match if only base shapes are used,
between **r9.7–8** and **v2.7–8**. Neither yields a
fully classified repeat of three through six signs,
even when ordinary line breaks are joined.

Allowing one unclassified aligned position produces
two short candidates. The full-form match at r12.5
could extend if v3.25 matched r12.7. The registered
scan shows a closed ring at v3.25 and a bar with a
downstroke at r12.7. The second candidate, under
the base-only comparison, would extend the match
beginning at v2.7 backwards to v2.6 and r9.6. The
crop shows a squared descending corner at v2.6 and
a horizontal dipping near the middle at r9.6.
Neither image check supports the extra position.
A later review [classifies v3.25 as a bare ring](FOLIO-CHECK.md#bare-ring-at-v325).
R9.6 remains unclassified.

Replay the image comparison with
`python inspect_signs.py /path/to/scans loops.png r12.5 r12.6 r12.7 v3.23 v3.24 v3.25 v2.6 r9.6`.
For the sequence comparison, use the same sections
as in the [cross-line loan test](LETTER-TESTS.md#exact-repeats-in-the-loan-continuation).
Enumerate lengths two through six, keep only matches
touching r12.5 or v2.8, and compare once with no
unclassified alignments and once with exactly one.
