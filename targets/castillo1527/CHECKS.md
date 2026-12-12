# Castillo, folio 179

## 12 December 2026 · What follows from repeated signs alone?

Run `python targets/castillo1527/joint_check.py` from the repository root.
The script uses only the reviewed sign column of [the transcription](decipherment.tsv)
and the stated candidate strings. It ignores accents and merges v with u and y with i.
Each repeated sign takes the most frequent proposed value across the selected
positions. Other occurrences of that sign count as exceptions. Ties give the
same minimum count. Several signs may have the same value. Gaps required by
length are enumerated separately and excluded from this count.

### Price at 205–221

| Candidate | Required gap | Minimum exceptions |
| --- | --- | ---: |
| quinientos e veinte | none | 0 |
| quinientos treinta | none | 2 |
| quinientos e trinta | none | 2 |
| quinientos e treinta | one omitted letter anywhere in 18 | 2 |

For example, retaining *quinientos e* and omitting any single letter of
*treinta* still puts *u* at 206 against *t* or *r* at 216 for sign 30.
The sign called hash gives *e* at 210 against *a* or *t* at 221.
Letting the omission fall in the hundreds or conjunction does no better.
This concerns the cipher wording. The [separate memorial](NOTES.md)
reports 530 and the amount actually paid remains open.

### One witness for the capacity gap

The last *a* of *Granada* at 498 uses sign 3, also found at 191.
Neither *quinze* nor *veinte* contains *a*. With one sign set aside
in 186–192, only removing 191 avoids a collision with that single
witness. Either the freight word at 145–150 or the whole 520 phrase
at 205–221, used alone in place of 498, allows all seven gap positions.
The town name locates the discrepancy without choosing a numeral or
explaining why the sign is there.

### Combined spans

Fix *fleyte*, *toneladas por quinientos e*, *León e Granada* and the
later *pueblos*. Try *cinco de março* or *cinco de mayo*, either
capacity numeral, and *veinte* or *treinta* for the tens. The script
prints every tied gap location by span and an example of each minimum.

With 520, March needs only the capacity gap. May requires an additional
gap, with six possible locations (68–73). Both numerals still tie.
Adding *pueblos* at 431–437 costs two exceptions in every comparison.
Sign 24 would give *p* at 202 and 431 but *s* at 437. Sign V would
give *i* at 188 but *l* at 435. This second conflict depends on
including the capacity passage. The first already occurs inside the
early town noun. No word has been promoted.

## 12 December 2026 · Testing 24 against the adjacent 64

On [Mena García’s recto plate, p. 251](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33),
the end of *nras* and start of *personas* put **24 64** side by side
(r.16.10–11, positions 269–270). The 2 has a long baseline and the 6
curves down into a loop. Both have a crossed 4. Compare the first
member of the pair with r.12.4 at the start of the proposed *por*.
The plate supports the written **24** there. To see both passages,
rotate the embedded bitmap 90° counterclockwise and crop the resulting
1100 × 1700 image at (675, 1081, 907, 1130) and (343, 925, 610, 987).

Could **64**, a singleton, independently supply a possible correction?
Withhold both *personas*, the earlier *por* and the later *pueblos*.
Use only accepted words, first from the recto alone and then from the
verso alone. Both keys give `?ersonas` at 270 and `personas` at 517.
The only completion of the former in either word list is *personas*.
This supports **64** for *p* given the word boundaries. The two keys
still have six and three examples respectively of **24** for *s*.

Add that inferred value and try each known two-digit label differing
from **24** in one digit at the three proposed initials. This tests
a possible copying error. The numerical distance alone gives no
probability for it.

| Position | With 64 | Word-list result |
| --- | --- | --- |
| 3 | recto `pgerente`, verso `p?erent?` | No match for any tested replacement |
| 202 | `por` | Only regional match on both faces. The project lexicon also allows *sor* with 14 and, from the recto, *bor* with 22 |
| 431 | `puebios` | No match for any tested replacement. Position 435 still gives *i* |

The other two-digit *p* labels **35** and **69** differ in both digits.
The test explains how a single digit could account for the entire
connector before the price. The photograph cannot establish that
Castillo intended **64**. All three words remain conjectural.

From this directory run `python digit_control.py` for the project lexicon
(30,440 normalized forms) and `python digit_control.py --corpus "$sample/corrected.txt"`
for the [regional sample](regional_trial.md#reproduce) (9,016 forms).

## 12 December 2026 · Can the verso alone locate the amount and date?

**Only 520 pesos de oro fits at any starting position in the recto** among
the 900 amount strings tested. This holds even before applying the sign
corrections. The same restriction on evidence leaves the month open.

Run `python targets/castillo1527/paired_witness.py` from the repository
root. Compare the [image-only verso labels](verso_collation/reader.tsv)
with each of the original and revised editorial streams separately.
Remove the reader's separators and strip the editorial uncertainty
prefix as in replay.py. Require matching line counts and lengths.
Pair the signs by position. Keep an editorial label only if it maps to
one unqualified reader label and that reader label maps back to just
that editorial label across the entire verso. Then require a single
letter from at least two distinct normalized *read* words on the verso.
For example, two instances of *que* alone cannot establish a letter.
The script prints every surviving pair and its witnesses.

There are no recto words or key.tsv values in this fit. The two
transcriptions concern the same object, and the accepted verso readings
were developed using both faces. This is a sensitivity check on the
existing reading. It is neither a blind test nor an independent account
of the payment.

| Stream | Sign classes retained | Recto positions filled out of 365 | Positions 205–231 |
|---|---:|---:|---|
| Original | 25 | 157 | `?uin??n??seu?i???pesosde??o` |
| Revised | 29 | 181 | `?uin??n??seu?i?t?pesosde??o` |

Scan every offset, allowing each question mark to match any one letter,
even if the same unknown sign occurred earlier. The 100–999 spellings
follow the earlier [three-digit comparison](NOTES.md#all-three-digit-amounts-under-the-internal-sign-test),
one spelling per amount. Normalization merges v with u and y with i.

| Phrase sought | Original start/amount pairs | Revised start/amount pairs |
|---|---:|---:|
| Number alone | 65 | 18 |
| Number followed by *pesos* | 4 | 1 |
| Number followed by *pesos de oro* | 1 | 1 |

At 205 the bare numbers 500, 501 and 520 all fit both streams because
the shorter strings can stop early. Requiring even *pesos* leaves only
520 there. With the full currency phrase the 530 form fails everywhere
even allowing any one proposed letter to be dropped. This does not
exclude different spelling, multiple errors or a different payment in
the [memorial, fol. 191](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2068.pdf#page=1).

**Remove whole sign classes.** For each candidate at each offset,
collect the distinct known labels at mismatches. These are precisely
the classes that must be made unknown to admit that alignment. On the
revised stream 520 at 205 remains unique after removing any one class.
On the original stream removing 30 admits 515 at 205 and removing phi
admits 100 at 70. The distinction is visible at 216 and 220. The 515
ending *quinze* needs q and z where the revised pairs 30/3o and
86/flat8+6 give u and t. The second pair draws on *partido* and *muerte*.
The original stream lacks that second constraint.

**Calendar and capacity.** Searching *en [day] de [month]* with the
spellings in calendar_check.py over all 365 dates gives 27 start/date
pairs at five starts in the original stream. In the revision the only
start is 60. Both masks there begin `?n?in?o`. All nine revised matches
are the fifth of a month, January through August or October. Neither
stream determines March by this test. The revised mask at 186–204 is
`???n?ae????l??ass?r`. Neither the initial q nor the initial t of the
unit survives the two-word requirement. No word status changes.

## 12 December 2026 · Two graphic doubts in the town report

The independent [verso transcription](verso_collation/reader.tsv)
gives `24 3o cupT target U? doubleb 24` across v.4–5. Both ends are
24 even before mapping its labels to the edition. The [reader's
notes](verso_collation/reader-notes.txt) explicitly allow V for U?
at v.5.1. Keep that doubt separate from the repeated 24.

Using just the independent labels and withholding both proposed
*pueblos* and *poblados*, the accepted verso words give `sueb?os`
for this group. The question mark becomes *i* if U? is merged with V.
The opening *s* has witnesses in *sabiendo*, *ciertas*, *personas*
and *sin*. Even treating the fifth sign as unknown cannot fix the first.
The [cross-face comparison of the second surname](verso_collation/README.md#cross-face-test-of-15-and-45-in-the-founders-surname-12-december-2026)
favors the existing *r* at v.14.4. No word changes status.

To reproduce the early noun masks from the target folder, run

```python
from collections import defaultdict
from capacity_check import normalize
from replay import HERE, rows

raw = (HERE / "verso_collation/reader.tsv").read_text().splitlines()
for merge in (False, True):
    labels = [""] * 365 + [
        "V" if merge and s == "U?" else s
        for row in raw for s in row.split()[1:] if s not in {"/", ":"}
    ]
    evidence = defaultdict(set)
    for word in rows("word_alignment.tsv"):
        a, b = int(word["first"]), int(word["last"])
        if a <= 365 or word["status"] != "read" or a in (431, 446, 533):
            continue
        for s, c in zip(labels[a-1:b], normalize(word["reading"]), strict=True):
            evidence[s].add(c)
    print("".join(next(iter(evidence[s])) if len(evidence[s]) == 1 else "?"
                  for s in labels[430:437]))
```

## 12 December 2026 · How few words locate the landing date?

Four accepted word occurrences suffice to locate **5 March** at sign 60
within the tested date expressions. There are 398 such sets of four.
No set of three or fewer suffices. These examples share no words.

| Word occurrences by starting sign | Letters recovered at 60–73 |
|---|---|
| cabo 46, harto 245, provincia 406, sabiendo 500 | `?n?in?o???ar??` |
| saber 22, Española 115, Truxillo 297, unos 427 | `?n??n?o????r?o` |
| para 13, pesos 222, personas 270, Honduras 321 | `?n??n?o???ar??` |

All three depend on **63 at position 71**. Its value *r* comes from
*harto* at 247, *Truxillo* at 298 or *Honduras* at 326. With those
three occurrences withheld, `encincodemaio` also fits from 60, ending
at 72 and leaving 73 outside the phrase. Thus three is the maximum
number of disjoint sufficient sets. A fresh reading of sign 71 would
test a premise shared by every set.

Run `python targets/castillo1527/date_scan.py`. Withhold 60–73 and
the second *causa* at 575. Exclude the later readings at 74 and 193
to reproduce the original 113 read occurrences. From these,
record which ones contradict each candidate at each possible start on
the two faces taken as one stream. The 1,280 normalized phrases use
*en … de [month]* with the numbered days and spellings in
[calendar_check.py](calendar_check.py) plus *fin*, *fines*, *principio*,
*mediados* and *postrero*. Each unknown matches any single letter.
A sufficient set contradicts every competing date or start at least
once. The proposed date must also match with all 113 words in use.

This measures dependence on the accepted words under one transcription
and one grammatical construction. The examples were selected after
seeing the draft. They cannot establish that the passage is a date,
choose between *março* and *marzo*, or rule out an error in the signs.

## 12 December 2026 · Does the mark inside the freight word count?

Position 148 is the fourth sign in `?le?te`. Treating it as a vowel
allows *fleyte* or *fleite*. Skipping it allows *flete*. The mark has
a pale opening like some signs for **i**, surrounded by much heavier
ink. This comparison leaves its value and the word length unresolved.

Extract the original JPEG from the [exhibition catalogue, PDF page 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60).
With Poppler and Pillow installed, run from the repository root

    pdfimages -f 60 -l 60 -j catalogue.pdf plate
    python targets/castillo1527/blot_check.py plate-006.jpg

The script checks the JPEG hash. Coordinates start at the upper left
of the 566 × 796 image. The first pass searches the entire writing
area x=63–538, y=143–733. For each square take its brightest pixel
on Pillow's 0–255 grey scale. Rank these values from dark to light,
skipping centers within 13 pixels in both coordinates of any earlier
selection. The four darkest 5 × 5 squares coincide with the four
alterations already flagged on the recto. The next score is 150.

| Position | Center | Brightest in square | Largest enclosed light area at 140, pixels |
| --- | --- | ---: | ---: |
| r.6.14 after *navío* | 410,296 | 70 | 2 |
| r.9.2 freight | 114,372 | 79 | 10 |
| r.14.14 at the o in *traxo* | 471,507 | 81 | 0 |
| r.22.7 at the 30 in *governador* | 272,705 | 93 | 1 |

This grouping depends on scale. At 7 × 7 the same four lead in a
different order and the freight mark comes fourth, only five grey
levels ahead of the next patch. At 3 × 3 and 9 × 9 the first four
are different sets. The script reports all four widths. These are
properties of a compressed reproduction. They cannot identify inks
or establish when a correction was made.

For the second pass, the script checks its control list against
every recto **i** or **y** in words marked read. Treat pixels at
or above each cutoff as light. Join adjacent light pixels including
diagonals and discard regions touching a crop edge. For the freight
mark the largest remaining area is 15 pixels at 100, 10 at 140,
4 at 180 and zero at 200. At 140 two of the twelve controls have
enclosures, both labeled `curl`. These are position 133 in *quisiese*
(13 pixels) and 218 in *veinte* (9 pixels). The other two accepted
curls, 175 and 207, have no enclosure at 140. The areas at 140 hold
when each crop edge moves two pixels inward or outward.

The controls' darkest 5 × 5 squares score 191–231, far lighter than
79. Even a similar opening cannot justify assigning `curl` to 148.
Conversely, two other unusually dark patches occur at positions
where the alignment still reads a letter. Retain `blotR09` and the
question mark pending a clearer view.

## 12 December 2026 · Can the first ten verso lines locate the later office?

I used the [independent reader's sign labels](verso_collation/reader.tsv)
literally, keeping even `doubleb?` separate from `doubleb`. The first
ten lines supply 33 complete words marked read in the alignment. Give a
label its normalized letter only when all its training occurrences agree.
Keep the last four lines out of that mapping. These lines contain 66
positions after excluding the terminal slash on line 13.

Search all 58 nine-position windows for any ten-letter form with one
letter removed. The lengths and the one-deletion model come from the
existing office hypothesis. The scan uses no word breaks on the test
lines, no recto words and no editorial mapping of the reader's signs.
Each unknown position is a wildcard. The training words still come
from the working reading.

| Start | Earlier-line evidence | Project list | Regional list |
|---|---|---|---|
| 550 | `gobrnad?r` | gobernador, omit letter 4 | gobernador, omit letter 4 |
| 590 | `de??et?an` | demuestran, omit letter 6 | none |

These are all the hits. The second spans *de*, a cursive abbreviation
and part of *Hernandes*. It illustrates why the word list alone cannot
decide a reading. At 550 the reader recorded `86 doubleb 4bar 15 phi
flat8 foot3 2o 13`. The earlier lines give no value for `2o`.

Withholding one training word at a time changes this nine-letter pattern
in five cases. Omitting *Granada* at 492 or *partido* at 370 leaves the same
unique restoration in both lists. Without *hera* at 366 the project list
also admits *gobernadas*. Without *cavallo* at 396 the regional list adds
`gcbernador`, an OCR error for *Gobernador* in [document 5, PDF p. 3](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2005.pdf#page=3)
after *Capitan e*. I retained the OCR form for reproducibility.

Only removing *poblados* at 446 makes the deletion site ambiguous.
The unknown third letter of `go?rnad?r` can then be the *e* after a
missing *b*, or the *b* before a missing *e*. The regional list also
allows *gouernador* under both deletions. Withholding *Granada* as well
adds regional matches at 548 and 549, including apparent OCR forms.
Thus the earlier `4bar` in *poblados* locates the supplied vowel under
this model. Keep *gobernador* conjectural.

I also checked an apparent outside match for `Gobrnador` in the OCR of
[Memoria Chilena, printed p. 88, PDF p. 87](https://www.memoriachilena.gob.cl/archivos2/pdfs/MC0033234.pdf#page=87).
The print after *el dicho* before *le dió y encomendó* has *Gobernador*.
It supplies no evidence for the omission.

From this directory run `python office_scan.py` (30,440 forms) and
`python office_scan.py --corpus "$sample/corrected.txt"` (9,016 forms)
after [regional preparation](regional_trial.md#reproduce). Output pairs
give the normalized form and the one-based index of the deleted letter.

## 12 December 2026 · Finding the towns without their boundaries

Can the [independent verso labels](verso_collation/reader.tsv) locate
the two names that supply the final *a* used in the capacity test?
Withhold **417–539** from training. The other 27 accepted verso word
occurrences give 44 reader labels with unanimous values. Unseen and
conflicting labels start unassigned. No recto labels or editorial sign
equivalences enter this test.

[Castillo's letter of 20 May, printed first page](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2046.pdf#page=1)
has *que se llaman Leon e Granada* below the marginal note. Take just
*que se llaman* as a clue. Search every start on the verso for this
phrase followed by two distinct names in either order with *e* or
*y* between them. A repeated label must keep the same letter throughout
a trial. The normalization folds y into i. There is no supplied start,
end or name length. The prefix fits only at 476. Extend each candidate
with successively longer prefixes of *e sabiendo* from the current draft.

| Name pool | No extension | e | es | esa | esab | esabiendo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 10,703 index forms | 8 | 2 | 2 | 2 | 2 | 2 |
| 13,354 forms including headword components | 110 | 22 | 4 | 4 | 2 | 2 |

Counts include both conjunctions. The last two fits in each row are
**León e Granada** and **León y Granada**, ending at 498. The reader's
`knot` at 491 occurs only once. The other letter supports *e*.
At 499 the sign is `ff`, independently read as *e*. The smaller pool
also allows *grana*, *irana* and *urana* before the extension. Each
ends at 496 where the next sign, `cross8`, expects *d*. The wider pool
admits one-letter components *l* and *o* as a pair through *esa*.
The fourth letter excludes that split.

- Removing the value of `3` from training preserves the counts in both
  rows. Both readings still end the list in *a* at 498, where the
  reader copied `3`. This supports the [capacity witness](#one-witness-for-the-capacity-gap)
  without importing a value for that digit. It does not choose the tonnage.
- The first *l* of *llaman* and the initial of *León* share `doubleO`
  at 481 and 487. Reset all assignments learned from the prefix before
  testing names and 25 or 35 first names survive the full suffix.
- Remove one training word at a time. Only dropping *recaudo* changes
  the final fits in the smaller pool. Its final *o* at 573 is the only
  retained training example of `wedge` at 489. Without it, 30 first
  names survive, or 47 in the larger pool. In the larger pool removing
  *muerte* at 584 also adds *lloco* and *lloro* paired with *canada*.
  Its *r* supplies `tcomb` at 493. These are normalized strings only.

This checks the published reading under stated clues. The reader
labeled the image independently, but the training words and suffix
come from the existing decipherment. No word changes status.

Use the [pinned index and five TEI volumes](NOTES.md#the-seven-place-names-against-alcedos-gazetteer-11-december-2026)
from the download commands immediately before the hardship section.
Run in this directory with the same `sample` folder.

~~~sh
python naming_scan.py "$sample/entry-meta.csv"
python naming_scan.py "$sample/entry-meta.csv" --volumes "$sample"/vol[1-5].xml
~~~

## 12 December 2026 · Can the town passage distinguish fifteen from twenty?

The [verso reader](verso_collation/reader-notes.txt) called the sign
at 438 *plume*. The [plate comparison](NOTES.md#native-plate-check-of-the-capacitys-initial-double-stem)
links it to 186, the first capacity sign. I checked the two crops again
on the native bitmaps. Both have a rightward cap and two descending
strokes with white between them. The diagonal below the recto sign is
absent from the verso. The calculation depends on grouping them together.

**Predict the initial without supplying the conjunction.** Use the
independent labels and only the 26 accepted verso words outside 417–539
after removing every *que*. Require unanimous evidence for a value.
Positions 436–442 are `doubleb 24 plume loopHash hash2 ovalbar 18`,
giving `os?uees`. The window crosses the proposed word boundaries. It
uses neither the questionable beginning of *pueblos* nor a supplied
division into words. The accepted training words themselves come from
the draft decipherment.

Normalize as in capacity_check.py, retain only a–z and count all
overlapping substrings. The script prints every seven-position window
in the withheld region with a single interior unknown, including
misses. Seven was selected after exploring window lengths. Counts are
occurrences and may include repeated passages or OCR errors.

| Test at 438 | Regional documents | Quijote | Memorias |
| --- | ---: | ---: | ---: |
| All 26, `os?uees` | 9/9 | 80/80 | 54/54 |
| Omit setenta, `os?uee?` | 37/37 | 233/239 | 154/157 |
| Omit cavallo, `?s?uees` | 28/28 | 200/201 | 163/165 |
| Omit sin, `o??uees` | 22/22 | 179/184 | 136/136 |

Each fraction counts **q** at the third position over all matches.
These are all the single omissions changing the window. The test has
limited reach. At 476, also proposed as *que*, `ndos?ue` admits both
q and e in the regional sample, while u leads q by four to three in
Memorias. The matches around 471 in `hern?nd` all give a. The reader
merged several forms as `cupm`, so that local result cannot be applied
to all such signs.

**Transfer to the recto.** Pair each editorial sign in 186–192 with
all its occurrences on the verso. Require just one reader label for
each editorial sign, then use the value from the training words, or
the unique corpus completion for *plume*. This is a one-way mapping.
In particular the reader gives both V and U? for editorial V, so the
third position stays unknown. Compare all six- and seven-letter forms
in `capacity_quantities.cardinals()` against the fixed seven slots,
skipping one sign only when required by length.

| Editorial labels | Capacity mask | Matching numbers |
| --- | --- | --- |
| Original | `q??n??e` | 5, 15 |
| Revised | `q??n?ae` | 15 |
| Revised without the prediction at 438 | `???n?ae` | 15, 20 |

In the original, sign 3 maps to both 3 and slash3 because of 537.
Skipping 186 admits *cinque*. The [revision](shape_review.tsv) at
v.10.15 separates slash3. With **a** at 191, all three fits skip
that position and give *quince*, *quinse* or *quinze*. The same
position is skipped for *veinte* when the initial is unknown.
This test favors fifteen within a single-cardinal model. It neither
accounts for the extra sign nor resolves the two singleton forms at
187 and 190. Retain the question mark.

Prepare [the corrected regional text](regional_trial.md#reproduce).
From the repository root run the following with the same sample folder.

~~~sh
python -m lang.corpora es-quijote es-vasto-memorias
python targets/castillo1527/plume_scan.py "$sample/corrected.txt" lang/corpora/es-quijote.txt lang/corpora/es-vasto-memorias.txt
~~~

The reported SHA-256 prefixes are `e1a78cc49e80`, `9b8fe67372c5` and
`31f878b88141` in that order.

## 12 December 2026 · Does 186 actually resemble the plume at 438?

The [town-context test](#12-december-2026--can-the-town-passage-distinguish-fifteen-from-twenty)
depends on crossing from one face to the other. The following check
uses the pixels from [Mena García, pp. 251–252](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33).
I favor the same sign family at 186 and 438. A near match to the
digit 6 at 569 is a reason for caution.

### Search the opposite page

Take the capacity initial at 186 as a template. Scan the entire verso
by normalized correlation. Then use the town sign at 438 to scan the
entire recto. No sign boundaries are supplied on the searched page.
The box for 186 stops above the diagonal descending to the right.
The template scales are 0.8, 1 and 1.2. The scan keeps local peaks in
a 15 × 15 neighborhood, discarding another peak within 17 pixels on
both axes of a stronger one. Scores below are the best retained peaks
at the indicated signs. Sigma is the Gaussian blur in pixels on the
native page before resizing the template. Zero uses the bitonal scan.

| Sigma | 186 → 438 | 186 → 569 | 438 → 186 | Rank of 186 on recto |
| ---: | ---: | ---: | ---: | ---: |
| 0 | .6278 | .6492 | .5849 | 2 |
| .65 | .7479 | .7504 | .6884 | 2 |
| 1.1 | .8298 | .8214 | .7855 | 2 |
| 1.6 | .8849 | .8693 | .8661 | 2 |

At all four settings the two best verso peaks are the sign at 438
(near x=417, y=449) and the 6 of *recaudo* at 569 (727,676).
In the reverse search the strongest peak is always the other
double stem at 336, near (362,1287). Without smoothing the third
recto peak near (909,1206) spans ink from adjacent lines. Searching
a page can match fragments of different signs.

### Local comparisons in both directions

Compare the initial with every other reviewed double stem (123, 336,
438), all five signs transcribed as 6 (46, 170, 396, 412, 569), and
four u examples. The latter are the following vowels in the three
*que* groups and the first sign of *veinte* at 216. The proposed
capacity alternative *veinte* would begin with u under normalization.
These examples do not exhaust the ways Castillo wrote u.

Use the same scales and search within nine pixels of each hand-picked
target center on each axis. Average the best correlations in the two
directions, then average over the original source box and four
one-pixel shifts, left, right, up and down. Leave 186 out of the
reference set throughout.

| Sigma | Mean with double stems | Mean with 6 | Mean with u | Closest after averaging |
| ---: | ---: | ---: | ---: | --- |
| 0 | .5866 | .5354 | .3441 | 438 |
| .65 | .7009 | .6619 | .4261 | 438 |
| 1.1 | .7928 | .7571 | .5022 | 438 |
| 1.6 | .8561 | .8194 | .5674 | 438 |

Across the 20 individual settings, the closest example is a double
stem 17 times and a 6 three times. The settings reuse the same ink.
Testing each of the twelve references against the remaining eleven
after averaging shifts gives the correct family for all three double
stems and all five 6 signs at every sigma. Among the four u controls
only 439 fails, always matching a 6. It has a loop and crossed strokes
where the other three have the form 30. The known labels and crops
were visible during development. These similarities support the
conditional q reading. They cannot exclude another sign for u,
explain 191 or identify the spelling of fifteen.

From this directory with OpenCV and NumPy installed, run the following.

~~~sh
pdfimages -png -f 33 -l 34 mena.pdf /tmp/castillo-stem
python stem_scan.py /tmp/castillo-stem-000.png /tmp/castillo-stem-001.png
~~~

The script rotates both bitmaps counterclockwise to 1100 × 1700.
Input PDF SHA-256 was `9d4c29aad1bd569c237652e3e8e17fa8591b36dc4aa1f7c4b7d148dd012c6807`.
These results use OpenCV 5.1.0 and NumPy 2.5.5.

## 12 December 2026 · Can the loops at 187 and 190 identify the capacity?

187 resembles the u in *Truxillo* at 299. The place check against
Alcedo gives *truxillo* even with that letter missing. The comparison
is imperfect. At 187 the loop is wider and the stroke below the bar
is shorter. The nearest candidate for 190 under smoothing is 65,
the second c of the **conjectural** *cinco*. That letter cannot serve
as independent confirmation of *quince*.

Search the entire recto in each direction using the preceding scan's
three scales and peak selection. Drop the self-match and record the
rank of the first remaining peak centered inside the comparison box.
A dash means no hit among ten retained peaks. These are the unshifted
crops. The pairs were selected after looking at the search results.

| Recto | Gaussian sigma in pixels | 187 → 299 | 299 → 187 | 190 → 65 | 65 → 190 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Print | 0 | 7 | – | 1 | – |
| Print | .65 | 4 | – | 1 | – |
| Print | 1.1 | 1 | 7 | 1 | 7 |
| Print | 1.6 | 1 | 2 | 1 | 8 |
| Colour | 0 | 8 | – | 3 | 4 |
| Colour | .4 | 7 | 8 | 3 | 4 |
| Colour | .8 | 1 | 3 | 1 | 2 |
| Colour | 1.2 | 1 | 1 | 1 | 3 |

At maximum smoothing, 187 finds 299 first even with the source box
shifted one pixel in each cardinal direction. The reverse ranks range
from 2 to 4 in print and 1 to 3 in colour. Without smoothing the
reverse search misses 187 in every trial. Both reproductions show the
same manuscript page. Some peaks capture parts of larger signs.

In the unblurred print, counting eight-connected light regions away
from the crop boundary gives areas of 33 pixels at 187 and 11 at 299.
At 190 the areas are 2 and 7 pixels against 9 and 18 at 65. The tiny
second space at 190 is fragile. At grey thresholds 100, 140 and 180
the colour crop gives zero, one and two spaces respectively, while 65
has one at each threshold. The loop counts cannot settle the letter.

With the first and fifth signs withheld, the existing cardinal list
gives fifteen for `?uin?ae` and twenty for `?ein?ae`. Even `?u?n?ae`
gives only *quince*, *quinse* and *quinze*, all requiring omission of
191. The resemblance lends some support to u but leaves the extra
sign and the spelling unexplained. No change to the key or count.

Use the print extraction above and the [colour catalogue, PDF page 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60).

~~~sh
pdfimages -f 60 -l 60 -j catalogue.pdf /tmp/plate
python numeral_loops.py /tmp/castillo-stem-000.png /tmp/plate-006.jpg
python -c 'from plume_scan import capacities; print([capacities(s) for s in ("?uin?ae","?ein?ae","?u?n?ae")])'
~~~

## 12 December 2026 · Testing the only accepted f from the opposite face

The f used as a control for the initial of *cinco* is in **factor**
at 168–173 (r.10.5–10). An earlier description called the word
*falta* in error. The alignment and replay already had *factor*.
The [separate memorial](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2068.pdf#page=1)
mentions the factor in connection with taking the ship.

Withhold the entire recto. Take sign values only where the 47 read
verso words agree. Scan all 365 recto positions for normalized
`el` + 3–12 letters + `eio` (*el … e yo*). Allow each unknown position
to vary freely. Keep windows whose middle matches a normalized
LibreOffice headword. Rank by the fewest unknown positions across
the whole window. This favors short completions. The phrase was
chosen after reading the passage, so this tests its location and
dependence on the key, without independently discovering the wording.

* The reviewed labels give nine possible windows before dictionary
  lookup. Five survive. Only 166–176 has one unknown, `el?actoreio`.
  The other four start at 23 and need five to seven unknowns.
  Of 55,333 normalized headwords only *factor* fits `?actor`.
  Neither the smaller project list nor the regional I–XXV sample
  contains any completion. No affix expansion is used.
* The original transcription gives `elb?ctoreio`. It joins 168 to
  the b in *poblados* under `qBar`. No dictionary match survives at
  166. The conclusion depends on separating those signs.
* Repeating the reviewed scan after dropping each one or two verso
  word occurrences gives the same unique winner in all 47 and 1,081
  trials. Of 16,215 triples, 16,213 retain it. The exceptions show
  where the apparent precision comes from.

| Dropped words by start | Effect |
| --- | --- |
| 396 *cavallo*, 406 *provincia*, 567 *recaudo* | No c for sign 6. The winning middle `?a?tor` admits *cantor, captor, castor, factor, fautor, pastor, raptor*. |
| 396 *cavallo*, 481 *llaman*, 533 *pueblos* | No l for slash3. Starting at 167 with *el actor e yo* ties 166 with *el factor e yo*. Both need two unknowns. |

The f remains a lexical inference at a singleton. This test supplies
no sign match for the initial of *fleyte* at 145 or *hasta* at 151.

Use [the pinned dictionary](https://github.com/LibreOffice/dictionaries/blob/762abe74008b94b2ff06db6f4024b59a8254c467/es/es_ES.dic)
and [regional text preparation](regional_trial.md#reproduce). Run here.

~~~sh
python factor_scan.py es_ES.dic corrected.txt
~~~

## 12 December 2026 · Can the factor, price and town signs share a value?

The original transcription grouped 85, 168, 209 and 448 as `qBar`.
Include 552, originally `?double4`, because the review joins it to 85
and 448. The question is whether the lower return loop at 168 in
*factor* warrants distinguishing that sign from the b of *poblados*
and the second i of *quinientos*.

### Evidence from the images

In the unblurred Mena bitmaps count enclosed light areas as in
the [capacity comparison](#12-december-2026--can-the-loops-at-187-and-190-identify-the-capacity).
The final column gives the closest of the other four signs at
Gaussian sigma 0, .65, 1.1 and 1.6, using the stem comparison's
bidirectional mean over five crop placements.

| Position | Line and sign | Enclosed areas in pixels | Nearest by setting |
| --- | --- | --- | --- |
| 85 | r.5.8 | 10 | 552 throughout |
| 168 | r.10.5 | 18, 70 | 552, 209, 209, 209 |
| 209 | r.12.11 | none | 168 throughout |
| 448 | v.5.14 | 21 | 552 throughout |
| 552 | v.11.12 | 19 | 85 throughout |

85, 448 and 552 have a head above a crossed stem. A large loop
returns beneath the crossing at 168. At 209 the lower return is
open. Counting enclosed regions on these five print crops reproduces
the reviewed grouping. The colour recto gives the same counts for
85, 168 and 209 at thresholds 180 and 200. At 140 the counts fall to
0, 1 and 0. The reproductions show the same ink, the crops were
chosen with the proposed readings visible, and the nearest matches
alone do not separate 168 and 209.

### Evidence from the other words

Withhold all five words together. Use only agreed values in the
remaining read words and retain the reviewed labels elsewhere.
Pool the project lexicon and the pinned dictionary above. Fix the
word boundaries, permit each unknown to vary, and allow one missing
letter in the office title. No syntax or frequency filter is applied.

| Position | Pattern | Possible values here |
| --- | --- | --- |
| 85 | `tra?a?o` | b, f, g, j, t, z |
| 168 | `?actor` | f from *factor* |
| 209 | `quin?entos` | i from *quinientos* |
| 448 | `po?lados` | b from *poblados* |
| 552 | `go?rnador` | e or b from *gobernador*, dropping b or e respectively |

There are 16 combinations before imposing shared values. Give each
group one letter. The single group and all 15 two-group partitions
fail. Two of the 25 three-group partitions work.

* Grouping 85 with 168 gives *trafago*. Here 448 and 552 share b
  and 209 stands alone. This requires treating the two distinct
  lower strokes at 85 and 168 as variants.
* Grouping 85 with 448 and 552 gives *trabado*, *trabaio* or
  *trabajo*. Here 168 and 209 stand apart. This matches the print
  grouping and favors b at 85. Both partitions require omission of
  the fourth letter e in *gobernador*.

A larger inventory or a word outside these lists could change the
result. The comparison leaves 87 unresolved and provides no direct
value for the freight initial at 145. No status changes.

With the print and colour extractions above and the dictionary used
in the preceding section, run from this directory with NumPy and OpenCV.

~~~sh
python crossed_scan.py /tmp/castillo-stem-000.png /tmp/castillo-stem-001.png /tmp/plate-006.jpg es_ES.dic
~~~

## 12 December 2026 · Does the loop at 87 belong with the n in the capacity?

The sixth sign of *[?trabajo]* originally had the label `phi`.
The review separated it as `rightLegLoop`. That decision matters
for the reading `traba?o` and for identifying which strokes to look
for in the fourth sign of the capacity numeral at 189.

Searching each full upright bitmap with the crop (654,683)–(692,714)
at 87 retrieves a `phi` first on both faces after excluding the source.
On the recto the best match is 64 at Gaussian sigma 0, .65 and 1.1,
then 275 at 1.6. On the verso it is 428 throughout. The broad
resemblance explains the original grouping.

Compare the 13 reviewed `phi` signs with both x signs, 241 and 300,
and one example of each reviewed d label, 184, 199, 227 and 319.
Using the earlier bidirectional crop comparison with uniform 38 × 31
templates gives the following mean correlation extremes against 87.

| Sigma | Lowest among the 13 | Highest x | Highest d |
| ---: | ---: | ---: | ---: |
| 0 | .346 | .316 | .330 |
| .65 | .442 | .400 | .404 |
| 1.1 | .542 | .493 | .487 |
| 1.6 | .652 | .619 | .582 |

A local feature separates 87 from every one of the 13. Inspect the
stroke **below the lower left loop**. On each unblurred 45 × 45 crop
take the largest eight-connected ink component. Find its leftmost
enclosed white region of at least three pixels. Extend that region's
bounding box three pixels to each side. In that width count pixels
of the same ink component in three-row strips starting 3, 5 and 7
rows after the first row below the region. Repeat with both four-
and eight-connected white regions, then shift each crop one pixel
left, right, up and down.

* At 87 all 30 counts are zero. The loop closes without a continuing
  stem beneath it.
* All 13 `phi` crops have ink in every strip. Counts range from 6 to
  20. At 189 in the capacity the centered counts are 10, 11 and 9.
  The distinction survives even though 189 and 87 both have just
  two large enclosed spaces.

The feature was chosen after visual inspection. These tests reuse the
same strokes and the windows can include parts of neighboring signs.
They support keeping 189 with the n signs and 87 separate. They do
not identify 87 as j, i, x or d, exclude a shortened n, or choose
between fifteen and twenty. The d at 199 is itself in the proposed
unit *toneladas*. No change to the key.

Use the two native [Mena García plates, PDF pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
and the same OpenCV and NumPy setup as for the stem scan.

~~~sh
pdfimages -png -f 33 -l 34 mena.pdf /tmp/castillo-stem
python loop_tail.py /tmp/castillo-stem-000.png /tmp/castillo-stem-001.png
~~~

## 12 December 2026 · Finding the repeated cape passage without a place list

Run `python targets/castillo1527/cape_pairs.py` from the repository root.
The earlier cape test supplied two locations. Can we locate the repetition
without either location, a word boundary, a length or a place name?

Use only the 47 accepted verso words to assign values to the 365 recto
positions. Compare every pair of non-overlapping stretches of equal length.
Count matching known letters. Skip a pair containing an unknown and break
at any known disagreement. The script prints the shift and the first and
last contributing positions of the earlier stretch, excluding unknown
padding. The unrestricted search gives these unique maxima.

| Sign column | Earlier | Later | Agreements |
| --- | --- | --- | ---: |
| cipher_groups | 46–56 | 315–325 | 6 |
| reviewed_groups | 46–58 | 315–327 | 8 |

The only winning shift is 269 even when the maximum allowed length is
10, 12, 14, 16 or 18. Some shorter limits give several tied endpoints.
Repeating the unrestricted search after removing each training word
and then each pair keeps 269 as the sole winning shift in all 47 and
1,081 trials respectively for each column. These exclusions measure
sensitivity to word choices. The two sign columns share an editorial
history and the accepted readings were developed using both faces.

On extending the reviewed spans to the proposed boundaries, the two masks
are `ca?ode?on?usa?` and `cabo?ehondu?as`. Together they still leave the
r of *Honduras* unresolved. Assignments from other accepted recto words
expose a conflict at 57 and 326, where the first gives s and the second r.
The scan supports the alignment across the two mentions of the cape.
Keep the first name conjectural.

## 12 December 2026 · Does the crossing at 57 belong with the other s signs?

A search of the whole recto with the crop at 57 finds its closest other
match at 356, the single `x` in *governador* (normalized correlation
0.5834). Three `chi` examples follow at 224, 93 and 350 (0.5786, 0.5564,
0.5499). The first two scores are close. A specific difference is visible
in the upper arms. At 356 they open well above the crossing. At 57 they
almost form a level cap.

I measured the upper and lower edges of the largest connected ink component
in a 35 by 34 pixel window. For the lower edge, find the bottom pixel in
each column. Measure how far the contour climbs above the lower ink on
**both** sides, taking the smaller of those two heights. The greatest such
climb is the depth of the opening. Flip the crop vertically to repeat for
the top. These are pixel measurements on the native printed plates.

| Reviewed label | Positions | Bottom depth | Top depth |
| --- | ---: | ---: | ---: |
| triangle | 15 | 0–1 | 4–8 |
| chi except 57 | 10 | 3–10 | 2–5 |
| 57 | 1 | 6 | 2 |
| x at 356 | 1 | 6 | 9 |

All measurements stayed fixed when each window moved one pixel in any
of eight directions. The lower opening separates the two repeated types.
The upper opening distinguishes the closest match at 356 from 57. The
measurement was chosen after inspecting the forms. It checks these
editorial groupings on one reproduction and cannot supply a value for a
new sign. In particular it gives no reason to replace `chi` with an r
sign. Keep the literal s at 57 and the conjectural *Honduras*.

Extract [Mena García, PDF pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
with Poppler. Run from this directory with OpenCV and NumPy.

~~~sh
pdfimages -png -f 33 -l 34 mena.pdf /tmp/cape
python cape_shapes.py /tmp/cape-000.png /tmp/cape-001.png
~~~

## 13 December 2026 · The vowel before *setenta*

The initial group of v.2 is position 384. The
[independent reader](verso_collation/reader.tsv) wrote `doubleb?`
here and `doubleb` at 402, 436, 461, 474 and 551. All five unqualified
examples have the editorial label `tDouble`. The question mark matters.
The comparison below asks whether the upright form at 384 could
belong to this family. It leaves the independent labels, the editorial
split and the frozen agreement test intact.

On the native [Mena García plates, pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33),
the two short bars cross a stem ending in a very narrow foot. I took
40-pixel-high templates at 384, with widths 25, 29 and 33 pixels.
For each width I searched the writing area of each face at four blur
settings and three template scales using the correlation code in
`stem_scan.py`. Each search keeps the highest peak across scales.
On the verso I excluded the template's own peak.

| Leading match | Recto, 12 settings | Verso, 12 settings |
|---|---:|---:|
| 33, proposed *cómo* | 5 | |
| 160, *tomamos* | 6 | |
| 436, proposed *pueblos* | | 11 |
| Other | 1 | 1 |

The exceptions are the area near the end of *hallar* at (598,737)
with width 25 and sigma 0.65 and the strokes between 436 and 438 at
(376,462) with width 33 and sigma 1.6. I added both areas as controls
alongside 74, 209, 293, 385 and 391. For the local check, compare 384
with each control and all sixteen `tDouble` forms in both directions,
averaging the two correlations at each of five template offsets. The
leader is always 160 or 436. The second exceptional area is a strong
competitor. Only one to four of the sixteen forms beat it on the mean
across offsets. These settings reuse the same images and are correlated.

Withhold both occurrences of *con*. Each face separately gives
`c?n` at 383–385. Grouping 384 with `tDouble` gives *con* on each
face. The recto supplies six o positions in *navío*, *nos*, *tomamos*,
*oro*, *peligro* and *Truxillo*. The verso supplies one in *cavallo*.
This gives a graphic reason for the vowel already read in *con setenta*.
The initial of the earlier *[?con]* after the date is a different problem.
The reading count stays at 116 of 142.

~~~sh
pdfimages -png -f 33 -l 34 mena.pdf /tmp/bars
python double_bar.py /tmp/bars-000.png /tmp/bars-001.png
~~~

## 13 December 2026 · Can the capacity and freight words predict one another?

I took the 82 numbered records in the Academy's *Documentos legislativos*,
volume I, including their headings, from [Gutenberg 56452](https://www.gutenberg.org/ebooks/56452).
The text between the first numbered heading and the errata gives 7,380
distinct alphabetic forms after removing accents, folding v into u and
y into i, and lowercasing. I kept the words in the edition, including
abbreviations and transcription errors. The search can combine words from
different documents. It does not require an attested phrase.

Withhold 142–204 inclusive, covering the freight, the hiring of the boat
and the capacity. Using only accepted words on one face at a time, the
recto gives `?oneladas` at 193–201 and the verso gives `?o?eladas`.
Each admits just *toneladas* as one word and no division into two.
This assigns t to `smallM` at 193. The [image comparison](NOTES.md#comparing-the-units-initial-with-the-ordinary-t-forms)
supports grouping that sign with 149. The two sites have no other
occurrences in the reviewed transcription.

Now enumerate **every** division into two words at 145–155. Each face
gives the same mask. Compare the letters at 149 and 193 before accepting
a pair. No freight term or breakpoint was supplied.

| Treatment of 148 | Mask | Two-word fits | Fits sharing the letter at 193 | First words left |
|---|---|---:|---:|---|
| Retain | `?le??e?asta` | 8 | 4 | *fleyte*, *fleytes* |
| Omit | `?le?e?asta` | 9 | 4 | *flete*, *fletes* |

For example, *llegue hasta* fits with 148 retained but puts u at 149.
The singular freight forms allow *basta*, *fasta* or *hasta* as the
next word. The plurals allow *asta*. Immediately before *que*, the
volume has 23 instances of *hasta* and six of *fasta* with only whitespace
intervening, and none of *asta* or *basta*. The earlier evidence for
Castillo's own use of *asta* still matters.

Three checks limit this result.

- No single word covers 145–155. Allowing three words leaves 40 of
  364 combinations with 148 retained and 24 of 88 with it omitted.
  The two-word assumption does real work.
- [Record 27, p. 103](https://www.gutenberg.org/cache/epub/56452/pg56452-images.html#Page_103)
  supplies the only *toneladas*. It concerns oversized casks and the
  tonnage merchants chartered. Excluding this record removes every
  joint match. Its use supports the maritime sense only.
- [Record 53, p. 235](https://www.gutenberg.org/cache/epub/56452/pg56452-images.html#Page_235)
  supplies both longer spellings. It was already known when choosing
  the volume. Removing it eliminates the retained-mark matches while
  the shorter forms survive. No other single record besides 27 or 53
  eliminates either entire set.

The joint search supports the freight noun under either treatment of
the blot. It leaves the number of letters, the word division at 151 and
the tonnage figure unresolved. The word count stays at 116 of 142.

~~~sh
curl -fsSL https://www.gutenberg.org/cache/epub/56452/pg56452.txt -o /tmp/pg56452.txt
python freight_pairs.py /tmp/pg56452.txt
~~~

The normalized-newline text between the two headings has SHA-256
`5f46ef46c060549afd59b87847e381000d15cc477fc45f8f9ee22ef4cbd984f2`.

## 13 December 2026 · Does the freight result depend on Academy record 27?

The two volumes of Delfina Galván Alonso's *Extractos de los protocolos
del escribano Bernardino Justiniano* give a second test. The acts cover
different transactions from the Academy records. Both volumes share
an editor who modernized spelling, and earlier comparisons had used
individual acts from both. This is a vocabulary check on the same
cipher masks, with no Academy records in either search.

Use the two volumes separately. Withhold 142–204 and derive the letters
from each face in turn as in the preceding test. For this comparison
require **one word at 193–201** and allow every division of 145–155
into two words. Rejoin alphabetic words split with a hyphen at a line
end within each page. Results agree between faces.

| Numbered extracts | Only one-word unit | Occurrences | Pairs before and after requiring the shared letter, keep 148 | Same test, omit 148 |
|---|---|---:|---:|---:|
| I, 1–1468 | toneladas | 7 | 3 → 0 | 7 → 3 |
| II, 1469–2526 | toneladas | 3 | 1 → 0 | 3 → 1 |

The seven occurrences in volume I include four in [act 45](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6240/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-I.pdf#page=79).
Volume II gives a vessel's capacity in [act 1519](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6274/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-II.pdf#page=22).
The other two hits concern cargo. [Act 2433](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6274/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-II.pdf#page=379)
has a marginal note that the charter was never executed, and
[act 2503](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6274/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-II.pdf#page=394)
is incomplete. The three are separate written examples of the unit.

Omitting the mark gives *flete* followed by *basta*, *casta* or *hasta*
in I and only *flete hasta* in II. Only *hasta* occurs immediately
before *que* among those three in either volume. This combines individual
words from the extracts and does not establish an occurrence of the
entire phrase. The two-word unit check also admits *tonelada s* and,
with verso letters in I, *morel adas*. The single-word condition matters.

Two controls explain why this result cannot settle the blot.

1. Without rejoining line breaks, the first volume supplies a spurious
   *llete* from David Ma-llete on [PDF p. 307](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6240/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-I.pdf#page=307)
   and p. 333. Likewise *to-neladas* on p. 80 creates *neladas*.
   Either fragment introduces extra matches.
2. Neither modernized volume supplies *fleyte*. Add only to the freight
   vocabulary the [1519 accounts, printed p. 140](https://www.mercaba.es/renacimiento/pacifico_I_de_carlos_I_de_espana.pdf#page=155).
   Their single *fleyte* (normalized *fleite*) restores the retained-mark
   reading with both volumes. The same edition also prints *por flete*
   in a charge for a spar on [p. 176](https://www.mercaba.es/renacimiento/pacifico_I_de_carlos_I_de_espana.pdf#page=191).
   The short and long forms coexist in one set of accounts.

The unit now has support outside record 27. Keep both the capacity
figure and the exact freight spelling conjectural. During the comparison
I corrected the diagnostic lookups in `freight_pairs.py` so asking about a
missing word cannot insert it into the vocabulary. All five lookup
words were present in the Academy data. The complete Academy output
was identical before and after the fix.

Use the two linked Galván volumes and the 390-page accounts PDF in
that order. Poppler 24.02.0 gave the results above.

~~~sh
pdftotext -layout -f 64 -l 515 tomo-I.pdf /tmp/acts1.txt
pdftotext -layout -f 6 -l 398 tomo-II.pdf /tmp/acts2.txt
pdftotext -layout accounts.pdf /tmp/accounts.txt
python freight_protocols.py /tmp/acts1.txt /tmp/acts2.txt /tmp/accounts.txt
~~~

## 13 December 2026 · The unit before the price

I now read *toneladas* at 193–201. This adds one word to the working
reading, bringing it to **117 of 142**. It leaves the quantity in
*[?quinze] toneladas* open. The initial t is inferred from the word.
The other eight letters follow from the recto even when the passage
from *traer* through *personas* is excluded.

The earlier word searches assumed an end at 201. To check that boundary,
withhold **137–277**, including both instances of `smallM`, and train on
one face at a time. At 186–204 the resulting strings are

~~~text
recto  q?in?ae?oneladassor
verso  q?in?ae?o?eladassor
~~~

Take the start of *quinientos* at 205 as fixed. Try every start from
186 through 203 and every possible division of the remaining signs into
two nonempty words ending at 204. Unknown letters are free. A mismatch
at a known letter costs one substitution. No signs may be skipped.
This scores positions independently. It allows even a repeated sign
to take different letters at unknown positions.

For the word containing the disputed sign, require the first of the
two words to cover 193. This permits a start earlier than 193 and any
break after it. All six searches give zero exact pairs. With **one**
substitution, every pair begins with *toneladas* at 193–201, and every
substitution falls in the following word.

| Vocabulary | Pairs per face | Second words, normalized |
|---|---:|---|
| Justiniano I | 4 | dor, por, ser, son |
| Justiniano II | 5 | por, ser, sol, son, tor |
| Academy | 4 | por, ser, soi, son |

The candidates are extracted strings, including fragments. The sense
favors *por* before a price, but 202 gives s elsewhere. Keep *[?por]*.
With two substitutions the singular *tonelada* becomes possible in
both Justiniano volumes, and the verso also admits *soberadas* in II.
If 193 need not be covered, the first competing start at a cost of at
most one is 198 (*adas* in I), leaving five signs between the proposed
numeral and that fragment. The test checks a local division conditional
on the two-word construction. It cannot validate the preceding numeral.

The decision rests on the eight outside letters, the shared sign in
the freight word and the stable boundary in a maritime context. The
freight spelling remains conjectural. To avoid feeding the inferred t
back into the test of the blot, `freight_check.py` continues to withhold
the unit. Earlier analyses using the 116-word alignment can be replayed
at commit `31fbf5e06`.

Use the two Poppler extracts and the Academy text prepared above.

~~~sh
python unit_boundary.py /tmp/acts1.txt /tmp/acts2.txt /tmp/pg56452.txt
python replay.py --check
~~~

The search results were identical before and after changing the status
of the unit. Replay also compares the Spanish words and their brackets
with the alignment, excluding the heading and clear abbreviations.

## 13 December 2026 · Adjacent phrases on the recto

I read *con* at 74–76 in *con harto [?trabajo]*. Position 74 is
a singleton. The c comes from the phrase, with the final two letters
supplied by either face. Castillo's [26 May letter](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=3)
uses the plural construction *con hartos trabajos*. The earlier
[image review](NOTES.md) distinguished the first sign from the barred
t in *puerto* and *setenta*. This adds one contextual word to the draft,
bringing it to 118/142. The spelling at 87 remains open between such
forms as *trabajo* and *trabaxo*.

Withhold 37–96, including the cape, date and hardship clause. Train
separately on accepted recto and verso words. The reviewed signs at
62–66 give `?in?o` from the recto and `?inco` from the verso. Even
without the disputed fourth letter, *cinco* is the only completion
common to all three vocabularies used for the capacity test. Justiniano I
also gives *cinto* and *pinto*, and II gives *cinto*. This step uses
neither a month nor a list of days.

For a check on the boundaries, index all sequences of three alphabetic
words separated by whitespace on the same Justiniano page or in the
same Academy record. Use the same normalization as for the capacity,
including ç → c. Match every sequence at every start on the recto.
Each question mark allows any one letter. Find pairs of matching spans
where one ends immediately before the other begins. Their lengths,
offsets, sources and vocabulary are unrestricted within this index.

| Reviewed letters from | Spans with at least nine known positions | Adjacent pair |
|---|---:|---|
| Recto | 9 | 62–73, 74–88 |
| Verso | 12 | 62–73, 74–88 |
| Both | 9 | 62–73, 74–88 |

The two phrases are *cinco de março* in [Academy record 21, p. 78](https://www.gutenberg.org/cache/epub/56452/pg56452-images.html#Page_78)
and *con harto trabajo* in [Justiniano I, act 1411, p. 490](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6240/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-I.pdf#page=489).
The first dates a royal letter at Toro in 1505. The second describes
land acquired through hard work in the abstract of Jaime Joven's will.
Neither is an account of Castillo's landing.

The nine-letter cutoff was chosen after exploring the matches. At
eight known positions per phrase the verso also permits 77–89 followed
by 90–98. At seven the recto and combined evidence add 74–88 followed
by 89–96. Removing the closed-eight value from the verso evidence leaves
eight known letters in the first phrase. The pair still fits at eight.
With the original broad sign labels there is no adjacent pair at nine.
In particular those labels give t at 74 and n at 87. These comparisons
depend on the reviewed grouping, and the two printed parallels were
found during the search. Keep the date bracketed, especially given
the uncertain day signs and the unresolved month sign at 72.

Run after preparing the same three texts used for the unit boundary test.

~~~sh
python phrase_join.py /tmp/acts1.txt /tmp/acts2.txt /tmp/pg56452.txt
~~~

The output is unchanged when *con* at 74 is counted. The unit test
gains one recto witness for the n at 189 with no change in its matches.

## 13 December 2026 · The words before the second Hernández

A second Castillo text supplies the July letter's wording. The
[memorial, PDF p. 6](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2068.pdf#page=6)
uses *causa de la muerte de* before Benito Hurtado. The
[1 July letter, PDF p. 1](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2054.pdf#page=1)
has *cavsa de la muerte de* before a reference to many Christians.
These are parallels for the construction. The name in the cipher
comes from the signs following it.

I searched the text layers of these two documents and the letters of
20 and 26 May for runs of two or more whole words separated only by
whitespace on one page. The first-page headings are excluded. This
matters because the [26 May heading](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=1)
mentions the death of Francisco Hernández. Including it would introduce
*la muerte de* even after the July letter and memorial were removed.
The script uses the extracted spellings with the usual accent, v/u
and y/i normalization. It retains 59,648 distinct strings up to the
length of the four lines tested.

Train on the 33 read words wholly within lines 1–10 of the
[independent transcription](verso_collation/reader.tsv).
At every start in lines 11–14, try each phrase that fits in the
remaining space. Leave absent and conflicting sign assignments free.
Only known letters count toward the mismatch total.

| Allowed mismatches | Longest match | Positions | Letters from the independent labels |
|---|---|---|---|
| Zero | *de la muerte de* | 580–591 | `de??muertede` |
| Exactly one | *causa de la muerte de* | 575–591 | `aa?sade??muertede` |

Each result survives removal of either document alone. Removing both
drops the longest exact fit to seven letters, *qual syn* at 543–549,
a poor reading in context. Thus length alone can mislead.

The mismatch at 575 is the reader's ordinary 8, giving a in training.
Extending training through 573 assigns i to the reader's `loopbar`
at 577, so the longer phrase now needs two changes. The shorter match
survives. At 582 the reader's `smallhook` has no training example.
At 583 the first ten lines give five a and two l for `cupm`.

As a separate check, train on the recto using the reviewed labels.
The longest exact fit is now 575–591, with `?ausade?amuertede`.
The editorial sign at 582 also occurs in the unresolved address at
28. Keep *[?la]* as a strong contextual proposal. The two documents
supply no independent cipher value for that sign.

Run in this directory with Poppler 24.02.0. The script uses the
first words of the extracted bodies to skip the headings.

~~~sh
for n in 46 47 54 68
do
    curl -fsSL "https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%20${n}.pdf" -o "/tmp/cc${n}.pdf" || exit 1
    pdftotext -layout "/tmp/cc${n}.pdf" "/tmp/cc${n}.txt"
done
python closing_phrases.py /tmp/cc46.txt /tmp/cc47.txt /tmp/cc54.txt /tmp/cc68.txt
~~~

## 13 December 2026 · The vessel noun and the b in cabo

[Justiniano I, act 1147, 1 April 1527, PDF p. 393](https://hdiecan.org/wp-content/uploads/tainacan-items/5/6240/GALVAN-1990-Protocolos-de-Bernardino-Justiniano-1526-1527-tomo-I.pdf#page=393)
describes a quarter share in a fishing boat. The printed abstract has
*un barco de pescar*. The 1519 accounts have *vn barco en* on
[PDF p. 69](https://www.mercaba.es/renacimiento/pacifico_I_de_carlos_I_de_espana.pdf#page=69)
and [PDF p. 190](https://www.mercaba.es/renacimiento/pacifico_I_de_carlos_I_de_espana.pdf#page=190).
I checked all three against the printed pages. Only the first supplies
the complete wording proposed before the capacity. These are parallels
for Spanish usage. None identifies the vessel in Castillo's letter.

Fix the outer limits 177–185. Withhold 137–277 from the key, including
the vessel, unit and fare. Collect every run of whole words totaling
nine letters in the two Justiniano volumes, the Academy records and
the 1519 accounts. Require whitespace between words within a page or
Academy record. Use the same line-end joins and spelling normalization
as in the freight comparison. There are 28,959 distinct normalized
strings, including 11,879 attested as three words. Test them all
without imposing internal breaks. A question mark costs nothing.
Each different known letter costs one. No insertion or deletion is allowed.

| Key source | Original groups | Reviewed groups | Candidates at cost one, original / reviewed |
|---|---|---|---:|
| Recto | unbareode | unbareode | 1 / 1 |
| Verso | un???eode | un?a?eode | 14 / 6 |
| Both | unb?reode | unbareode | 1 / 1 |

No exact match occurs. Every singleton is *un barco de*, changing
**182** from e to c. Removing act 1147 would remove that phrase
from the comparison altogether. The two account examples continue
with *en*, where both faces give *de*.

The reviewed recto gets **b** at 179 from sign 2 in *cabo* at 48.
Withhold the word starting at 46 and the resulting *un?areode*
also permits *un carro de* and *vn jarro de* (1519 accounts,
PDF pp. 108, 128 and 182). Conversely, keeping *cabo* and removing
both sources of the r (*Truxillo* and *Honduras*, starts 297 and 321)
leaves *un barco de* alone. Removing all three gives the same six
candidates as the reviewed verso. The uniqueness thus depends on a
single outside b and on the comparison texts. The manuscript sign
at 182 still gives e, so *[?barco]* stays conjectural.

Use the Poppler extracts and Academy text prepared above.

~~~sh
python vessel_span.py /tmp/acts1.txt /tmp/acts2.txt /tmp/pg56452.txt /tmp/accounts.txt
~~~

## 13 December 2026 · The verb before the founder’s name

I now read *que pobló* at 457–464. The b at 462 is contextual.
[Castillo on 26 May, p. 1](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=1)
uses this verb for the same towns, placing Francisco Hernández
between *que* and *pobló*. This text informed the hypothesis.
The tests below measure its specificity within four texts by Castillo.

### With neither surname used

Withhold 417–498 and everything from 592 onward, including the
second surname. Derive a key from read words on one face. Keep
positions with no unique value open. Take the eight positions after
the first cursive entry and before the apparent cancellation on v.6.
Search the bodies of documents 46, 47, 54 and 68 using the same
starting words as in the preceding closing comparison. Retain whole
words totaling eight letters. Allow one internal run of up to three
words to drop out. Try all splits including no split. Require whitespace
between words and stay on the same page.

| Sign labels | Training face | Pattern | Matches in the extracted text |
|---|---|---|---|
| Reviewed | Recto | q?epo?lo | que poblo |
| Reviewed | Verso | ??epo?lo | que poblo |
| Original | Recto | q?epo??o | que poblo, que podro |
| Independent reader | Verso | ??epo??o | que poblo, que podro |

I checked both passages on the printed pages. The competing
[20 May passage, p. 2](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2046.pdf#page=2)
reads *que nunca podra*. The extraction changed the final a to o.
After correcting that one token all four searches give *que poblo*
alone among 4,191 strings. All four use the same May 26 passage.
Without it there is no match. Neither *que por lo* nor *que pollo*
matches a source under these rules. The result cannot exclude wording
absent from these texts.

### Bringing the name back

Independently take every four consecutive words and try all 24
orders. Let two words fill the eight positions, one word occupy
the cursive slot at 466 without scoring its letters, and one fill
467–475. This allows 468 distinct pairs of scored strings. Count
one error for each disagreement with a known letter. Then require
that same last word also at 593–601. The following pairs of numbers
give the minimum cost and the next distinct cost.

| Labels and training | First surname | Both |
|---|---:|---:|
| Reviewed recto | 2 / 7 | 3 / 8 |
| Reviewed verso | 2 / 6 | 3 / 7 |
| Original recto | 2 / 6 | 3 / 7 |
| Independent verso | 2 / 5 | 4 / 7 |

Every minimum uses *que pobló Francisco Hernandez* in that order.
With reviewed labels the differences are 474 (o for e), 475 and
601 (s for z). The independent reader also gives t for r at 595.
Keep the first surname and the cursive expansions conjectural.

I rechecked the [native plate](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=34)
at the coordinates in NOTES.md under “Native image extraction for the
two barred stems”. At 462 the stem curls back up on the left. At 488
it stops just below the crossbar. The independent reader grouped
them together. A merged sign would require the same letter in
*po?lo* and *L?ón*. The contextual b depends on the distinction.
No other occurrence independently supplies it. The revised reading
counts 119/142 cipher words. For the earlier 33-word closing training
set use commit `3cc67c988`. Adding *pobló* gives 34 training words
and leaves the longest closing matches unchanged.

Use the four Poppler extracts prepared for `closing_phrases.py`.

~~~sh
python founder_words.py /tmp/cc46.txt /tmp/cc47.txt /tmp/cc54.txt /tmp/cc68.txt
python replay.py --check
~~~

## 13 December 2026 · Two other witnesses to the r in the proposed month

The [calendar subsets](#12-december-2026--how-few-words-locate-the-landing-date)
all depend on the value of sign 71. I looked for its closest shapes
on the [print recto, PDF p. 33](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
and the [colour recto, PDF p. 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60).
Both show the same manuscript. In each, the strongest matches outside
the source crop are at 15 (*para*) and 79 (*harto*). Both are written
**13**. The longer curved stroke at the left of 71 still looks like
a 6 to me. I keep the transcription **63**. Both labels give r.

Use the normalized correlation search in `stem_scan.py` on the recto
body. At each of three crop sizes and three smoothing settings, try the
center and four one-pixel shifts. Each trial takes the best peaks across
three scales, suppresses nearby duplicates and drops the source region.
The locations for scoring were identified after looking at the peaks.

| Reproduction | First at 15 | First at 79 | Both in first two |
|---|---:|---:|---:|
| Print | 32 | 13 | 38/45 |
| Colour | 23 | 22 | 44/45 |

As a sensitivity check repeat with the left or right half of each
template. The left alone never gives either position first. The right
alone gives 79 first in 10 print and 40 colour trials. Neither half
recovers the pair in the first two. The comparisons are correlated
and the shapes share a right-hand 3. These counts cannot decide the
first digit.

For the calendar comparison exclude positions 1–96, including both
image matches, and words starting at 193, 245, 297, 321, 460 and 575.
The 98 remaining read words include no example of **63**. Six supply
r for **13** in *factor*, *oro*, *peligro*, *nras*, *aribados* and
*hera*. Scan all starts with the 1,280 phrases from `date_scan.py`.
Leave each unassigned position free.

| Treatment of 71 | Positions 60–73 | All fits |
|---|---|---|
| Leave 63 unknown | ?n?in?odema??o | 5 March at 60–73 and 5 May at 60–72 |
| Test 13 locally | ?n?in?odemar?o | 5 March at 60–73 |

The shorter May fit leaves 73 outside the phrase. Both March spellings
fit. Neither this comparison nor a calendar list establishes that a
date was intended. Keep *[?cinco]* and *[?março]*. I also excluded
the newly read *pobló* from the original subset test to preserve its
113 training occurrences. It again returns 398 sufficient quartets.

Use OpenCV 5.1.0 and NumPy 2.5.5 with the files above.

~~~sh
pdfimages -f 33 -l 33 -png mena.pdf /tmp/month
pdfimages -f 60 -l 60 -j catalogue.pdf /tmp/plate
python month_shape.py /tmp/month-000.png /tmp/plate-006.jpg
python date_scan.py
~~~

## 13 December 2026 · Testing the proposed gaps across the whole draft

Run `python draft_fit.py` here. The input is the proposed spelling of
each of the 119 accepted and 22 tentative cipher words with alphabetic
readings. Leave out the four signs assigned to the proposed honorific
at 28–31, clear insertions and marks. Use the normalization and
minimum exceptions rule of [joint_check.py](joint_check.py) above.
Each sign label gets one value across both faces. Count the uses of
each label that would have to be exceptions, allowing ties for its
most frequent value. No key values are fixed. The gaps needed to fit
the proposed lengths are **additional** to these exceptions.

Four words have unequal lengths. Trying all 5 × 7 × 8 × 10 placements
gives 2,800 alignments. The original groups (ignoring leading question
marks) require 43 exceptions at best, the reviewed groups 13 across
ten labels. For the accepted words alone the counts are 21 and zero.
The reviewed labels reflect earlier reading decisions, so these counts
measure internal agreement and cannot independently validate the key.

| Proposed word | Best with original groups | Best after review |
| --- | --- | --- |
| cómo | skip 35 or 36 | skip 35 or 36 |
| quinze | skip 191 | skip 191 |
| hallamos | omit fifth letter a | omit fifth letter a |
| gobernador | omit b or first e | omit first e |

There are four original and two reviewed optima. For each row,
forcing a placement outside the listed optima costs just one more
exception after optimizing the other three. In particular, both
transcriptions isolate 191, while the apparent precision about
*gobernador* depends on the review.

Change only one word at a time, reoptimizing all placements. The
table gives the change from 13 exceptions with reviewed labels.

| Alternative | Change | What the comparison allows |
| --- | ---: | --- |
| llegamos | +1 | Same length as *alegamos* |
| mayo | 0 | Skip 71 or 72, one more gap than *março* |
| flete | 0 | Skip 147, 148 or 149, one more gap than *fleyte* |
| veinte for capacity | +1 | Skip 191, as for *quinze* |
| treinta for the tens | +2 | Omit initial t or following r, one more gap than *veinte* |
| hallemos | 0 | Omit fifth letter e |
| Hernandos at 467 | −1 | Preserve the literal o at 474 despite *Hernandes* at 593 |

Even separating the two `dark4` signs at 55 and 72 hypothetically
leaves *março* and *mayo* tied at 12. In that experiment May must
skip 71, placing its y at the newly isolated sign. The month therefore
depends on whether an extra sign is plausible and on the chronology.
Likewise, the capacity comparison locates a gap more consistently than
it identifies a number. No transcription or word status changes here.
