# Repeated signs on folio 741

The only apparent immediate repetition in the previous sign stream came from entering one drawn sign twice. After checking the opposite face, the current transcription of Medici 733 has **zero identical signed forms among 613 adjacent pairs** where both positions are classified and on the same manuscript line. The other positions and line boundaries limit this observation. The letter remains unread.

## Two joins on recto line 12

At r12.8–9 a single horizontal runs through a slanted stroke and ends in an upright on the right. The slant and the terminal can be compared with r6.18 and r9.32. The pair of dots below the terminal is darker on the verso. Turn to the verso in its normal orientation and the dots sit immediately after *mille ducati* and before *Il che* in the sentence about the requested loan. They are punctuation on that face. We retain the existing family reference r12.9 for the whole sign.

Immediately to the right, r12.10–11 share an upright at the left and one rightward arm. A short detached dash above is darker on the recto. The minims beneath are clearer in the verso writing. We retain r12.10 for this sign and assign it to the overbarred arm at r4.2. At v9.23 the opposite-face ink obscures the upper strokes, making it a weaker comparator. The closely spaced strokes at the left of the first join make its starting boundary less certain. A second model reader described both joins before being shown the proposed corrections and located the colon independently. [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186) · [Position changes](line12-joins.tsv)

The middle sign at v14.4 also matches r4.2 including the detached overbar. The revisions give 514 classified forms on the recto and 301 on the verso, out of 690 and 418 working positions respectively. The result is **815 of 1,108** in 92 repeated full-shape families. The earlier 771- and 800-position trial inputs retain their original positions. [Previous 815-of-1,110 edition](https://github.com/minimumnz/cyphersolver/tree/17ce4e1a53c795f3d14f67825cac82fb7b1f264e/targets/medici733)

## A limit on strict alternation

On r21.21–24, a crossed angular form occurs at both ends of a four-sign sequence. The two intervening forms are a bracket with a raised curl and a horizontal with two upper ticks. On v6.1–4, an arm on a left upright likewise recurs after two intervening signs. Both spans have four distinguishable bases. In each case three steps bring the reader back to the first form. A strict alternation between two disjoint sets of written forms would put the first and fourth forms in opposite sets. It cannot accommodate either span if every sign advances the alternation once. Systems with shared forms, skipped signs or internal resets remain possible. The [previous statistical fit](LETTER-TESTS.md#a-simpler-two-class-test) measured a tendency for neighboring signs to fall in different classes.

## A control from the following day's letter

The published key for document 734 lets us see when repeated plaintext letters actually produce repeated cipher signs. Its twelve lines contain ten within-line doubled letter pairs. Six of the seven instances of *ss* have one or two intervening nulls (signs with no plaintext value). The seventh, in *messer*, is written as two adjacent copies of the same sign. The transcriptions and key are the earlier contributors’ work. Brice Dudout later compared an independent transcription. [Original submission and credit](https://github.com/dbourdeau/cyphersolver/issues/1159) · [734 sign key](../medici1521/KEY.tsv)

| Written sign sequence | Decoded double | Where it occurs in 734 |
| --- | --- | --- |
| J J | ll | *Martelli*, line 2 |
| I P | tt | *lettere*, line 2 |
| W N O W | ss | *presso*, line 5 |
| W O W | ss | *fussi*, line 5 |
| AA N W | ss | *messere*, line 7 |
| W W | ss | *messer*, line 8 |
| W N W | ss | *fussi* and *possibile*, line 9, and *facessi*, line 11 |
| A M | nn | *Giouanni*, line 11 |

Among 226 neighboring plaintext letter pairs within lines, nulls intervene in 6 of 10 doubles and 4 of 216 unequal pairs. Searching the raw cipher for two identical signs separated by one sign finds 17 windows in 734. In four, the middle sign is a null and the outer signs represent a double. In the other thirteen the middle sign represents a letter. The adjacent *tt* and *nn* use different signs for each copy of the plaintext letter. A separate reconstruction from the published key and sign positions reproduced these counts.

In 733, seven three-sign windows have classified, identical outer signs. Each window has a different outer form. Six middle forms can be classified and all six differ. Two of these middles, r23.9 and v2.27, have an upright on a horizontal base, but only v2.27 has a detached rising curl, as at r5.17. V1.17 remains unassigned. A separate image reading initially grouped r23.9 and v2.27 together and distinguished them after checking the detached strokes on both faces. The seven windows provide no recurring middle sign comparable to N in *W N W*. The two documents use different ciphers. No null or plaintext value follows from these comparisons.

## Reproduce

From the target directory, run the following commands. The image commands use the original scans retrieved by the existing fetch script. The upper panel of each image shows the named face and the lower panel its registered reverse. The analytic script uses same-line positions, excludes bracketed deletions in 734 and keeps its active nulls. For the immediate-repeat baseline, it calculates the exact expected count after shuffling classified signs only among their occupied positions within each line. This gives 9.41 for 733 and 13.78 for 734, compared with observed counts of zero and two. The shuffle removes language structure as well as any cipher-writing habit.

~~~sh
sh fetch-scans.sh
python inspect_signs.py . joins.png r12.7 r12.8 r12.9 r12.10 r12.11 --context
python inspect_signs.py . controls.png r6.18 r9.32 r4.2 v9.23 v14.4
python inspect_signs.py . four-positions.png r21.21 r21.22 r21.23 r21.24 v6.1 v6.2 v6.3 v6.4
python doublets.py
python sign_stream.py --latest
~~~

## Did the writer rotate through alternate signs for each letter?

One way to hide repeated letters is to give a letter several signs and use them in a fixed order. Folio 741 places a limit on that explanation. With the present transcription and a fresh start allowed on every line, **six drawn forms cannot have a partner in such a rotation**. At least 19 separate rotations, including those of length one, would be needed to account for all 92 classified forms under that rule. These figures constrain the choice of signs. They give no letter values.

Consider a letter written successively as A, B, C, A. Between one A and the next, both B and C must appear, however many other letters or unrelated null signs intervene. Any form absent from a fully transcribed interval between successive As cannot be an alternate for A. Two such intervals with no intervening form in common leave A without any alternate. This test assumes each sign belongs to one value, appears once per turn in that value’s rotation and keeps its place between the occurrences under comparison.

On verso line 5, the right-bowled sign with a foot to the left is recorded at positions 5, 12 and 19. The six intervening signs in the first interval have no full marked form in common with the six in the second. On recto line 12, the angular crossed seven is recorded at positions 22, 28 and 31. The last interval contains a rectangle and a horizontal ending in an upright. Neither form occurs between 22 and 28 in the current copy. A separate image reader recognized the recurring crossed construction, but found the middle occurrence denser and some intervening marks hard to assign. The last bowl on v5 also overlaps ink from the reverse. The table includes a check that discards both disputed positions. [Florence, 741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

| Evidence used | Complete recurrence intervals | Pairs excluded, of 4,186 | Forms with no possible partner | Minimum number of cycles established |
| --- | ---: | ---: | ---: | ---: |
| Each physical line separately | 26 | 1,589 | 6 | 19 |
| Cipher lines joined within each section | 31 | 1,723 | 8 | 21 |
| Each line separately, original high-confidence positions only | 9 | 692 | 1 | 9 |
| Cipher lines joined, original high-confidence positions only | 10 | 774 | 1 | 10 |
| Each line separately, omitting r12.28 and v5.19 | 22 | 1,579 | 3 | 18 |

All five tests break at every unclassified position. The joined version also breaks at the turn of the leaf and at the ordinary Italian between v11 and v12. It assumes that the rotation continues across the remaining line ends and that the margins conceal no intervening sign. The original confidence ratings concern the position readings and predate later shape comparisons. The six forms without a partner in the first test are r10.18, r10.19, r10.25, r12.9, r17.5 and r20.17. Each has a recurrence with a fully classified interior, so a previously unseen sign could not supply a missing partner there either.

Run `python cycle_test.py` from the target directory. The script prints a set of mutually incompatible forms for each lower bound. A second model independently reproduced the bounds and pair counts. On generated text that actually cycles through four groups of signs, all ten true within-group pairs pass. On neighboring document 734, **all seven pairs of signs known to represent the same letter fail**. For example, C and R both encode *c*, but line 4 positions 15–18 read `C X E C`, with no R between the two Cs. An excluded pair in 733 could likewise represent the same letter if the writer chose signs freely. A key that reuses forms for different values, resets within the tested intervals, or gives some signs a separate function needs its own test. [734 transcription](../medici1521/transcription-revised.txt) · [734 key](../medici1521/KEY.tsv) · [Reproduction script](cycle_test.py)

### Recheck with the 95-family coordinate export

The revised export still has 26 complete same-line recurrence
intervals, and the same six families cannot have a partner under
the fixed-rotation hypothesis. The lower bound stays at 19
cycles, or 21 if cipher lines are joined within each section.
The absolute number of excluded same-line pairs rises from
1,589 to 1,649, while the number of possible pairs rises from
4,186 to 4,465. The excluded share thus falls from 38.0% to
36.9%. The test using only the original high-confidence
positions still establishes a lower bound of nine cycles.

Run `python cycle_test.py --coordinate-export`. The
option also runs the four-cycle generated control and the
comparison with document 734. The default reproduces the
older result. The bounds apply to a fixed rotation and
supply no plaintext values.

### A three-sign constraint that the pair test misses

The pair test allows each pair from the three families
`r1.3`, `r1.10` and `r1.18` to share a cycle. All three
cannot belong to the same fixed cycle. Delete every other
sign from the fully classified stretch **r1.3–10** and the
cross (`r1.3`) is immediately followed by the double cup
with ticks below (`r1.10`). Do the same on **v4.7–9** and
the cross is immediately followed by the overbarred cup
(`r1.18`). A fixed cyclic order would give the cross the
same successor in both projections, even if the full cycle
included additional forms.

This adds an exclusion that cannot be expressed as an
exclusion of any single pair from these three families.
It depends on the same assumptions about sign values and
resets as the earlier test and supplies no plaintext.
From the target directory:

```python
from cycle_test import find_conflicts, target_rows
from itertools import combinations

forms = ("r1.3", "r1.10", "r1.18")
rows = target_rows(coordinate_export=True)
conflicts, _ = find_conflicts(rows)
assert all(right not in conflicts[left] for left, right in combinations(forms, 2))
for start, end in (("r1.3", "r1.10"), ("v4.7", "v4.9")):
    row = next(row for row in rows if start in dict(row))
    refs = [ref for ref, _ in row]
    span = row[refs.index(start):refs.index(end) + 1]
    assert all(family is not None for _, family in span)
    print([(ref, family) for ref, family in span if family in forms])
```

### Exhaustive three-sign check

Run `python cycle_test.py --coordinate-export --triples`.
For each triple that passes all three pairwise tests,
require every observed step in its projected sequence to
agree with one of the two cyclic orders. A pair of steps
can force opposite orders even when they have neither a
shared source nor a shared destination. An unclassified
position breaks the projected sequence.

| Evidence used | Triples that pass the pair test | Triples that require both orders |
| --- | ---: | ---: |
| Each physical line separately | 67,597 | 9,304 |
| Lines joined within cipher sections | 62,296 | 11,445 |
| Each line separately, original H ratings only | 105,996 | 4,482 |

A direct enumeration of the two orders reproduces the
same-line count. The five pairwise-compatible triples in
the generated fixed-rotation control all pass. These are
additional restrictions on groups of homophones in a
strictly rotating key. They do not restrict a writer who
selects homophones freely.

## Adjacent forms in the 831-position export

The coordinate export now has 634 same-line pairs in
which both positions are classified. None repeats an
entire marked sign. Five repeat the base shape and
change the marks.

| Pair | Base | Marks in order |
| --- | --- | --- |
| r3.27–28 | right-terminal bar | dots below, overbar |
| r5.16–17 | upright on a base | plain, curl |
| r22.15–16 | right arm | dots above, curl |
| r22.22–23 | right arm | dots above, curl |
| v7.29–30 | right arm | curl, plain |

The two recto arm pairs show the same change in the
same order. The two upper dots in each first form
stand separately above the horizontal. The second
form has a rising curl. The verso pair has a curl on
the first arm and no corresponding stroke above the
second. The [older count](#reproduce) uses the previous
815-position transcription. The result for the new
export sustains the absence of exact repeats and
shows that a base can recur immediately with changed
marks. Without a key these pairs cannot be read as
plaintext doubles.
[Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

Shuffling the classified positions within each physical
line gives an expected 9.44 exact repeats or 22.80 base
repeats. This control preserves sign frequencies and
the location of gaps while removing the order of the
ciphertext.

Replay from this directory.

~~~python
from collections import Counter, defaultdict
from last_line import transcription

lines = defaultdict(list)
for row in transcription():
    lines[row[:2]].append(row)

for field in (5, 6):
    expected, eligible = 0.0, 0
    matches = []
    for line in lines.values():
        counts = Counter(row[field] for row in line if row[field] != "?")
        size = sum(counts.values())
        pairs = [(a, b) for a, b in zip(line, line[1:])
                 if "?" not in (a[field], b[field])]
        eligible += len(pairs)
        if pairs:
            expected += len(pairs) * sum(n * (n - 1) for n in counts.values()) / (size * (size - 1))
        matches.extend((a[2], b[2]) for a, b in pairs if a[field] == b[field])
    print(field, eligible, round(expected, 2), matches)
~~~

### Context of the two arm pairs on r22

The dotted-to-curled pair occurs only at r22.15–16
and r22.22–23. The reverse order is absent among
classified same-line pairs. Each recto pair continues
differently. A double cup with upper ticks follows
the first, and a looped bar with upper ticks follows
the second. The preceding sign at r22.21 is unclassified.

Elsewhere the dotted arm has eleven classified
same-line successors in eight families. The curled
arm has nineteen in sixteen families. Four successor
families occur after both arms. The full signs therefore
occur in some of the same immediate contexts. Neither
the repeated order on r22 nor the successor counts
establish a common letter value. The stretches on r22
also contain gaps, so their labels alone give no secure
longer shared passage.

Replay from this directory.

~~~python
from collections import Counter
from last_line import transcription

rows = list(transcription())
arms = ("r10.17", "r7.30")
successors = {arm: Counter() for arm in arms}
for a, b in zip(rows, rows[1:]):
    if a[:2] != b[:2] or a[5] not in successors or b[5] == "?":
        continue
    successors[a[5]][b[5]] += 1
    if b[5] in arms:
        print(a[2], b[2])
for arm, counts in successors.items():
    print(arm, sum(counts.values()), len(counts))
print(sorted(successors[arms[0]].keys() & successors[arms[1]].keys()))
~~~

The two gaps between the arm pairs are r22.19
(x744, y1512) and r22.21 (x800, y1513). At r22.19
the apparent tall arch and long descending stroke
track the dark handwriting on the reverse. The
foreground body cannot be followed independently
through that ink. At r22.21 a short horizontal is
clearer on the recto. The putative downstroke
coincides with a longer curved stroke that is
darker on the reverse. Compare the plain bar at
r3.5, the bar with one central downstroke at r7.29
and r10.7, and the overbarred form at r22.8.
The comparison leaves a plain bar possible at
r22.21 and gives no secure lower-stroke reading.
Both positions remain unclassified. Their local
ambiguity does not alter the distinct classified
signs after the two arm pairs.

Recreate the aligned crops with
`python inspect_signs.py /path/to/scans r22-gaps.png r22.19 r22.21 r3.5 r7.29 r10.7 r22.8`.
[Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

### A recurring middle sign when the outer marks vary

In the current coordinate export, the seven three-sign
windows with identical full forms at their ends still
have six different classified middle forms. If only
the outer bases have to agree, there are twenty windows,
sixteen with a classified middle. In two of these,
v3.10–12 and v7.21–23, the same squared loop with a
descending slant occurs between two right-terminal bars.
Their first bar includes the same underline. The last
bar carries a seven in the first window and two dots
above in the second. Aligned crops show the squarish
loop and projecting slant in both middles. The apparent
upper dash at v7.22 coincides with a stronger stroke
on the reverse.

That gives a second three-sign context for the loop
with a different closing mark. It would represent a
double interrupted by a silent sign only if the two
bars in each window have the same plaintext value and
the loop has none. The graphic repetition alone supplies
neither assignment.
[Verso scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

Recreate the paired crops with
`python inspect_signs.py /path/to/scans square-centers.png v3.10 v3.11 v3.12 v7.21 v7.22 v7.23`.

~~~python
from collections import Counter
from last_line import transcription

rows = list(transcription())
for field in (5, 6):
    matches = [(a, b, c) for a, b, c in zip(rows, rows[1:], rows[2:])
               if a[:2] == c[:2] and a[field] == c[field] != "?"]
    middles = Counter(b[5] for a, b, c in matches)
    print(field, len(matches), middles)
    for a, b, c in matches:
        if b[5] == "v2.21":
            print(a[2], b[2], c[2], a[7], c[7])
~~~

### Testing the squared loop away from the two verso triples

The squared loop family occurs at eleven classified
positions. Exclude v3.10–12 and v7.21–23, the passages
that suggested the hypothesis, from both sides of
the comparison. Six other occurrences of the loop
have classified immediate neighbors on the same line.
Removing the loop at these positions produces no
pair of neighbors that already occurs consecutively
on the opposite face. This remains true if the
neighbor comparison ignores marks and uses only bases.
The result supplies no corroborating example of the
loop acting as a silent sign. The corresponding controls match in 20 of 475 cases
by full form and 121 of 475 by base. Matching letters
could still be written with different bases.

There is a separate pattern among the six occurrences.
Five sit between a left-opening bracket and a
right-terminal bar. Three of those, r6.25–27,
v2.20–22 and v4.19–21, repeat all three marked forms
in the same order. That concentration explains why
the six trials are not independent. It also gives a
specific three-sign sequence to test against future
key candidates without assuming the middle is silent.

Replay from this directory.

~~~python
from collections import Counter, defaultdict
from last_line import transcription

excluded = {"v3.10", "v3.11", "v3.12", "v7.21", "v7.22", "v7.23"}
rows = list(transcription())
for field in (5, 6):
    pairs = defaultdict(set)
    for a, b in zip(rows, rows[1:]):
        if a[:2] == b[:2] and not {a[2], b[2]} & excluded and "?" not in (a[field], b[field]):
            pairs[a[0]].add((a[field], b[field]))

    trials = Counter()
    hits = Counter()
    for a, b, c in zip(rows, rows[1:], rows[2:]):
        if a[:2] != c[:2] or {a[2], b[2], c[2]} & excluded or "?" in (a[field], b[field], c[field]):
            continue
        candidate = b[5] == "v2.21"
        trials[candidate] += 1
        hits[candidate] += (a[field], c[field]) in pairs["v" if b[0] == "r" else "r"]
        if candidate:
            print(b[2], a[field], c[field])
    print(field, hits[True], trials[True], hits[False], trials[False])
~~~

### Where the bracket–loop–bar repeat ends

The r6.25 and v2.20 occurrences belong to the
[longer r6/v2 repeat](BASE-PASSAGES.md#does-the-seven-sign-repeat-extend-across-the-line-break).
The third occurrence at v4.19–21 shares exactly the
three signs. On its left, v4.18 has a seven above a
horizontal, whereas r6.24 and v2.19 show a horizontal
attached to an upright on the left, with a rising curl.
On the right, v4.22 has a double cup and two raised
ticks, whereas v2.23 has an overbarred flat arch.
The first position of r7 remains unresolved. The
difference at v4.22 therefore establishes a right
boundary against v2, and the left boundary is
visible against both copies.

A count of the current export gives 487 fully
classified same-line three-sign windows and 451
distinct sequences. Seven sequences occur at least
three times. The bracket–loop–bar is one of those
seven. Two of its occurrences overlap an already
known longer match, so they do not supply two
independent contexts for the three-sign run.
[Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

Compare the aligned crops with
`python inspect_signs.py /path/to/scans triplet-flanks.png r6.24 v2.19 v4.18 v2.23 v4.22`.

~~~python
from collections import defaultdict
from last_line import transcription

rows = list(transcription())
windows = defaultdict(list)
for a, b, c in zip(rows, rows[1:], rows[2:]):
    labels = (a[5], b[5], c[5])
    if a[:2] == c[:2] and "?" not in labels:
        windows[labels].append(a[2])
print(sum(map(len, windows.values())), len(windows))
for labels, positions in windows.items():
    if len(positions) >= 3:
        print(labels, positions)
~~~

## Adjacent forms in the 860-position export

The final export contains 672 within-line adjacent pairs
with both signs classified. None has two identical sign
families. Of the 117 pairs of different families sharing
a base, 112 never appear next to each other, four appear
together once, and one appears together twice.

The pair appearing twice is the dotted and curled right
arm, **r10.17** and **r7.30**, in that order at **r22.15–16**
and **r22.22–23**. The crops show the separate upper dots
followed by a curl in both places. If the marks encode the
same letter, the proposed shared value would make both
locations immediate plaintext doublets. Document 734 shows
that different signs can encode a doubled letter, so this
is a constraint on any proposed reading of 733. The two
families remain distinct in the transcription.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-right-arm-doublets.jpg \
    r22.15 r22.16 r22.22 r22.23 r7.30 r10.17
~~~

From the target directory, the counts are reproduced with:

~~~python
from collections import Counter, defaultdict
from itertools import combinations, pairwise

from last_line import transcription

lines = defaultdict(list)
variants = defaultdict(set)
for row in transcription():
    lines[row[:2]].append(row)
    if row[5] != "?":
        variants[row[6]].add(row[5])
adjacent = Counter(tuple(sorted((a[5], b[5]))) for rows in lines.values()
                   for a, b in pairwise(rows) if "?" not in (a[5], b[5]))
print(sum(adjacent.values()), sum(n for (a, b), n in adjacent.items() if a == b))
print(Counter(adjacent[pair] for families in variants.values()
              for pair in combinations(sorted(families), 2)))
~~~

## Context of the two potential doublets on recto line 22

The signs immediately following the two dotted–curled pairs
are **r22.17**, a double cup with ticks above, and **r22.24**,
a looped bar with ticks above. These have different bases, so
the pair does not extend to an exact three-sign repeat on its
right under the proposed shared value. The preceding positions
are **r22.14**, an overbarred right-open bracket, and
unassigned **r22.21**.

An immediate-neighbor comparison proposes the crossed
right-terminal bar **r12.9** at r22.21, from **r6.14**.
The recto shows a horizontal, but the strongest downward
stroke aligns with a long verso descender. The short
right-terminal upright visible in both witnesses is unclear
at the target. Keep r22.21 unresolved. At **r22.19**, the
proposed bowl with foot **r10.18**, from **r11.2**, also
lacks a secure foreground match because the dark loop and
descender align closely with the registered verso.

~~~sh
python targets/medici733/context_predictions.py
python targets/medici733/inspect_signs.py SCANS /tmp/medici-r22-flanks.jpg \
    r22.14 r22.21 r6.14 r12.9 r22.17 r22.24 r22.19 r11.2 r10.18
~~~

### Predicting the following base across folio 741

Run `python targets/medici733/successor_bases.py` from the repository root.
Use the 873 assigned positions in the 1,107-position export. For each
recto base, take its immediate same-line successors with classified
bases. Retain every base with at least three such observations and
only one successor base. Ignore detached marks when fitting the rules.
Neither an unknown position nor a line break can be crossed.

| Recto base | Predicted next base | Recto | Verso |
| --- | --- | ---: | ---: |
| Crossed right-terminal bar | Arm projecting right | 7/7 | 1/1 |
| Bar with two downstrokes | Arm projecting right | 4/4 | 4/5 |
| Squared loop with slant | Right-terminal bar | 4/4 | 6/6 |

The squared loop previously studied between two flanks also predicts
the following base when the preceding sign varies. Across both faces
the following bar occurs bare, with a raised seven, an overbar or two
upper dots. The unclassified v7.19 is excluded. Its original description
agrees with the base prediction, but the [dots remain uncertain](NOTES.md#two-dots-over-the-terminal-at-v719).
The other unscored successor, r6.19, is described as a left upright
with a right arm. Neither observation enters the score.

The exception is v3.18–19. The low curl and terminal upright at
v3.19 compare well with v10.28. Retain the exception. The rules do
not establish that a pair represents one unit, or that either member
can be dropped.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/successors.png v3.18 v3.19 v10.27 v10.28 r6.23 r6.24 v2.18 v2.19 v7.19 r6.19
~~~

With all trigger positions fixed, shuffle the other classified verso
bases within each detached-mark class, including a separate bare class.
None of 10,000 shuffles reached 11/12. A narrower comparison fixes
the actual twelve successors and redistributes the six predictions
of an arm among them. Seven of 924 allocations get at least eleven
right. Counting each distinct ordered pair of full signs on the verso
once gives 7/8 correct, matched or exceeded in 4 of 56 allocations.
Only three distinct full pairs are absent from the recto. These give
two hits (v7.23 and v7.29) and the miss at v3.19.

These are exploratory comparisons. Both faces were examined before
selecting this test, and repeated passages affect the counts. The
pattern can guide review of bases. It supplies no letter values.

### Do those pairs encode consonant–vowel syllables?

The shared vowel order from the three starters performs poorly when
extended to the same endings after other bases. No plaintext is assigned.

Use the same [Machiavelli text and vowel model](mark_trial/README.md).
For this trial each of the three starters represents an unknown consonant.
The mark on its predicted successor selects one of five vowels. The model
averages over consonants using the frequencies of written consonant–vowel
pairs within words. It assumes all five marks are available to each
starter. Each face gets a separate fit with equal prior weights on all
120 vowel orders.

| Starter | Recto counts | Verso counts |
| --- | --- | --- |
| Squared loop | 1 0 0 0 1 | 1 1 0 0 4 |
| Bar with two downstrokes | 1 0 1 2 0 | 1 0 1 2 0 |
| Crossed terminal bar | 1 1 0 0 2 | 0 0 0 1 0 |

Columns run overbar, upper dots, lower dots, rising curl, raised seven.
The five bare endings, two unresolved endings and the lower curl on
the exceptional v3.19 fall outside the trial. Of 29 occurrences, 21
supply a mark. Both faces favor *i a u o e*, with only 2.4% and 3.2%
of the respective model weights. Deleting a single observation leaves
this order first, including ties, in 5/10 recto and 4/11 verso fits.
The two-downstroke counts are identical across faces.

As a check on extending that reading, keep both ending bases and the
five marks, but take every other classified preceding base on the
same line as a potential consonant. The proposed order ranks 113/120
on 34 recto examples and 116/120 on 21 verso examples. Requiring at
least two examples per preceding base on that face gives ranks 103/120
and 101/120. These other combinations may have different functions.
The check argues against applying the proposed key generally. It
cannot exclude a special use confined to the three starters.

A separate check removes both members of all three pair types from
the training face, preserving gaps. The existing alternation routine
groups bases to maximize transitions between two classes. The two
ending bases fall in opposite classes on both faces, including 23/23
recto and 13/15 verso fits omitting one line at a time. These fits
overlap. Class names have no phonetic interpretation.

Applying each partition to the opposite face, the base immediately
before the squared loop shares a class with the base immediately
after it in 9/9 scorable cases. Counting each directed training edge
once gives the same result. Six of the nine left neighbors are
left-opening brackets, two are right-terminal bars and one is a cross.
For the other two starters combined, agreement is 6/11. With full
marked signs and distinct directed training edges the squared loop
result falls to 6/9. These observations motivate keeping the squared
loop separate in future trials. They do not establish a syllable.

Run from the repository root with NumPy and the checksum-verified
book used in the earlier mark trial.

~~~sh
python targets/medici733/pair_roles.py
python targets/medici733/pair_vowels.py /tmp/medici733-pg56498.txt
~~~

The two terminal-bar comparisons necessarily agree by identity.
Excluding identical outer bases leaves 4/4 on the verso and 3/3
on the recto. As a comparison, keep the same right-terminal ending
and require a classified middle base outside the three starters.
With unequal outer bases, class agreement is 4/10 on the verso and
8/18 on the recto. The seven loop hits reduce to just two different
outer base combinations across both faces. Six occurrences repeat
the bracket comparison. Treat the seven as dependent observations.
