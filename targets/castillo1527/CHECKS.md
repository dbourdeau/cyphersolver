# Castillo, folio 179

**Counting correction, 13 December 2026.** The current edition has 116/142 words read. The four contextual proposals below each lack independent evidence for one letter. Commit `b061b0fb5` preserves the exploratory 120-word run, including its training sets. Earlier totals in this log describe interim runs. The working key keeps the hypotheses so that the literal decode is reproducible.

## Reproduce the source comparisons in PR #1986

From `targets/castillo1527`, run the following in an environment with Bash,
curl, GNU sha256sum, Poppler and Python. The reference run used Poppler
24.02.0, Python 3.13, numpy 2.5.5, opencv-python-headless 5.1.0.95 and
Pillow 12.3.0.

~~~sh
work=$(mktemp -d)
bash review_sources.sh "$work"
~~~

The script downloads 40 source files and invokes the project's corpus
loader for Quijote and Vasto. It saves one log per comparison and checks
the downloaded files and all twelve logs against the two SHA-256 lists.
After an interrupted download, repeat the second command with the same
directory. Completed downloads are reused. If a checksum changes, inspect
the corresponding source or log before interpreting the comparison.
Different OCR layers, text extraction or floating-point output can change
the hashes. The three text hashes in `plume_scan.log` include the two
corpora managed by the project.

For the date and capacity see `phrase_join.log` and `unit_boundary.log`.
For the founder, towns and the sign at 438 see `founder_words.log`,
`naming_scan.log` and `plume_scan.log`. The other seven logs compare
manuscript shapes. The image `threes.png` shows the numeral crops.
Matching the logs confirms the computations. The choice of comparison
texts and segmentation of the manuscript still need independent review.

Run `python targets/castillo1527/context_check.py` to rebuild the sign values
from the 451 positions in accepted words, ignoring all proposed letters in
the working key. The sign segmentation still comes from the reviewed
transcription, so this checks reuse within that transcription.

| First position | From accepted words | Missing value |
| --- | --- | --- |
| 62 | `?inco` | 62 kinkOne |
| 74 | `?on` | 74 unbarredDoubleLoop |
| 193 | `?oneladas` | 193 smallM |
| 460 | `po?lo` | 462 fSingle |

The proposed freight word gives `?le??e`. Its position 149 and position
193 share smallM. Using the proposed unit to fill the freight word and
then citing that word to confirm the unit would count the same inference
twice. A complete match alone also cannot confirm word boundaries, as
the unfinished final `lo` illustrates.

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

I propose *[?toneladas]* at 193–201. The exploratory run counted **117 of 142**. It leaves the quantity in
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

I propose *[?con]* at 74–76 in *[?con] harto [?trabajo]*. Position 74 is
a singleton. The c comes from the phrase, with the final two letters
supplied by either face. Castillo's [26 May letter](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=3)
uses the plural construction *con hartos trabajos*. The earlier
[image review](NOTES.md) distinguished the first sign from the barred
t in *puerto* and *setenta*. The exploratory run counted 118/142. The spelling at 87 remains open between such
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

I propose *que [?pobló]* at 457–464. The b at 462 is contextual.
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
No other occurrence independently supplies it. The exploratory run
counted 119/142 cipher words. For the earlier 33-word closing training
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

## 13 December 2026 · How precise is dos meses?

The letter reports that the governor had left two months earlier.
I would keep *dos meses* in the reading and avoid using it to date
either end of the interval to the day.

Run `python elapsed.py` in this directory. For each group of words
marked read, build a key from that group alone. Search all 596
eleven-sign windows for *dos meses que* without using the filed
word breaks to position it. Repeat with each set of sign labels,
removing leading uncertainty marks in the original.

| Training positions | Distinct normalized words | Only start | Mask at 343–353 |
| --- | ---: | ---: | --- |
| 101–328 | 34 | 343 | dos?esesque |
| 278–328 alone | 11 | 343 | dos?esesque |
| 386–606 | 29 | 343 | dos?esesque |

Both label sets agree. The small middle sample is part of the
first, and excludes the freight, capacity and price. Removing any
one word type from the first sample leaves the mask intact.
Removing *que* from the verso sample loses the q. The reviewed
label of 346 occurs only here. Its original companion at 278 is
itself uncertain and contributes no value to these keys.

The s at 348 matters. Recto *Española*, *pesos*, *nras* and *es*
and verso *sabiendo*, *ciertas*, *personas* and *sin* support it.
Thus *dos vezes que* and *dos veces que* conflict at 348. If one
allows *dos veses que*, the signs alone cannot separate it from
*dos meses que*. This is a spelling test. I have no witness for
*veses* in these two texts.

### Two other uses by Castillo

With the optional files below the script takes contiguous triples
of alphabetic words separated by whitespace on a single PDF page.
It retains eleven letters after the usual normalization, including
u for v. Headings are included. Of 112 distinct strings in document
47 and 4,738 in document 838, only *dos meses que* fits in each.
The counts depend on the PDF text layer. I checked the matches on
the printed pages.

- [26 May 1527, document 47, PDF p. 2](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=2).
  Castillo reports the discovery of mines. The print has *puede
  aver dos meses que* where extraction gives *puecle* for *puede*.
- [7 January 1529, document 838, PDF p. 4](https://sajurin.enriquebolanos.org/docs/AVB-CS-T17-DOCUMENTO%20838.pdf#page=4).
  Castillo and Cereceda use *puede aber dos meses que* for Diego
  de la Tovilla’s arrival in León. On [the next page](https://sajurin.enriquebolanos.org/docs/AVB-CS-T17-DOCUMENTO%20838.pdf#page=5)
  the same petition restates this as *son pasados dos meses*.
  The same document uses [*vezes* for occasions](https://sajurin.enriquebolanos.org/docs/AVB-CS-T17-DOCUMENTO%20838.pdf#page=6).
  [Cereceda’s later account, pp. 100–101](https://sajurin.enriquebolanos.org/docs/AVB-CS-T17-DOCUMENTO%20838.pdf#page=100)
  gives November 1528 for Tovilla’s arrival, without specifying a day.

The second example shows the same writers moving from an estimate
to an unqualified duration within one petition. It cannot establish
whether the interval reported at Trujillo was rounded or by how much.
Neither parallel dates Salcedo’s departure.

~~~sh
sample=$(mktemp -d)
base=https://sajurin.enriquebolanos.org/docs/AVB-CS
for item in 1:47 17:838; do
  n=${item#*:}
  curl -fsSL "$base-T${item%:*}-DOCUMENTO%20$n.pdf" -o "$sample/$n.pdf"
  pdftotext -layout "$sample/$n.pdf" "$sample/$n.txt"
done
python elapsed.py "$sample/47.txt" "$sample/838.txt"
~~~

## 13 December 2026 · Testing fletes hasta at full length

Diego Álvarez Osorio’s petition gives a tempting eleven-letter
match for the length of signs 145–155. He writes of *otros fletes
hasta* Nicaragua from Panama. Here *hasta* introduces a destination.
In Castillo it would have to introduce a clause with *que*.
[Document sewn to the preceding letter, Somoza III, printed p. 115](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo03.pdf#page=117)

Even without the capacity reading, **fletes hasta fails at 150**.
Withhold 137–277 and build a key from words marked read on each
face separately. The reviewed groups give these alignments.

~~~text
start        145  150  155
recto         ?le??e?as?a
verso         ?le??e?asta
Osorio        fleteshasta
long singular fleytehasta
long plural   fleytesasta
short sing.   fle-tehasta
short plural  fle-tesasta
~~~

The ff sign at 150 gives e five times in the remaining recto
sample and twelve in the verso sample. The original groups
also give e there. Their verso key separately gives u at 151,
where review distinguishes the curled cross. With t transferred
from *toneladas* at 193, the Osorio wording also conflicts at
149, where it needs e. The two short readings above assume the
dark mark at 148 does not count. Skipping it and taking *asta*
instead of *hasta* still allows a plural. None of these comparisons
supplies the initial f.

### Printed spellings and the limits of this sample

- Castillo’s [26 May letter, I, PDF p. 233](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=233)
  prints *caravela que yo traxe fletada*. The separate
  [document 47, p. 2](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=2)
  has *lletada* in its text layer. The image reads *fletada*.
  These are two reproductions of one passage. Castillo’s
  [memorial, I, PDF p. 300](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=300)
  has singular *el flete* for the Honduras passage.
- On 19 March 1529 the accountant Andrés de Cereceda refers to
  *los fletes de su camino* in a declaration about his resources.
  This is a close example of the plural for travel costs. It
  gives no price or spelling for the 1527 charter.
  [Somoza XVII, document 838, PDF p. 153](https://sajurin.enriquebolanos.org/docs/AVB-CS-T17-DOCUMENTO%20838.pdf#page=153)

In the four full-volume text layers, whole-word counts for
*flete / fletes* are I 3/1, II 1/4, III 4/4 and IV 13/1.
No *fleite(s)* or *fleyte(s)* appears by this search. The
extraction error in the verb illustrates why absence is weak
evidence. Nor can a printed edition establish the spelling
of a different text in cipher.

Run `python freight_local.py` here for the sign test. The optional
files below add all pairs of alphabetic words separated only by
whitespace on the same PDF page, including headings. Count distinct
lowercase pairs before accent and y/i normalization. Test the 23,262
eleven-letter pairs as written and the 25,279 ten-letter pairs
skipping 148 only. Neither reviewed mask admits an exact pair.
Each admits twelve pairs with one conflicting letter. Adding only
the unit’s t at 149 leaves just [*pleyto hasta*, IV, PDF p. 533](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo04.pdf#page=533)
at one conflict. That legal passage requires o at 150. This
search tests adjacent wording. The earlier Academy comparison
allows words drawn from separate passages.

~~~sh
sample=$(mktemp -d)
for i in 01 02 03 04; do
  curl -fsSL "https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo$i.pdf" -o "$sample/$i.pdf"
  pdftotext -layout "$sample/$i.pdf" "$sample/$i.txt"
done
python freight_local.py "$sample"/0?.txt
~~~

## 13 December 2026 · Do the three proposed c signs form a group?

The readings *barco*, *Nicaragua* and *como* all require c where
the key supplies e. The proposed exceptions at 182, 419 and 525
do not pick one another as nearest neighbours consistently enough
to introduce another sign class. I retain *bareo*, *niearagua*
and *eomo* in the literal replay.

I compared every occurrence of `oHash` and `kinkTwo` with five
plain 6 signs for c as controls. This gives 24 sites on the
[two plates, PDF pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33).
At each manually chosen centre, use the same template size for
every site. Take the best normalized correlation across three
scales and nearby displacements for each of the five template
shifts in stem_scan.py. Average the five scores and then average
both directions. Below are the best matches in each category at
36 by 32 pixels. The two e columns use words marked read.

| Site | Other proposed c | Nearest e | Nearest e on same face | Plain 6 |
| --- | --- | --- | --- | --- |
| 182 | 419 (.500) | 158 (.557) | 158 (.557) | 46 (.478) |
| 419 | 525 (.511) | 115 (.593) | 441 (.532) | 46 (.436) |
| 525 | 419 (.511) | 115 (.681) | 594 (.600) | 46 (.522) |

Each site resembles an accepted e on its own face more than
either other proposed c at all three sizes on these plates.
At the middle size every site's closest neighbour among the
other 23 has the same reviewed label. This checks graphic
consistency. It cannot establish a unique plaintext value.

To compare groups, leave out 468 in the tentative first surname.
Among the remaining ten `oHash` and eight `kinkTwo` signs, form
all 280 triples with one of the former and two of the latter.
Rank them by mean of the three pair scores, highest first. The
proposed triple ranks 76th, 73rd and 88th at 32 by 28, 36 by 32
and 38 by 36 pixels. These ranks describe the selected sample.

### A different result on the publisher’s verso

Repeat on the same twelve verso sites in the [530 by 735 image](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png).
At 20 by 16 and 22 by 18 pixels, **419 is closest to 525**.
At 24 by 20 it is closer to 441 in *están* (.764 against .757).
At all three sizes 525 ranks both 441 and 594 in the second
surname ahead of 419. The two reproductions show the same leaf.
The different rankings limit what can be inferred from one
pair of crops. The scale of the pixel scores also changes between
reproductions.

Run here with Poppler, OpenCV and NumPy.

~~~sh
sample=$(mktemp -d)
curl -fsSL https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf -o "$sample/mena.pdf"
curl -fsSL https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png -o "$sample/verso.png"
pdfimages -png -f 33 -l 34 "$sample/mena.pdf" "$sample/scan"
python town_loops.py "$sample/scan-000.png" "$sample/scan-001.png" "$sample/verso.png"
~~~

## 13 December 2026 · The price and the town noun after s

Positions 202 and 431 are the only places in the literal working
decode where s follows s. The pairs are `18 24` and `chi 24`.
The proposed *toneladas por* and *unos pueblos* both need sp.
I found four literal sp pairs in the 606 positions, including one
inside *Española*. All four start with 24, followed by 35 at 13,
69 at 117 and 517, and 64 at 270. Thus all six pairs contain 24,
but it changes sides in the two doubtful cases. The observation
depends on the proposed readings. It gives no general rule for
converting 24 to p. The opening *La [?presente]* also needs p at
3 without a preceding s. A literal ss across two words is entirely
possible, as in the alternative *toneladas son*.

### Searching continuous prose without a list of place words

I used the later narrative of Bernal Díaz del Castillo, a different
author from Rodrigo del Castillo. I chose this work after considering
the town reading. Its references to Honduras include a passage about
Sandoval and Olancho in [volume III](https://www.gutenberg.org/files/64947/64947-h/64947-h.htm).
This is evidence for phrasing only.

Build the two keys separately from accepted words on each face.
Exclude 417–455 and every instance of *a, unos, pueblos, que, estan*
on either face. Both yield `aunossuebios?ue` at 426–440. Compare
every sequence of complete words totalling 15 letters within each
volume, ignoring punctuation and allowing boundaries between sentences.
Count mismatched known letters, with no internal word divisions supplied.
The downloaded texts include headings and notes. Repetition counts
are occurrences in those texts, not independent testimonies.

| Span | Windows in I, II, III | Nearest wording | Substitutions |
| --- | --- | --- | --- |
| 426–440 | 30,032 / 32,424 / 23,887 | *a unos pueblos que* (6) | 2 |
| 426–445 | 30,298 / 32,446 / 23,722 | *a unos ranchos que estan* (1), *otros pueblos que estan* (2) | 5 |

For 15 letters the next candidates cost five. Even dropping both
endpoint restrictions, the sole closest string is *aunospueblosque*
(seven matches, including the end of *para*). The extended mask adds
`estan`. The proposed full sequence is absent from the sample and
the winners change. In particular, [volume I](https://www.gutenberg.org/files/64945/64945-h/64945-h.htm)
provides an actual competing noun, *ranchos*. The shorter result
supports the wording, leaving both the written 24 at 431 and V at
435 in conflict. Keep *pueblos* and the price connector provisional.

Run from this folder with Python 3.10 or later. The script prints
hashes of the normalized token streams.

~~~sh
sample=$(mktemp -d)
for id in 64945 64946 64947
do
    curl -fsSL "https://www.gutenberg.org/cache/epub/$id/pg$id.txt" -o "$sample/$id.txt"
done
python town_frames.py "$sample/64945.txt" "$sample/64946.txt" "$sample/64947.txt"
~~~

## 13 December 2026 · The day without the month

The exploratory run counted *cinco* at 62–66 on contextual evidence,
giving 120/142 words. The edition reads *en [?cinco] de [?março]*.
The evidence for the numeral does not establish a 5 March landing.

**Manuscript check.** The first c still depends on the word. In the
[Mena García plates](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
the small eye and bar at 62 resemble examples of e. The strongest
non-self matches in the two search areas are near 115 and 441,
both read e, at all three smoothing levels below. The extra stroke
on the right of those examples is difficult to see at 62. I retain
the separate label. The other c has stronger visual support through
the closed upper loop at 65 and its counterpart at 575 in *causa*.
The comparison below deliberately drops both letters.

**Continuous text.** Withhold positions 37–96, both instances of
*causa* and all occurrences of *en* and *de*. Train separately on
accepted words on each face. At 60–68 both faces give `?n?in?ode`.
The original labels force a at 65 and give no corpus hits. In the
reviewed mask each known letter has at least two other witnesses
on each face except d and e at 67–68 on the verso, with one each.

Search every character offset within a Justiniano page, Academy
record or Bernal Díaz volume, stripping boundaries and using the same
normalization as the town test. Neither a list of dates nor any
month letters enter this search. All six hits have *cinco* in the
middle, two in volume I, three in II and one in III of Bernal Díaz.
None occurs in the other three sources. Only one has *en* as the
first two letters, in a description of horsemen in groups of five
in [volume II](https://www.gutenberg.org/files/64946/64946-h/64946-h.htm).
These are parallels for the letters, not reports of this voyage.

There is a useful trap in cutting the mask short. Ending at 66
admits nine *finco* strings in Díaz. All cross a boundary after
*fin*, with the next word beginning *co*. None survives the d at 67.
Ending at 67 still admits *finto* twice. With the e at 68 included
only *cinco* survives. Omitting any of the six known letters from
the full mask admits competitors.

**How much can a sole completion tell us?** On the same face take
every nine-position span of already read cipher words outside 60–68.
Hide the same positions and compare the five central letters to the
draft. Different outer letters may still give one central answer.

| Mask applied to 297 overlapping controls | No hit | Multiple answers | Unique, agrees | Unique, disagrees |
| --- | ---: | ---: | ---: | ---: |
| Six letters given | 60 | 154 | 63 | 20 |
| Also give the counterpart of 65 | 87 | 84 | 110 | 16 |

Even nine hits from one volume can mislead. At 379 the first mask
returns *micon* in place of *licon* within *alli con se…*. Among
the controls with matches in at least three volumes, the six-letter
test gives 134 ambiguous and 29 unique results, all 29 agreeing.
This grouping was chosen after seeing the hits. The three Díaz volumes
are one work and the draft is an imperfect reference. The corpus
test alone would be weak evidence. The calendar comparison independently
of the month gives only day five even with both c positions missing,
and the longer Academy phrase in the [adjacent phrase test](#13-december-2026--adjacent-phrases-on-the-recto)
supports the division after *cinco*. These checks share the same
reviewed signs. I count the word on their combined evidence.

Use the three text files from the preceding section, the two Justiniano
extracts and the Academy text prepared above. The earlier draft comparison
at 119 words is reproducible at `23689398a`. Including *cinco* changes
the original-label exception count for accepted words from 21 to 22.
The reviewed count remains zero.

~~~sh
python day_context.py /tmp/acts1.txt /tmp/acts2.txt /tmp/pg56452.txt "$sample/64945.txt" "$sample/64946.txt" "$sample/64947.txt"
python calendar_check.py
python draft_fit.py
pdfimages -png -f 33 -l 34 mena.pdf /tmp/day
python - <<'PY'
from stem_scan import cv, peaks_for
front, back = [255 - cv.rotate(cv.imread(f"/tmp/day-{i:03}.png", 0),
                               cv.ROTATE_90_COUNTERCLOCKWISE) for i in (0, 1)]
for sigma in (0, .8, 1.2):
    def smooth(page):
        return cv.GaussianBlur(page, (0, 0), sigma) if sigma else page
    template = smooth(front)[650:689, 465:495]
    for page, top, bottom in ((front, 570, 1410), (back, 280, 840)):
        peaks = peaks_for(template, smooth(page)[top:bottom, 200:1020], 10)
        print(sigma, [(v, x+200, y+top) for v, x, y in peaks[:2]])
PY
~~~

## 13 December 2026 · Does the capacity sign resemble the c in cinco?

Position 190, the fifth sign of the vessel numeral, is closest to
position 65 in *cinco* among the twelve recto eights on all three
reproductions. The result favors testing *quince* alongside the
editorial *quinze*. Both require an explanation for the 3 at 191.

**What changes with the letter?** Set aside 137–277, *cinco* and
every *que*. Both face keys separately yield `??in?ae` at 186–192.
This removes the q evidence normally used to distinguish fifteen
from twenty. Allow either no omission or one omitted sign, with no
other edits or resegmentation, using the single cardinals in
`capacity_quantities.py`. No intact form fits. A c, s or z at 190
leaves only fifteen, a t leaves only twenty, and an a leaves no fit.
Every surviving reading sets aside 191. The earlier day test recovers
*cinco* without using 190 or the proposed c at 65.

**Shape comparison.** I used the [twenty-sign table and source
images](verso_collation/eight_forms.md) and added centers for the
bitonal recto and the disputed group. For each pair, average the
normalized correlation scores of `stem_scan.local` in both directions.
It uses five one-pixel offsets including the center and searches three
scales within each destination patch. Rank the other signs by this
symmetric score. Reverse rank asks where 190 falls among the neighbors
of 65. It need not agree with the rank of 65 among the neighbors of 190.

| Recto image | Crop sizes in pixels | Rank of 65 from 190 | Reverse rank | Score of 65 from 190 |
| --- | --- | --- | --- | --- |
| Exhibition catalogue | 16×18, 18×20, 20×22 | 1, 1, 1 | 4, 3, 3 | .6947, .7111, .7227 |
| OpenEdition | 16×18, 18×20, 20×22 | 1, 1, 1 | 2, 2, 2 | .8264, .8327, .8309 |
| Bitonal PDF | 24×28, 28×32, 32×36 | 1, 1, 1 | 7, 6, 5 | .5622, .5762, .5817 |

The a in *toneladas* at 198, on the same line, **also** ranks 65
first in eight of nine settings when 190 is left out. To measure how
strongly each query prefers 65, subtract the best score for any
ordinary recto 8 other than the query itself. This gives 190 eleven
competitors to 65 and each ordinary 8 ten. Shift each query center
by −2, 0 or +2 pixels on both axes, leaving references fixed. For each
image and crop size the smallest margin at 190 exceeds the largest
margin from the eleven controls. The narrowest separation is .0784
against .0726 on the largest bitonal crop. These are correlated
measurements of one manuscript. The candidate pair had already been
noticed in the earlier scan.

Two limitations matter for the letter assignment.

* On the bitonal plates the other proposed closed 8, at 575 in
  *causa*, ranks only 17th, 14th and 12th from 190 among twenty
  alternatives. Even 65 ranks 575 only 17th, 13th and 12th.
  Applying the existing two-pixel enclosure rule to 190 gives two
  enclosures at only one of eleven thresholds in the colour plate
  and none in OpenEdition. At 65 the counts are eight and four.
* The closest of the eleven t signs in accepted recto words is
  193 in *toneladas*, scoring .4445, .4530 and .4392. All fall below
  65. The t at 193 is itself contextual. An unseen homophone is
  possible and there is no securely keyed z for comparison.

I retain `tinyCross` as unknown. [Castillo's letter of 26 May, f. 134r](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2047.pdf#page=4)
supports the spelling *quinze* in the printed transcription. Neither
the spelling nor the graphic comparison resolves the extra sign.

Run here with OpenCV, NumPy, Pillow and the native images linked in
the twenty-sign comparison. Use the original PDFs and the publisher's
537 × 729 recto PNG.

~~~sh
pdfimages -f 60 -l 60 -j catalogue.pdf /tmp/cap
pdfimages -f 33 -l 34 -png mena.pdf /tmp/plates
python capacity_eights.py /tmp/cap-006.jpg img-1.png /tmp/plates-000.png /tmp/plates-001.png
~~~

## 13 December 2026 · Lexical test fixed before opening two new sources

I published the [protocol](lexical_protocol.md) in [d199f062c](https://github.com/minimumnz/cyphersolver/commit/d199f062c5b2d0795133a33a0d8824bcef00c036)
before downloading these lists. The four proposals and their word boundaries
were already known. The lists use all three splits of Spanish
[AnCora](https://github.com/UniversalDependencies/UD_Spanish-AnCora/tree/42b0cec031d661d411bb905cbaf3e508b0dfbf5b)
and [GSD](https://github.com/UniversalDependencies/UD_Spanish-GSD/tree/de16cd88598b302a9a5dab502e10d667458072f7).
The six downloaded files matched the Git blob IDs at those revisions.
After normalization there are 486,689 and 372,561 eligible tokens.

| Mask | AnCora | GSD | Pooled |
| --- | --- | --- | --- |
| `?inco` | cinco 241 | cinco 96 | cinco 337 |
| `?inco de` | cinco 10 | cinco 5 | cinco 15 |
| `?on` | 10 forms | 10 forms | 13 forms, including con 8,208 and son 1,143 |
| `?on harto` | none | none | none |
| `?oneladas` | toneladas 29 | toneladas 16 | toneladas 45 |
| `po?lo` | pollo 4 | pollo 9 | pollo 13 |

Only *cinco* and *toneladas* pass the specified lexical test. Neither
source resolves *con*. The sole completion *pollo* makes little sense
in the founding clause. These modern samples miss *pobló* altogether.

Pooled controls use only the 116 accepted words, omitting words shorter
than three letters from masking. Each masked position counts once per
eligible span. The initial rows are subsets.

| Search | Trials | Absent | Multiple | Unique correct | Unique wrong |
| --- | ---: | ---: | ---: | ---: | ---: |
| Single | 373 | 58 | 132 | 174 | 9 |
| Single initial | 70 | 7 | 44 | 18 | 1 |
| With next word | 316 | 204 | 21 | 85 | 6 |
| With next word, initial | 58 | 35 | 6 | 16 | 1 |

Both methods are fallible even restricting the unique answer to forms
in both sources. This stricter subset gives 168 correct and eight wrong
single answers, including 17 correct and one wrong initial. Both sources
give *Fernandes* at 593 for `?ernandes` in *Hernandes*. For adjacent
words the corresponding totals are 73 correct and two wrong, including
14 correct and no wrong initials. Both sources give *pelos de* for
`pe?os de` at 222 where the letter reads *pesos de*. The other error
is modern *caballo* for normalized *cauallo*. Trials share letters and
the sources share vocabulary. These counts do not estimate probabilities
for particular readings. All four proposals stay bracketed.

Download the three files named `es_ancora-ud-{train,dev,test}.conllu`
and the corresponding `es_gsd` files from the linked revisions into
one directory. From this target directory run the following to see
every normalized candidate and all errors for each source and their union.

~~~sh
python context_check.py
python lexical_control.py /path/to/directory
~~~

### Historical prose check of four disputed letters

[Protocol fixed before download](https://github.com/minimumnz/cyphersolver/commit/321ffb658).
The two groups contain 860,646 and 258,204 normalized tokens, respectively.
Counts include repeated material and indexes. A dash means no match.

| Mask | Las Casas | Cieza and Acosta |
|---|---|---|
| ?inco | cinco 287, hinco 3 | cinco 69 |
| ?inco de | cinco 3, hinco 1 | cinco 1 |
| en ?inco | cinco 9 | cinco 1 |
| ?on | aon 1, con 8256, don 86, non 95, pon 1, son 1352 | con 2672, don 47, jon 2, non 2, son 646 |
| ?on harto | con 21 | son 2 |
| ?oneladas | toneladas 1 | — |
| po?lo | poblo 19 | poblo 5 |
| que po?lo | — | — |

Only *en cinco* and *pobló* pass the shared unique criterion in their
respective tests. Source checks below use line numbers of the full files.

* At 62, accent stripping admits *hincó de rodillas* in
  [Las Casas II](https://www.gutenberg.org/ebooks/50351), line 2619.
  All ten *en cinco* hits concern quantities or durations, including
  the index entry in [Acosta II](https://www.gutenberg.org/ebooks/50430)
  at 7728. None establishes a day of the month.
* At 74, the groups disagree. Compare *son harto más limpios* in
  [Cieza](https://www.gutenberg.org/ebooks/25255) at 2642 and *son harto
  frecuentes* in [Acosta I](https://www.gutenberg.org/ebooks/70219) at
  6354. On inspection after scoring, Las Casas II at 1914 and
  [IV](https://www.gutenberg.org/ebooks/56283) at 9275 have *con harto
  trabajo*. That parallel depends on extending into another uncertain word.
* At 193, Las Casas II at 3368 has *de las toneladas*. This supplies
  neither a second group hit nor a number for Castillo's vessel.
* At 460, the historical result differs from modern *pollo*. Compare
  [Las Casas V](https://www.gutenberg.org/ebooks/53131) at 7117 where
  the subject follows *pobló*, and Acosta II at 5046 where the object
  follows. Three of the five second-group hits are index entries
  (7808, 7831, 8166). No match establishes the following name.

| Control | Trials | Pooled zero / multiple / right / wrong | Shared unique right / wrong | Shared unique initial right / wrong |
|---|---:|---|---|---|
| Single | 373 | 50 / 143 / 174 / 6 | 166 / 4 | 20 / 0 |
| Right neighbor | 316 | 154 / 31 / 127 / 4 | 79 / 1 | 15 / 1 |
| Left neighbor | 301 | 131 / 21 / 143 / 6 | 98 / 3 | 20 / 0 |

All three methods fail on accepted words. Shared single errors substitute
*trujillo, gobernador, caballo, hernandez* at 297, 356, 396, 593.
The first three recur with left context. Right context gives *los
quisiese* for *nos quisiese* at 126. Even the pooled right test changes
*setenta de* to *sesenta de* at 386. Keep all four readings probable.
Word boundaries and the remaining letters are assumed throughout.

~~~sh
sample=$(mktemp -d)
for id in 49298 50351 53171 56283 53131 25255 70219 50430
do
    curl -fsSL "https://www.gutenberg.org/cache/epub/$id/pg$id.txt" -o "$sample/$id.txt"
done
(cd "$sample" && sha256sum -c -) < historical.sha256
python historical_control.py "$sample"
~~~

In each pair row the script prints the masked word first, then its
neighbor. Under the left heading the neighbor precedes the masked word.

### Extending the freight comparison to Somoza I–XVII

After *toneladas* returned to probable, the accepted-word filter in
`freight_local.py` silently left 149 unknown in both runs. The
conditional run now reads the proposed initial directly and checks
for t and the shared sign at 149 and 193. The baseline still excludes
both. Rerunning I–IV reproduces the twelve and one near matches above.

Run the same download and extraction loop above with
`for i in $(seq -w 1 17); do` and pass `"$sample"/??.txt` to the script.
All seventeen volumes yield 71,961 ten-letter and 67,989 eleven-letter
pairs after pooling. Neither reviewed face gives an exact match.
Each gives 26 pairs with one disagreement. Assuming t reduces that to
five on each face. *Siete fasta* and *siete hasta* require i at 146.
*Pleito fasta*, *pleyto hasta* and *fleto hasta* require o at 150.
The last is a real shipping parallel, but [XIII, PDF p. 261,
article IV](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo13.pdf#page=261)
has the verb *se fleto* in testimony on transporting a prisoner to
Seville. It cannot supply a noun after Castillo's *traer por*.

Two more occurrences of *fletes hasta* represent the same question VII
about Rodrigo de Contreras transporting provisions on other people's
brigantines. Compare [XIII, p. 39](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo13.pdf#page=41)
and [XV, p. 173](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo15.pdf#page=175).
Here *hasta* introduces an estimate of 500 pesos, repeated in the
question put to witnesses. It supplies no independent price for Castillo.
On the latter page witness III uses singular *flete* for the rate per
measure and plural *fletes* for the estimated total. Witness I also
uses plural for the maize carried on one vessel.

A more direct check on grammatical number comes from [XIV, p. 52,
first petition](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo14.pdf#page=54).
Before the signature of Íñigo López, the same claim for expenses
between Nicaragua and Seville uses *salario e fletes* twice and then
*salario e flete y comida*. A single journey therefore cannot decide
whether 151 is a final s or begins the next word. These are checks of
the printed pages. OCR omissions, line breaks and repeated documents
limit the pair search. Keep both the blot and the boundary open.

### Which words surround signs 438–455 in regional prose?

A [royal order for Nicaragua, Somoza V, doc. CCCLXXXV, pp. 342–343](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=344)
dated 30 December 1537 has *pueblos que estan poblados de christianos*
at f. 18. This gives both disputed neighbors together. The order
addresses the governor and bishop ten years after Castillo wrote.
It cannot identify the towns in his letter. Royal formulas may recur.

I found this wording first, then checked how well the inner clause
selects it. For each face exclude 417–475 and all occurrences of
the proposed words at 431–456 from accepted training words.
Score **only** 438–455 against sequences of whole words totaling
18 normalized letters. No internal word breaks, preceding noun or
following abbreviation are scored. With the seventeen layout files
above run `python town_neighbors.py "$sample"/??.txt`. Join single
hyphens across line breaks between letters, normalize as in the cipher,
take runs of a–z and ignore punctuation within each PDF page.
Include headings and repeated passages.

| Training face | Inner mask | Exact out of 887,880 | One mismatch |
|---|---|---:|---:|
| Recto | `?ueestanpo?la?osde` | 1 | 1 |
| Verso | `?ueestan?o?la??sde` | 2 | 0 |

The sole recto match is [V, PDF p. 345](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=345).
The second verso match is [III, PDF p. 5](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo03.pdf#page=5).
There *ciudades y villas principales* takes feminine *pobladas*.
The printed successor breaks across lines as *chrsitia-* / *nos*.
The text layer inserts another hyphen before *nos*, so the program
reports only *chrsitia*. I checked both pages against the scans.

The only single erasure that adds an exact recto hit is 452, the
last sign on [v.5, Mena García p. 34 of the PDF](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=34).
The first transcription flags it as `?26`. In the upright 1100 × 1700
raster the final stroke rises toward the line above at the right margin.
If grouped as 26, it gives o from *harto* twice (81, 249), *quinientos*
(213) and *nos* (236). The verso training set has no such witness.
Leaving it unknown admits the feminine version on both faces.

This supports the proposed expansion of the ordinary writing at 456
and the noun at 431. The two mismatches in `suebios` at 431 and 435
remain. A lexical parallel cannot settle the strokes at 456.

### The landing date without a calendar list in Somoza I–XVII

[Alonso Maldonado to the Crown, 31 December 1545, Somoza XII,
doc. DCLXXVIII, pp. 460–463](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo12.pdf#page=462)
has *en çinco de março deste año* on [printed p. 462, f. 2](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo12.pdf#page=464).
I checked the printed line. This letter from Gracias a Dios concerns
orders given to Rogel eighteen years after Castillo's letter. It attests
the short date formula in a regional letter, without *días del mes*.
It cannot confirm the landing.

I found the example while searching these volumes and then measured
its uniqueness. Reuse the seventeen layout files from the freight test
and run `python date_prose.py "$sample"/??.txt`. As in day_context.py,
remove 37–96 and all *en*, *de*, *causa* and *cinco* from training on
each face. At each offset within a PDF page compare the normalized
letters after stripping everything outside a–z. Keep headings, running
text and cross-word matches. No date vocabulary or internal boundaries
enter the comparison. The proposed start and length are supplied.

The two masks from the initial transcription give zero hits over 16,940,883
fourteen-letter windows. In particular they require a at 65.
The reviewed recto gives `?n?in?odemar?o` and the verso
`?n?in?odema??o`. Both have exactly one hit, `encincodemarco`
on the page above. Neither mask supplies c at 62, 65 or 72.

* Through 68 there are 27 hits, including 23 *encincode* strings.
  Extending through 69 leaves *encincodem* and *antiniodem*.
  The latter comes from the name printed *antinio de mendoça*
  in [XI, p. 58](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo11.pdf#page=60).
  At 70 only the date remains.
* Starting with the full verso mask, erasing 61, 63 or 70 separately
  raises the count to 11, 3 or 2. No other single erasure adds a hit.
  The m at 69 has just one witness per face, in *tomamos* and *mui*.
  Dropping it alone preserves the result. Dropping both 69 and 70
  admits four July strings, two June strings and the name alongside
  the March string.

For a check on false completions use all 232 overlapping fourteen-letter
spans wholly inside accepted text on one face. Reveal the same offsets
as in the target mask and compare the full normalized string with the
draft. The program prints all unique disagreements.

| Given offsets | Absent | Multiple | Unique, agrees | Unique, disagrees |
|---|---:|---:|---:|---:|
| Verso | 112 | 70 | 30 | 20 |
| Recto | 120 | 57 | 38 | 17 |

For example both masks replace *en harto peligro* at 243 by
`onhartopeligro` across a boundary. Unique answers can be wrong even
with ten positions given. These overlapping controls include fragments
of words and use the draft as reference. Keep both date words probable.

### Price of passage without a list of numbers in Somoza I–XVII

A bid for seized goods at León on 9 July 1544 supplies the full
*quinientos e veinte pesos de oro* in [XVI, p. 266, third proclamation](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo16.pdf#page=268).
Six pages later, [Pedro de los Ríos, f. 274](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo16.pdf#page=274)
gives *quinientos e veinte e quinientos e treinta pesos* while
discussing his uncertain recollection of what Miguel Martín had
collected. These passages concern different transactions within a
single case. Neither records Castillo's fare. I inspected the printed
pages. The extracted text inserts *tava* inside the second passage
after the first *quinientos e*, losing one occurrence of 520.

I found these examples while searching the volumes, then tested how
well prose selects the number. Run `python price_prose.py` for the
masks or `python price_prose.py "$sample"/??.txt` with the seventeen
layout files described above. The script normalizes v/u and y/i,
rejoins words hyphenated across lines, and removes nonletters within
each page. It takes every string of 17 letters immediately before
*pesos*, even across word boundaries, without requiring a numeral.
The stricter currency search requires *pesos de oro* at the same
offset. For each face separately, withhold 137–277 from sign training.
The last row also removes all words with the same normalized spelling
as a word at 205–231. Unknown letters match anything.

| Training, signs 205–221 | Before pesos, two lowest distinct mismatch counts | Before pesos de oro |
| --- | --- | --- |
| Initial recto | 0, 1 | 0, 6 |
| Initial verso | 2, 3 | 2, 7 |
| Reviewed recto, either exclusion | 0, 1 | 0, 7 |
| Reviewed verso | 0, 1 | 0, 6 |
| Reviewed verso, price words removed | 0, 1 | 0, 5 |

All six choose the same unique string *quinientoseueinte* among
4,186 distinct strings in 5,701 windows. Requiring the longer currency
leaves 1,635 strings in 2,155 windows and only the León bid for the
winner. With the shorter currency the other exact example is
[XIII, p. 147, answer VIII](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo13.pdf#page=149).
Compare [XV, p. 220](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo15.pdf#page=222).
Both describe 907 pesos of low-grade gold sent with Rodrigo González.
The parallel uses *y* where XIII uses *e*, explaining the runner-up.
Counting these reports as independent testimony would overstate the
evidence. With lengths 16–18 and edit distance, only the same 520
string scores zero on the reviewed masks. The shorter *trinta*
costs three edits on the reviewed verso, two when removing price
words also removes the e at 491, the only verso witness for 217.

**The boundary at 202.** Extending to 20 letters before *pesos*
leaves no exact hit. The closest reviewed result begins with *sen*
from *bienes en*, two disagreements with *sor*. As a separate
word-level check, 319 tokens of *quinientos* have a predecessor and
*pesos* within the next six tokens on that page. Of 64 predecessors,
only *por* is three letters long and within one change of *sor*.
Both hits are *cada vno por quinientos pesos* in the same surety
record for Juan de Ampudia. Rodrigo del Castillo appears among the
witnesses to Ampudia's acceptance of office on [that page, XVII,
p. 310](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=312).
A per-person obligation differs from a charter price. This comparison
neither gives p for the sign at 202 nor rules out *son* in a different
construction. Keep *por* probable and retain the separate 530 in
Castillo's memorial.

### The two handwritten names and an editorial heading in Somoza I–XVII

The [printed body of Cereceda's letter, I, p. 463](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=470)
has *despues poblo Francisco Fernandez*. This puts the verb before
the name, as proposed at 460–475. The body of Castillo's
[26 May letter, I, p. 225](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=232)
puts *Francisco Hernandez* before *poblo*. On that page *muerte de
Francisco Hernández* appears in the editor's heading to XLVII.
Including this heading makes a search for a shared first name look
much more successful. I checked all three passages on the page images.

Run `python founder_frames.py "$sample"/??.txt` with the same seventeen
layout files. As in the price search, join line-end hyphens and take
alphabetic tokens after normalization, separately on each page. Use
only read words wholly on one face outside 417–498 and 582–606.
Separate tests use the initial recto transcription, the independent
verso labels and each reviewed face. Ignore the overwritten 465.
Neither cursive group at 466 or 592 contributes a letter.

**Same surname assumption.** Score each of the 8,947 distinct
nine-letter strings at both 467–475 and 593–601. Count disagreements
with known letters. Both recto tests favor *hernandes* alone at
cost one. The reviewed recto gives *hernandos* and *hernandes*.
The first form is absent from this extraction. At 474 the
[manuscript, PDF p. 34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=34)
has the double-barred stem with a looped foot, distinct from the hash
at 600. See [the separate vowel counts](NOTES.md#independent-word-types-for-the-two-founder-spellings).
Both verso tests tie *fernandes*, *hernandes* and *ternandes*.
One apparent *ternandes* is an extraction error in
[III, p. 476](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo03.pdf#page=478).
The print breaks *fer-* from *nandes*. The code retains the raw counts.

**Same intervening word assumption.** Allow the surname spellings to
differ. Take five letters at 460–464 or eight at 584–591 in whole
words, skip one token of any length, then take a nine-letter token.
This gives 33,080 and 41,884 passages respectively. For each of
1,290 tokens found in both skipped positions, add its lowest costs
on the two sides. The program prints a representative passage per
side for each winning token. Ties within a token use lexical order.
This exploratory comparison was designed after inspecting the hits.

| Training | All pages, lowest sum | Removing the heading of XLVII only |
| --- | --- | --- |
| Reviewed recto | Francisco 4 | Pedro 7 |
| Reviewed verso | Francisco 3 | Pedro 5 |
| Initial recto | Francisco 4 | goncalo and pedro 6 |
| Independent verso | Francisco 4 | Pedro 5 |

The revised verso alone selects Cereceda's phrase uniquely for the
first passage. The revised recto ties it with four other occurrences.
For the second passage every test selects the heading. Removing it
allows [*puerta de Pedro Fernandes*, XVII, p. 49](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=51)
to compete with *muerte de*. This is testimony about sitting at a
door. Requiring exact agreement with all known letters before each
skipped word leaves Francisco alone with the heading and **no shared
word** without it in all four tests. The other headings remain in
the sample. The test isolates one editorial contribution.

Keep *pobló*, the earlier surname and both handwritten expansions
provisional. The parallel supports the word order. It does not
supply an independent reading of the two abbreviations or change
the written vowel at 474.

### Article before the cape and the boundary of the landing date

[Diego de Herrera to the Crown, 22 May 1544, Somoza XI, pp. 22–24](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo11.pdf#page=25)
describes a sixty-day wait for passage at Santo Domingo. He and Rogel
chartered a caravel to Honduras. On p. 23 he writes *llegamos a puerto
de cavallos en diez y seis de março*. This combines the articleless
destination and short date construction proposed in Castillo's letter.
Herrera uses *el flete* for that crossing and *portes y fletes* later
on the same page for expenses more generally. The singular fits a
specific crossing but cannot decide Castillo's six signs.

The [later report of the audiencia, XII, p. 449](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo12.pdf#page=451)
places Herrera and Rogel's disembarkation on **15 March**. Both men
appear among the [signatories on 30 December 1545, p. 460](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo12.pdf#page=462).
Both accounts describe the immediate notice to Maldonado. Keep arrival
and disembarkation distinct and leave the one-day discrepancy open.
Neither account dates the officials' crossing in 1527.

For *a cabo de* itself compare [I, p. 19](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=26),
where the destination of a measured leg is *a cabo de Roas*. Several
other hits refer to elapsed time. Castillo himself writes *llegamos
al cabo de honduras* in the [26 May parallel, I, p. 225](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=232).
Can the l fit if we shorten the following place name or move the date?

Run `python landing_forms.py "$sample"/??.txt` on the seventeen layout
files. The exploratory test retains *en* followed by one to three
alphabetic tokens, *de* and a month spelling from calendar_check.py.
Only whitespace may separate tokens after line-end hyphen repair.
It retains headings and even nonnumeric expressions. The 654 hits
give 469 distinct unspaced normalized strings. No list of days is
used. The script also prints contexts for the cape and arrival formulas.

Withhold signs 1–96 and all instances of *en*, *de*, *causa*, *cabo*
and *Honduras*. Train on accepted words wholly on each face. Fill
45–73 with *a* or *al*, *cabo* or *cavo*, *de*, one of the four
[commission spellings](NOTES.md#cape-name-variants-in-salcedos-commission)
and a collected string. Require the total length only. Count one
disagreement for each conflict with an assigned letter.

| Training | Best of 182 with *a* | Best of 194 with *al* |
| --- | ---: | ---: |
| Initial recto | 3 | 7 |
| Initial verso | 2 | 7 |
| Reviewed recto | 1 | 5 |
| Reviewed verso | 1 | 6 |

In each column both b and v survive. The first selects *a cabo de
Honduras*, the second *al cabo de Onduras*. Both select *en cinco
de março* from [XII, p. 462](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo12.pdf#page=464).
Both reviewed masks object at 57, s for r. Requiring the two dark
crossings at 55 and 72 to agree adds one conflict to each minimum
because the proposed letters are d and ç. The same winners remain.

As a separate sensitivity test, leave those crossings independent
and charge one for a missing plaintext letter at any position.
On both reviewed masks *al cabo de Honduras* with 5 March costs
two by omitting the l. With *a* the lowest cost under exactly one
omission is three for 15 March, including the spelling in the
audiencia report. The extra letter assumption matters. Neither
reading improves on the one-conflict fit without omissions. The
date, first *Honduras* and freight spelling remain provisional.

### Does the last letter of the month constrain the next clause?

The new evidence for *con harto trabajo* comes from sign 73. Its
`tDouble` gives o without using the proposed month or even assuming
that a word ends there. This matters because a real rival for the next
15 letters begins inside *pasaron*.

Run `python hardship.py "$sample"/??.txt` on the seventeen Somoza
layout files above. Train separately on accepted words wholly on each
face after 96, excluding all *con* and *harto*. Keep single-witness
values. Drop nonletters within each PDF page after normalization and
try all 16,930,849 overlapping 15-letter windows for 74–88. No
internal spaces are given.

| Signs | Recto | Verso | Matches per mask |
|---|---|---|---:|
| Initial | `tonhartotra?ano` | `tonh?r?otr?bano` | 0 |
| Reviewed | `?onhartotra?a?o` | `?onhartotraba?o` | 9 |

* Stopping at 81 gives ten *ronharto*, nine *conharto* and two
  *sonharto* strings. Continuing to 88 gives four *ronhartotrabajo*
  and five *conhartotrabajo*. All four r examples come from
  *pasaron harto trabajo* in III, PDF pp. 297, 299, 301 and 303.
  The [first printed page, p. 295](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo03.pdf#page=297)
  even concerns hardship at sea.
* Require o at 73. Only *piçarro con harto trabajo* survives,
  [V, p. 284, answer XV](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=286).
  The o ends a surname. It supplies no independent date. The other
  c matches occur in IX, PDF p. 503, XI, PDF pp. 352 and 432, and
  [XIV, p. 349](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo14.pdf#page=351).
  The last printed page has *biuen con harto trabajo*. I checked
  the three linked pages against the scans.
* Spelling remains uncertain at 87. Across the volumes, whole
  seven-letter tokens matching `traba?o` include 389 *trabajo* and
  24 *trabaxo*. The neighboring phrase favors j in this edition.
  The earlier loop test distinguishes 87 from n without assigning j.

As a check, take all 209 overlapping sixteen-letter spans within
accepted text on one face. Use the first letter as optional context
for the remaining fifteen. Hide the same offsets as in each reviewed
mask. Count distinct completions of the fifteen letters, ignoring
variation in the context when it is withheld.

| Mask | Preceding letter given | Absent | Multiple | Unique agrees with draft | Unique disagrees |
|---|---|---:|---:|---:|---:|
| Recto | no | 128 | 34 | 35 | 12 |
| Recto | yes | 150 | 18 | 36 | 5 |
| Verso | no | 129 | 28 | 38 | 14 |
| Verso | yes | 151 | 14 | 38 | 6 |

Even with the preceding letter and the stronger verso pattern, the
span starting at 296 replaces *que es en* with *que es un* after
*Truxillo*. The extra letter was tested after observing the competing
matches. The samples overlap and include repeated testimony and OCR
errors. Both 74 and 87 are singletons in the reviewed transcription.
Keep *con* and *trabajo* probable.

### Freight ending and the opening of the next clause, 149–159

The regional pages supply all three possible divisions around 151
even when we require the ending *te* and the following *que*.
The crucial plural example is *mis partes asta que* in
[XIII, p. 200](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo13.pdf#page=202).
Here *partes* refers to the parties whose pay is in dispute.
The sequence *tesastaque* is genuine, but the passage says nothing
about charging freight.

Castillo’s own [memorial, I, p. 296](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=303)
prints *hasta que llegase Pedrarias*. This supplies temporal *hasta que*
in the document that also mentions [the singular flete, p. 293](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=300).
They occur three pages apart. The spelling of the printed memorial
cannot establish the spelling of the 1527 cipher.

Run `python freight_until.py "$sample"/??.txt` with the seventeen
Somoza layout files. Withhold 137–277, use only read words wholly on
one face and remove nonletters within each PDF page. Try all starting
positions, including overlapping matches. No word boundary is required.

| Span and assumption | Mask | Raw matches |
|---|---|---:|
| 149–158, recto | `?e?as?a?ue` | 146 |
| 149–158, verso | `?e?asta?ue` | 114 |
| Verso plus t at 149 from proposed *toneladas* | `te?asta?ue` | 18 |
| Also give q at 156 from *que* | `te?astaque` | 17 |
| 149–159, recto or verso alone | `?e?as?a?uet` or `?e?asta?uet` | 4 each |
| 149–160, either face | Add o at 160 | 0 |

Of the 17, fourteen give *te hasta que*, two *te fasta que* and
one *tes asta que*. Without q, the eighteenth comes from *siete
hasta nuestra venida* in [XVII, p. 442](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=444).
This is a real passage about the officials’ arrival in 1527. Its
match stops inside *nuestra*. The sign at 156 is a singleton.

The f and h totals include related evidence. Question XLI prints
*gente fasta que* in [VIII, p. 230](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo08.pdf#page=232).
A witness answering XLI on [p. 377](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo08.pdf#page=379)
uses *gente hasta que* in the same account of Contreras and his men.
The second f example is *parte fasta que* in [X, p. 128](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo10.pdf#page=130).

I checked all four hits through 159 on the printed pages.

* [VI, p. 432, XII](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo06.pdf#page=434)
  has *fuerte hasta que tenga*. This is the only one also matching t at 149.
* [IX, pp. 79–80](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo09.pdf#page=81)
  twice has *hasta que tenga la dicha hedad* within one administrative
  record, following *que* and *nombre* respectively.
* [XVII, p. 108](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=110)
  has *hasta que por su magestad*. The t belongs to the end of
  *Contreras* in the left margin. Discard this match.

Both faces independently supply *to* at 159–160. The three genuine
matches agree on h and q but fail at o. Extending left to 145 also
leaves zero verso matches through 158 whether 148 counts or not.
Even whole-word frequencies need checking. For example, one of six
OCR hits for *basta que* reads *hasta que* in print on
[XVI, p. 512](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo16.pdf#page=514).
Retain the tentative division. The sample establishes possible
endings without identifying the singleton at 151 or the blot at 148.

### The title after sin with Granada and poblados withheld

Two letters in the title depend on a single
word each. Withhold *Granada* at 492 and *poblados* at 446, the first
governor title at 356 and everything from the second *pueblos* at
533 onward. Use only accepted words entirely on one face. The
reviewed rows give `sin?o?rnador` from the recto and `s?n?o?rnad?r`
from the verso. Both leave the initial and the third letter of the
title open.

The [previous vocabulary test](verso_collation/README.md#the-governor-in-the-report-about-león-and-granada)
gave four equally close words for the weakened title alone. Here I
test the preceding word as well, without requiring a particular office
or a particular deletion. Run `python office_prose.py "$sample"/??.txt`
with the seventeen Somoza layout files. Join line-end hyphens within
each page. Search alphabetic tokens of eight to ten letters, first
alone and then following a three-letter word separated by whitespace.
Match the first word exactly at resolved positions. Score the second
by edit distance, allowing each unknown to match any one letter.
Normalize accents, y/i and v/u as in capacity_check.py. Keep b distinct.

| Reviewed evidence | Candidate forms | Occurrences | Minimum cost | Nearest forms |
|---|---:|---:|---:|---|
| Either face, title alone | 26,908 | 485,807 | 0 | goernador, gournador |
| Recto, after sin | 187 | 675 | 1 | gouernador |
| Verso, after s?n | 420 | 1,767 | 1 | gouernador |

The original labels predict t at 550 on both faces. They give the
same winner with the preceding word at cost two. Both hits concern
the possibility of a province without a governor.

* Diego López de Salcedo’s statement read at León on 15 April 1528
  gives *syn governador ny justiçia* while arguing for his return
  to Honduras. [I, document LXXVIII, pp. 313–314](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=320)
* Granada’s council wrote *estando syn gouernador la tierra* after
  the death of Pedrarias. Its letter of 21 November 1531 recommends
  Castañeda. [III, document CCIX, pp. 110–111](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo03.pdf#page=112)

These are parallels for the expression. Neither reports the situation
in León and Granada in Castillo’s dispatch. Both print the full vowel
and neither supplies b.

#### Which missing letter survives a check of the page?

The two exact forms in the title-only search suggest different omissions.
I compared every hit with the printed pages.

* Both *goernador* hits have a visible v in print. Compare *señor
  governador* in [II, p. 530, answer I](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo02.pdf#page=532)
  and *litigar con el dicho governador* near the foot of
  [V, p. 315](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=317).
  The competing *tovernador* admitted by the original labels also
  reads *governador* after *theniente de* on [X, PDF p. 42](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo10.pdf#page=42).
* All three *govrnador* hits lack the e in print. In addition to the
  [earlier example, V, p. 284, XIV](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=286),
  [V, p. 389, VI](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=391)
  prints *go-* at the line end and *vrnador* on the next line.
  The same answer also has the full title. On
  [XII, p. 312](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo12.pdf#page=314)
  the same page has *governador* and *pide el govrnador*.

The scans thus favor the missing **e** over a missing consonant among
these printed forms. The third sign at 552 still depends on *poblados*
for b. The shortened examples all have v there, and typesetting could
itself account for a missing vowel. Keep the literal *gobrnador* and
the probable expansion *gobernador* separate.

### Capacity across word boundaries, 184–201

Run `python capacity_prefix.py path/to/??.txt` with the seventeen Somoza
volumes numbered 01–17 from `pdftotext -layout`. The script learns each
face separately outside 137–277. It scans overlapping strings of letters
within each PDF page. These counts include false joins across columns.

All 22 matches to 186–192 (`q?in?ae`) give *quintae*. Compare *quinta e
otava* (X, p. 372) and *quinta esta* (XVI, p. 374). None has the required
preceding *de*. Try omitting each of the seven signs separately. Only
omitting 191 gives any hits from 184 through 194. Of 631 hits through
192 in that test, six survive the next two signs. Five give *de Quintero*
(two in XV, p. 284 and three index joins). The sixth is *de quinze por
manera* in a discussion of gold fineness (XV, p. 48). All fail the recto
n at 195. With verso alone the sole survivor through 196 is an index join
before Quintero, Pedro (IV, PDF p. 773).

Calero describes a fusta as *de quinze bancos* in
[VI, p. 78](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo06.pdf#page=80)
and *de quinze vancos* in
[VII, p. 49](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo07.pdf#page=51).
These are versions of one 1539 voyage account. Neither spelling fits
194, which gives o where both require a. Even allowing the end to fall
anywhere through 201, each phrase from 186 costs at least four edits
on recto and three on verso. *Quinze toneladas* costs one on each,
but still skips the visible a at 191. Leave the number unresolved.

### How the report about León and Granada begins, 517–531

Run `python informants.py path/to/??.txt` on the same seventeen volumes.
With 417–573 withheld, the two faces separately give `personaseomo?os`
and `per?onase?m??os`. Both allow *personas como los* by changing the e
at 525 to c, or *personas e como los* by supplying c after that e.

The closest parallel is [XI, PDF p. 303](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo11.pdf#page=303),
*supo dellos y de otras personas como los queria el dicho thesorero*.
The clause reports what someone learned from others. There *los* is
a pronoun, whereas Castillo's *los* would introduce *dichos pueblos*.
Salcedo uses the same construction in his [December 1526 Trujillo letter](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=197).
He describes how Rojas learned of the presence of Christians,
[*supo de los Indios como aquí havia Cristianos*](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=187).
The same paragraph retells this with *supo que* and no named source.

Two overlapping searches locate the alternatives. They count strings,
including comparisons and repeated testimony. They do not estimate odds.

* After *personas*, 44 hits have bare *como*. The only intervening
  conjunctions occur in instructions on assigning land (III, PDF p. 339,
  *y como lo hazen*) and an account of friendship (X, PDF p. 209,
  *e como tal amigo*).
* Within the preceding twelve tokens, search for a preterite plural or
  singular form listed in the script or *sabiendo* immediately followed
  by *de* or one of the listed contractions. Seven hits have bare *como*.
  The single *e como* hit (XIII, PDF p. 400) follows *supe de cierto
  como ...*. The second *como* starts *como difunto que hera*, after the
  report of death. No informant is introduced by *de cierto*.

These printed parallels favor *como* in context. They cannot establish
the shape at 525. Retain the literal e and the probable reading.

### Testing all occurrences of the two disputed e signs without word breaks

Run `python context_centres.py path/to/??.txt` with Somoza I–XVII as
above. Exclude all words containing either oHash or kinkTwo from key
training. Search overlapping windows of 7, 9, 11, 13 and 15 letters
centred on each occurrence, treating unknowns independently. Stop
before any word in ordinary handwriting. This excludes 468, 535 and
594. Of the other sixteen positions, 559 has no hits. At the longest
matching length eleven positions give only e and one (416) gives
2,570 e, one t and one c. The remaining three are precisely the
proposed exceptions, with an important failure at 182.

| Position | Longest matching window | Middle letter |
| --- | --- | --- |
| 182 | `nbar?od?q` | 9 g |
| 419 | `ciad?ni?ara?uaa` | 243 c |
| 525 | `rsonas?omolos` | 1 c |

At 419 all 7,749 eleven-letter matches already give c. Repeated
headings and formulas count each time. At 525 the sole long hit is
the witness in XI discussed above, so this reuses that evidence.
All seven nine-letter matches also give c.

At 182, 287 of 346 seven-letter hits give g and only 51 give c.
All nine survivors at nine letters read *sin enbargo de* or *syn
enbargo de* followed by *qualquier* or *qualesquier*. Checked on
the scans at PDF pages III 28, V 147, VII 347, XIV 83, 206, 207
and XV 6, 257, 357. Extending symmetrically to eleven loses every
match. Instead shift the nine-letter window one place left. This
retains the u of *un* at 177 and drops the q of the suspected quantity
at 186. All 20 matches to `unbar?od?` give c. This last adjustment
was made after inspecting the results. It explains why the legal
formula wins in the centred search. Neither search resolves the
graphic conflict with e. Retain all three probable readings.

### Can the town report supply a letter for the opening address?

Run `python caret_frames.py path/to/??.txt` on the seventeen Somoza
volumes prepared above. Withhold positions 1–44 and 575 onward.
Accepted words give `sa?era?????omo` at 22–35 and `de?amuertede` at
580–591. The sign called `caret` occurs only at 28 and 582.

All 59 occurrences of the second pattern give *de la muerte de*.
They count printed occurrences including repeated language. The
search removes nonletters within each PDF page. Applying the same
procedure to *sa?er a* followed by two, three or four letters and
*?omo* yields no hits at any length, even allowing the unknowns
to vary independently.

Drop *sa?er* and require separate tokens for *a* and *?omo*. Count
letters between them, ignoring punctuation and spaces. With one
through four letters there are respectively 2, 34, 34 and 26 hits.
None begins the intervening text with l. If the slash at 31 is a
separator, three groups remain at 28–30. If it stands for a letter,
four remain. None of the 26 four-letter strings ends in l either,
as required if 31 repeats the proposed initial l of *llegamos* at 36.
This last constraint depends on treating both slashes as letters
of equal value.

Five two-letter hits are *a V.M. como*. Checked against the printed
pages, these follow *relación* twice in [V, 206–207](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=206),
*dezir* in [V, 519](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo05.pdf#page=519)
and [XIV, 328](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo14.pdf#page=328),
and *escripto* in [XIV, 353](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo14.pdf#page=353).
The tempting three-letter *a S. Md. como* in
[XVII, 271](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=271)
follows *tenía deseo* in a report about Marchena.

On [Mena García, PDF p. 33](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
inspect x 659–792, y 571–610 on the upright 1100 × 1700 plate. A
short rising stroke and dot lie between the caret and descending
stroke. There is no secure way to align the two printed initials
to all the marks. An abbreviation can have a different length in
print and cipher. This comparison supports the article in context
but supplies no second l for the key. Keep both proposals bracketed.

### The arrival verb and province share one possible letter

Run `python -B loop_bridge.py "$sample"/??.txt` on Somoza I–XVII
using the PDF loop for `freight_local.py` above with
`for i in $(seq -w 1 17); do`. Compare [the earlier five-letter
model](loop_check.py). This test counts exact strings across spaces
and punctuation, within each extracted page, using the same letter
normalization as the capacity check.

Withhold every word containing either uprightTwoEyes or loopSlash.
Use only accepted words to assign the remaining signs. Positions
40, 423 and 510 have three known letters before and five after.
The other three sites (90, 315, 383) have adjacent gaps in these
windows. Keep the three left letters and vary the right length.
The offsets were chosen after exploring lengths one to six.

| Site | Three after | Four after | Five after |
| --- | --- | --- | --- |
| 40, ale?amosa | d 4, g 2, s/z/l 1 each | d 4, g 2, z 1 | g 1 |
| 423, ara?uaaun | g 775, j/i 1 each | g 96 | g 6 |
| 510, ode?ierta | c 186, seven others | c 184, s 6, u 3 | c 86, s 6, u 3 |

At every width the tall signs at 40 and 423 share only g. Including
the slashed form at 510 leaves no common letter. Even the shortest
pair gives g despite d being more frequent at 40 on its own.

The strongest apparent verb match is misleading. In [VIII, PDF
p. 66](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo08.pdf#page=66)
*lo alegamos a vuestra alteza* introduces a submission. The other
*alegamos* at [p. 4](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo08.pdf#page=4)
also concerns an assertion. Neither attests arrival. The d matches
at the intermediate width include *carta le damos* across spaces.

Of the six long matches at 423, [XIV, p. 231](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo14.pdf#page=231)
and [p. 234](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo14.pdf#page=234)
have *Nicaragua a vn* and name Francisco Fernandes. They belong to
related testimony. II, p. 419 has Diego Méndez instead. VII, p. 59
has *tomar agua a un*, XII, p. 464 has *Nicaragua aunque*, and
[XV, p. 197](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo15.pdf#page=197)
joins the running title to *a un pueblo*. None supplies *a unos*.

For controls use contiguous accepted letters directly, hiding only
the centre. Pair nonoverlapping windows with different surrounding
strings. Count an answer only if exactly one letter fits both.

| Right length | Same centre, correct / wrong / all | Different centres, spurious single answer / all |
| --- | --- | --- |
| 3 | 2170 / 22 / 3486 | 9284 / 39567 |
| 4 | 2135 / 0 / 3107 | 3562 / 35179 |
| 5 | 1544 / 2 / 2737 | 1457 / 31333 |

These controls assume known flanks and reuse positions across pairs.
They test completion conditional on grouping, and show the risk of
using that completion to choose the grouping itself. Keep g probable.
The vowel at 37 and the e at 419 remain separate issues. No word
status changes.

### The finding at Honduras without the revised sign at 331

Run `python finding.py "$sample"/??.txt` on the seventeen Somoza volumes
01–17 from `pdftotext -layout`, then separately on the eight Gutenberg
files with `python finding.py "$books"/*.txt` using the downloads checked
against [historical.sha256](historical.sha256). The regional run skips
I, PDF pp. 232–235 to remove the passage in Castillo's own 26 May account.
It retains other accounts and related material. Gutenberg headers and
footers are removed. Wraps at hyphens are joined within each PDF page.
The comparison folds accents, v/u and y/i, keeping b and h distinct.

Train on accepted words of one face at a time outside 321–345. Both
original masks give *que* after the seven signs, even before changing
circM to circThree on r.20.11. Search for words matching those signs
exactly and then allow one additional letter anywhere in the word.
No exact word occurs. The one-letter results are token counts.

| Labels and face | 329–335 | Somoza | Gutenberg |
| --- | --- | --- | --- |
| Original recto | ha?lmos | hallamos 28, hablamos 1 | hallamos 53, hablamos 28 |
| Original verso | h??lmos | same | same |
| Reviewed, either | hallmos | hallamos 28 | hallamos 53 |

Requiring whitespace followed by the word *que* leaves **hallamos**
alone for all three masks, once in Somoza and six times in Gutenberg.
The competing word is real. Check *nos hablamos el dicho* in
[X, p. 207](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo10.pdf#page=209).
In [XVII, p. 285](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=287)
the last line begins *Hallamos que en Cartagena* just after entering
the port. Four of the six other hits are in
[Las Casas V](https://www.gutenberg.org/ebooks/53131), including *hallamos
que habia* and *hallamos que habian* in one speech at file lines 4012
and 4014. Two are in [Acosta I](https://www.gutenberg.org/ebooks/70219).
The Las Casas examples require spelling changes beyond *que* to compare
with the reviewed *auia*. These are parallels for the construction.

As a check, use every adjacent pair of accepted words with at least four
letters in the first. Delete one letter in each distinct way in that
word. Repeat with the third remaining letter hidden, as in the original
recto. Each of the 266 deletions still counts once if hiding the third
letter collapses two trials. Count unique restorations of the normalized
word, including spelling differences as errors.

| Source | Third visible, alone correct / wrong | Visible before next word | Hidden alone | Hidden before next word |
| --- | --- | --- | --- | --- |
| Somoza | 95 / 0 | 161 / 1 | 27 / 0 | 106 / 4 |
| Gutenberg | 121 / 10 | 92 / 5 | 64 / 16 | 64 / 10 |

Other trials lack a match or have multiple answers. For instance,
Somoza gives *cargados al* for two deletions yielding `ar?ados al`
from *aribados al*. The next word reduces ambiguity but can produce a
false unique restoration. The search assumes the word boundaries and
cannot establish why the vowel is missing. Keep *hallamos* probable.

### Is the 3 at 191 the last digit of a two-digit group?

The earlier [spacing comparison](capacity_spacing.py) uses seven
consecutive lines. Here the controls are **all fifteen recto groups
labelled 13, 33 or 63**, plus every other isolated numeral 3 with a
preceding sign on the same line. The latter rule leaves nine controls
and excludes the line-initial 3 at r.5.1.

Run here with Python 3.10+, Pillow and Poppler. The last argument
requests a local panel with ticks at the measured edges at cutoff 160.

~~~sh
work=$(mktemp -d)
curl -fsSL 'https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf' -o "$work/catalogue.pdf"
pdfimages -f 60 -l 60 -j "$work/catalogue.pdf" "$work/embedded"
python final_three.py "$work/embedded-006.jpg" "$work/threes.png"
~~~

On the [colour recto, PDF p. 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60)
take ink strictly below each grayscale cutoff. Width includes both
outer ink columns. Gap is the longest run of blank columns inside
that width. Neither measure requires a split. The boxes are manual
and the same image underlies all four rows.

| Cutoff | Maximum two-digit width / disputed width | Maximum two-digit gap / disputed gap |
| --- | --- | --- |
| 130 | 34 / 35 | 3 / 5 |
| 150 | 35 / 36 | 1 / 4 |
| 160 | 36 / 36 | 1 / 4 |
| 175 | 36 / 36 | 1 / 3 |

The **33 at r.16.3** shows why width alone is insufficient.
At 160 it spans 36 pixels, as much as 190–191, yet has no empty
column. The two heads run together. The 63 at the beginning of
the disputed line spans 18 pixels with no empty column.

Next mark an approximate vertical division between bodies.
Subtract the rightmost ink coordinate on the left from that on
the right. At 160 this gives **23 pixels** for the target (359
minus 336), **7–13** for final digits (median 11), and **12–35**
for separate signs (median 19). Four separate signs reach or
exceed 23. Overhanging strokes complicate the division in 63.
Moving each division one pixel either way over all four cutoffs
gives a maximum of 14 for the final digits against 22–23 for the
target. One left shift empties the left box at r.17.6 at 130.
The script reports that case and keeps the original division there.

The gaps and right edges favor a separate 3. There is no secure 83
control and a unique composite remains possible. Keeping 191 gives
a written **a** on the current key. Reading *quinze* still requires
an emendation. No word status changes.

### Does the port clause imply a second landfall?

Positions 279–313 resume the voyage after the price and the risk to
the passengers. A [certified extract addressed to Pedrarias, Somoza I,
p. 54](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=61)
has *sereys aribados a castilla del oro*. This supports the single
**r** in a plural arrival at a destination. It gives no conjunction
for 278. In [Benito Dávila's questionnaire, III, p. 182, question IV](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo03.pdf#page=184)
the eight-letter port is *Caballos* in the frame *puerto de … que es
en el*. This gives a comparison of exactly the written length at 289–313.

Use the Somoza I–XVII PDF text layers in numerical order, retaining
headings, index entries and OCR errors. Join words hyphenated across
lines within a page. Take every eight- or nine-letter alphabetic token
immediately after *puerto de*. This gives 158 occurrences and 25 forms
after folding accents, v/u and y/i. The sample includes words that are
not names. Try each with *que es* or *ques*, whichever fills the 25
positions. This fixes the outer limits and the rest of the frame.
Count a conflict at each position whose unique value from accepted
words differs. A gap costs nothing.

Withhold every word touching 37–88 or 249–355, including both cape
names, the date, the port and the report of the governor's absence
through *el*. For separate faces exclude words spanning the leaf turn.

| Training signs | Truxillo | Trujillo | Caballos |
| --- | ---: | ---: | ---: |
| Original recto | 2 | 3 | 6 |
| Original verso | 1 | 1 | 3 |
| Original both | 0 | 1 | 3 |
| Reviewed recto | 0 | 1 | 4 |
| Reviewed verso | 0 | 0 | 4 |
| Reviewed both | 0 | 1 | 5 |

Together the reviewed signs give `aribadosalpuertodet??xilloqueesenel`.
The two unknowns in the name are 298 and 299. The **x** at 300 comes
only from *traxo* at 241. Withhold that word too and the two spellings
tie at zero, with every other form at least three conflicts away on the
combined reviewed evidence. Position 299 is a singleton. Its proposed
**u** depends on the name and cannot independently verify the similar
loop at 187 in the proposed tonnage.

The only *puerto de Truxillo* with **x** in this search comes from a
voyage from Callao in [XVII, p. 243](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=245).
It is Peruvian. The text following the port name matters for identifying
the place. [Diego de Herrera, 10 July 1545, XI, p. 459, f. 4v](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo11.pdf#page=461)
explicitly places Truxillo in the province of Cabo de Honduras.
[Castillo's own power to Ruano, XVII, p. 498, f. 125](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo17.pdf#page=500)
also links the town, port and cape. The English reading keeps the place
name *Cabo de Honduras* to allow this broader usage. The dated opening
and the later reference to the port can describe one arrival. The letter
gives no separate day for going ashore. The proposed 5 March remains
conjectural, with reception into office attested on 20 March.

From this directory with Python and Poppler, or reuse the numbered texts.

~~~sh
sample=$(mktemp -d)
for i in $(seq -w 1 17); do
  curl -fsSL "https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo$i.pdf" -o "$sample/$i.pdf" || exit 1
  pdftotext -layout "$sample/$i.pdf" "$sample/$i.txt" || exit 1
done
python port_clause.py "$sample"/??.txt
~~~

### Do the numerals fall into pairs?

Run `python digit_steps.py` here with Python 3.13. The input consists
of the digit-only labels in the reviewed transcription. Assign a letter
only when all its occurrences in words marked read agree. Each label
counts once. The 25 labels give an unexpected regularity among the
seven single digits.

| Difference of five in one digit | Same letter | Different letters |
|---|---|---|
| One-digit signs | 2/7 (b), 3/8 (a), 4/9 (u) | none |
| Two digits, units change | 64/69 (p) | 13/18 (r/s), 22/27 (b/h), 30/35 (u/p) |
| Two digits, tens change | 13/63 (r) | 14/64 (s/p) |

Compare the signs for b in *saber* (r.2.7) and *cabo* (r.3.9),
and u in *causa* (r.5.15) and *Truxillo* (r.18.8) on the
[colour plate](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60).
For the capacity at r.11.11, even if the value of 3 were withheld,
its partner 8 would suggest a. Both labels independently give a
in accepted words (15 and 14 occurrences respectively). This leaves
the extra a in the way of *quinze*. Omitting every word touching
137–231 and both occurrences of Honduras leaves the table unchanged.

The limits matter for the other passages. The final 68 of the first
proposed *Honduras* (r.4.1) has two possible partners. Changing the
tens digit gives 18 (s), while changing the units gives 63 (r).
The proposed s cannot be deduced from this pattern. No partner for
24 occurs in accepted words. In particular 24 and 64 differ by four
in the tens place. The pairing gives no reason to change the initial
of the proposed *por* at 202 or *pueblos* at 431.

**Exploratory control.** Compare labels of equal length differing at
exactly one digit, without carrying. For absolute differences 1 through
7 the numbers of agreements are 1/11, 1/10, 0/11, 1/6, 5/9, 0/4 and
0/1. No pair differs by 8 or 9. Among the 630 distinct arrangements
of aabbcuu on the seven single digits, six have three agreements at
difference five. Thirty have at least three at some difference.
Shuffling single and double label values separately 50,000 times
(seed 1527) gives five or more agreements 47 times at difference
five and 220 times at any one difference. The statistic is the count
of agreeing pairs. The comparison allows the choice of difference
within this family only. I noticed the pattern after inspecting the
key. The counts cannot establish the maker's procedure.

Four single digits (2, 7, 4 and 9) each have only one accepted witness.
Requiring two witnesses per label leaves just 2/5 agreements at
difference five. Using the original groups and requiring unanimity
leaves 3/7. The original 3, 8 and 9 all have conflicting readings.
This dependence on the shape review and isolated examples precludes
using the pairing alone to promote a reading.

### Replay with the common checker

From the repository root run both commands.

~~~sh
python targets/castillo1527/replay.py --check
python docs/_replay.py castillo1527 --check
~~~

The first checks the complete spans against the stored text and counts
the brackets. The second reads the same 142 editorial words, with 599
cipher positions. Each comparison starts at the coordinate of the
word's first sign, even for words crossing a manuscript line. The
generic report counts 122 exact matches, one i/y pair (*io* for *yo*)
and 19 marked differences. Seven exact matches still depend on
conjectures in the working key or reading (*alegamos, cinco, con,
toneladas, e, pobló, lo*). This leaves 116 accepted words including
*yo*. Exact matching alone cannot validate a key assignment.

The generic replay.tsv shows only signs aligned to letters within
each word. For example the marked row for *quinze* omits the internal
3 from its display. The comparison takes all seven signs as input,
including that 3. Consult decipherment.tsv and positions 186–192 in
word_alignment.tsv for the full span. As a negative control, removing
the brackets in memory from either *quinze* or the following freight
preposition *por* yields one silent difference for that word.

### The two initials in Granada and gobernador

The [separate graphic transcription](verso_collation/reader.tsv) calls
the signs at 492 and 550 `86`, and those at 373 and 588 `flat8+6`.
The [reader's notation](verso_collation/reader-notes.txt) describes
the latter as narrow with a wide cap. This distinction matters because
the original transcription used 86 throughout. Applying its usual t
to all four gives *Tranada* and *tobrnador* alongside *partido* and
*muerte*. The reviewed key gives g to the first pair.

Run from this directory with Pillow and Poppler. Use the [colour
catalogue, p. 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60),
the publisher's [recto](https://journals.openedition.org/caravelle/docannexe/image/672/img-1.png)
and [verso](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png)
and [Mena García, PDF pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33).

~~~sh
work=$(mktemp -d)
pdfimages -f 60 -l 60 -j catalogue.pdf "$work/color"
pdfimages -png -f 33 -l 34 mena.pdf "$work/scan"
python stacked_pairs.py "$work/color-006.jpg" img-1.png img-2.png \
    "$work/scan-000.png" "$work/scan-001.png"
~~~

The script checks all eleven original 86 locations. In each manual
box select the largest eight-connected ink component and find the
four-connected paper regions it encloses. Require the two largest
to have at least two pixels each. Call them stacked when the distance
between their centres of mass is greater vertically than horizontally.
The table reports all pocket areas on the one-bit plates. The shift
column repeats the test at all translations by up to two pixels each
way, including the original box. The last column uses the publisher's
images and the eleven contrast levels in [the earlier eight
comparison](verso_collation/eight_forms.md).

| Position | Reading | Areas in pixels | Stacked / 25 shifts | Stacked / 11 levels |
|---|---|---|---:|---:|
| 9 | presente? | 6 | 0 | 0 |
| 80 | harto | none | 0 | 0 |
| 137 | traer | 15 | 0 | 0 |
| 159 | tomamos | 20 | 0 | 0 |
| 220 | veinte | 33, 15, 4, 3 | 0 | 0 |
| 248 | harto | 13 | 5 | 1 |
| 297 | Truxillo | 22, 11 | 0 | 0 |
| 373 | partido | 4, 1 | 0 | 0 |
| 492 | Granada | 29, 24, 8 | 25 | 6 |
| 550 | gobernador? | 25, 15, 8 | 25 | 6 |
| 588 | muerte | 5 | 0 | 0 |

At the unshifted coordinates only 492 and 550 pass on the printed
sheets. Both also pass at the middle contrast level on the publisher's
verso. None of the seven colour recto examples passes at any level.
I selected the orientation test after seeing the extra pockets in
*veinte*. The shifted *harto* example shows the risk of picking up
neighbouring ink. Reproductions and shifts repeat the same handwriting.

This supports grouping the two proposed initials together. The letter
g still comes from the reading. The missing vowel of *gobernador*
remains unexplained. The first-line 36/86 dispute also remains open.
Dudout's [reading of 36](https://github.com/dbourdeau/cyphersolver/pull/1671#issuecomment-7578527332)
would give a label with no other occurrence here. The earlier digit
test found only two matches in six two-digit pairs, so the difference
of five in the tens digit cannot establish t.

### Is there room for a separate e in the second title?

The first title, *governador* at 356–365, has `hash 15` for **er**.
The second, at 550–558, gives `bar4low 15` for **br**. The
[separate verso copy](verso_collation/reader.tsv) also has only two
groups here, `4bar 15`. I checked for a third sign in the space
between them and for an unusually wide group on either side.

Extract [Mena García's plates, PDF pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
and use the [OpenEdition verso](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png).
Run here with Pillow and Poppler.

~~~sh
work=$(mktemp -d)
pdfimages -png -f 33 -l 34 mena.pdf "$work/scan"
python office_gap.py "$work/scan-000.png" "$work/scan-001.png" img-2.png
~~~

On the upright one-bit verso the last ink of the b is at x783.
The next mark begins at x793. **All nine columns 784–792 are blank**
from y626 through 659 before removing any specks. On the publisher's
verso at y251–269 the darkest pixel in columns 347–352 is 238 on
a 0–255 grayscale. The two flanking columns reach 188 and 162.
Both reproductions show a break.

For the width check use every reviewed 15 and its predecessor. Measure
each group in a manual box from its first through its last ink column,
retaining eight-connected components of at least ten pixels. These are
the accepted **er** examples ending in 15 and the proposed **br**,
in native pixels. A position names the second group.

| Position | Word | First width | Blank columns | Width of 15 | Total |
|---|---|---:|---:|---:|---:|
| 141 | traer | 40 | 5 | 20 | 65 |
| 272 | personas | 27 | 7 | 21 | 55 |
| 360 | governador | 37 | 13 | 18 | 68 |
| 513 | ciertas | 30 | 15 | 17 | 62 |
| 553 | gobernador? | 29 | 9 | 19 | 57 |
| 595 | Hernandes | 27 | 11 | 21 | 59 |

The b at 552 has the same width as the b of *poblados* at 448.
The proposed b at 85 is 27 pixels wide. The 19-pixel group at
553 falls within the other thirteen readings of 15 (11–21 pixels).
The independent reader calls 595 a 45. Removing it leaves the narrowest
accepted **er** at 55 pixels. Even putting the shorter 27-pixel b
directly against that pair would take 82 pixels without overlap.
The observed span is 57. Repeating at minimum component areas 1,
5, 15 and 20 leaves that span and its internal gap unchanged.

This comparison disfavors a third ordinary, separately written group.
It cannot exclude a compressed ligature, lost ink or a scribal omission.
The two scans reproduce the same manuscript. Keep *gobrnador* as the
mechanical result and *[?gobernador]* as the proposed reading.

### What if the mark after the founding verb is a letter?

At 460–464 both reviewed faces give `po?lo` independently of the
town passage. The break could give *por lo*. Counting the apparent
cancellation at 465 as an extra unknown also lets in *por los*.
I tested these alternatives with and without the three signs before
the verb. The proposed name and the earlier Cereceda match were known
before this exploratory test.

Run `python founder_split.py "$sample"/??.txt` with the seventeen
Somoza layout files from the [port test](#does-the-port-clause-imply-a-second-landfall).
Use the four masks from `founder_words.py`, excluding 417–498 and
592 onward. Keep every sequence of whole words on one page that
matches the known letters exactly, without internal word boundaries.
Ignore punctuation and join hyphenated line endings as in
`founder_frames.py`. The four lengths give 850,078, 786,765,
905,461 and 953,777 windows respectively. Skip one token of any
length for the handwriting at 466. Require the next token to have
nine letters. Count disagreements with observed letters at 467–475
only. The second surname does not enter the score.

| Positions included | Exact starts, reviewed recto / verso | With nine-letter continuation | Best cost, recto / verso |
|---|---:|---:|---:|
| 460–464 | 1,564 / 1,564 | 25 / 25 | 3 / 2 |
| 460–465 | 1,730 / 1,730 | 65 / 65 | 5 / 4 |
| 457–464 | 93 / 115 | 0 / 0 | no match |
| 457–465 | 97 / 120 | 5 / 7 | 6 / 5 |

For 460–464, *por lo* outnumbers *poblo* 1,440 to 121. After the
continuation check the best *por lo* costs 7 / 6, against 3 / 2 for
[Cereceda’s *poblo Francisco Fernandez*](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=470).
Omitting volume I removes that advantage. The best survivor is
[*por lo de Teçuatega*](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo04.pdf#page=511).
For 457–464 the reviewed recto gives 88 *que por lo* and five *que
poblo*. Three of the latter repeat the Cartago allegation in
[VII, PDF p. 11](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo07.pdf#page=11)
and [pp. 90–91](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo07.pdf#page=90).
The longer recto search at 457–465 gives only *que por los*. Its
best continuation concerns [judges appointed in a lawsuit](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo08.pdf#page=580).

The old recto and independent verso masks lose the l at 463.
For them 460–465 ties 460–464 at 3 / 2. Both admit *por don Martín
Fernández*. The two hits credit Martín Fernández de Navarrete in
the source notes for [I, PDF p. 83](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=83)
and [p. 116](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo01.pdf#page=116).
The original recto also admits other ties. Those credits illustrate
how a nine-letter surname can match by accident. No reviewed search
recovers the full clause with its opening *que* and the proposed
name. The shorter reading rests on one familiar parallel. Keep
*[?pobló]*, the handwritten name and first surname provisional.

### Does spacing place the freight boundary before or after 151?

The two possible breaks are **after 150** (*fleyte hasta*) and
**after 151** (*fleytes asta*). These labels assume the dark mark
at 148 contributes a letter. Dropping it gives the same two break
positions for *flete hasta* and *fletes asta*. The wider space follows
151 in both reproductions, but the same pattern occurs at both kinds
of boundary elsewhere on the page.

Use recto lines 7–10 around the passage and 13–16 after the disputed
capacity. Mark one centre per reviewed sign on the upright printed
plate, treating paired digits as one group. Map x coordinates linearly
between each line's outer centres on the colour scan. Interpolate y
between the ends of each line on each image. Between successive centres
measure the longest run of columns with no ink in a horizontal strip
centred at the mean y. This can include space inside a compound sign.

| Reproduction | Strip height | Grey levels below which a pixel counts as ink | Gap after 150 | Gap after 151 |
|---|---:|---|---:|---:|
| Print | 17, 23, 29 | 128 | 10, 10, 6 | 14, 14, 14 |
| Colour | 11, 15, 19 | 120 | 7, 7, 7 | 11, 11, 11 |
| Colour | 11, 15, 19 | 150 or 180 | 7, 7, 7 | 11, 10, 10 |

All lengths are pixels in the respective native images. At the middle
settings (23 rows on paper, 15 in colour with cutoff 150), the 82
internal gaps and 25 word breaks in accepted words both have median
seven pixels in each reproduction. Across all 82 × 25 comparisons,
the word break wins 49.9% in print and 52.2% in colour with ties
counted half. These figures vary with the strip. For example the
narrowest colour strip at cutoff 180 gives 65.0%.

For a closer comparison, take every same-line run of three signs in
accepted words with exactly one editorial break. Count the windows
where both scans agree about which gap is wider at the middle settings.

| Known break | Both wider first | Both wider second | Tie on either image or disagreement |
|---|---:|---:|---:|
| After first sign | 10 | 6 | 6 |
| After second sign | 4 | 6 | 10 |

Even requiring the second gap to win by three pixels or more on both
images gives two false leads among seven examples. At 165–167 the
wide gap falls inside *el* after *tomamos*. At 215–217 it falls inside
*veinte* after *e*. This threshold was chosen after seeing the target.
Centres are estimates, some controls overlap and the scans reproduce
one letter. Spacing alone does not locate the break. Keep both
freight words probable.

Run with Pillow and Poppler on the [Mena García print, PDF p. 33](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33)
and [colour catalogue, PDF p. 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60).
The optional last argument writes two comparison sheets with centre ticks.
Blocks 0, 1 and 2 denote all lines, lines 7–10 and lines 13–16.
The first output group uses centre distances alone.

~~~sh
work=$(mktemp -d)
pdfimages -f 33 -l 33 -png mena.pdf "$work/print"
pdfimages -f 60 -l 60 -j catalogue.pdf "$work/plate"
python freight_spacing.py "$work/print-000.png" "$work/plate-006.jpg" "$work/check"
~~~

### How closely can the two reported durations agree?

A year discrepancy matters here. [Clemente Guido Martínez, section 13](https://nicaraguaeduca.mined.gob.ni/wp-content/uploads/2023/04/No-11-Pedrarias-Davila-primer-gobernador-de-Nicaragua-1527-1530.pdf#page=116)
places Castillo’s departure on 8 September 1525 and his arrival in
1526. [Castillo’s memorial, f. 191](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2068.pdf#page=1)
gives 8 September **1526** for the departure. His
[commission and endorsements](https://sajurin.enriquebolanos.org/docs/AVB-CS-T17-DOCUMENTO%20838.pdf#page=13)
date the appointment to 28 April 1526, its registration in Seville
to 25 August and an advance to 16 September. The 1525 departure
predates the appointment. The March arrival year used below follows
from the reported order of events and the record at Trujillo.
The cipher date under test supplies a day and month only.

1. [Albítez](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2063.pdf#page=2)
   says Salcedo was there when he arrived, that he was detained for
   four months and that they left together. Allow detention to begin
   as early as [Salcedo’s landing on 26 October 1526](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2030.pdf#page=6).
   Starting later would increase the discrepancy.
2. [Salcedo’s report from Chequilta](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2031.pdf#page=1)
   recalls writing from Trujillo in January. By [26 February](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2031.pdf#page=5)
   he was inland. Try all 56 departures from 1 January to 25 February
   inclusive, allowing no time for the inland journey beyond a change
   of date.
3. In the working reading Castillo heard upon arrival that the
   governor had been gone two months. Allow arrival on any subsequent
   date through his appearance at Trujillo on 20 March 1527.

Run `python landing_intervals.py` here. For each departure, measure
the shortfall from four months after 26 October and the absolute
difference between arrival and two months after departure, both in
days. Take the larger discrepancy and minimize it over departures.
For example, with arrival on 5 March, a departure on 31 January
falls 26 days short of 26 February. Two months after departure is
31 March, also 26 days away. Moving the departure either way makes
one discrepancy larger.

For each face separately use words marked read wholly on that face,
excluding positions 37–96 and 343–350. With the reviewed sign labels,
the masks at 60–73 are `?n?in?odemar?o` and `?n?incodema??o`.
Score the entire clause with [the existing spellings](calendar_check.py)
and unit edit costs. Both faces must meet the stated limit. They share
the transcription and the same working decipherment.

| Edits allowed per face | Eligible arrivals | Smallest possible larger discrepancy | Arrival attaining it |
|---|---:|---:|---|
| 0 or 1 | 1 | 26 days | 5 March |
| 2 | 4 | 21 days | 15 March |
| 3 | 11 | 19 days | 20 March |
| No cipher constraint | 78 | 19 days | 19 or 20 March |

Even allowing detention to start [at anchorage on 24 October](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2030.pdf#page=2)
and treating months as thirty days reduces the 5 March bound only
to 24 days. These are sensitivity checks, with no assumed distribution
of reporting errors. No date in the window makes both durations exact.
The later dates improve the duration fit at a cost in cipher edits.
Keep *cinco* and *março* probable. The calculations cannot tell
which account is less accurate.

### Can the town passage predict the initial of the fare connector?

The earlier [two-letter test for sign 24](NOTES.md#the-preposition-before-the-price)
allowed each occurrence to choose its better letter when fitting the
pair. Here the choice of letters is fixed on one face before looking at
the score on the other. This tests whether *p* transfers between the
proposed *por* and *pueblos*. The test was designed with these proposals
already known.

Run the following here with NumPy and the
[regional sample](regional_trial.md#reproduce) or the corrected.txt
produced by review_sources.sh.

~~~sh
python pair_transfer.py
python pair_transfer.py "$sample/corrected.txt"
~~~

For every reviewed sign label present on both faces, exclude every word
containing it. Infer the surrounding letters from the remaining accepted
words. Run once with both faces supplying surrounding letters and again
with only the training face supplying them. Take five-letter windows
wholly on one face with just the target position masked. Omit sites
with no such windows. Neither the date nor any word break is supplied
to the scoring function.

For each site and candidate letter add the model log scores of the
windows. For a pair with site scores x and y use
`log((exp(x) + exp(y))/2)`. Thus a pair pays for retaining an alternative
even when only one letter fits. Sum across sites. On the training face
select the best single letter of 24 and best pair of 276 separately.
Report their score difference on the opposite face, pair minus single.
The overlapping windows make these descriptive scores. The comparison
does not estimate the probability of a copying error.

| Context key | Model | Recto pair | Gain on verso | Verso pair | Gain on recto |
|---|---|---|---:|---|---:|
| Both | Golden Age | p/s | 1.564 | q/s | −4.175 |
| Both | Regional | p/s | 6.388 | p/s | 19.374 |
| Training face | Golden Age | p/s | 2.337 | q/s | −3.256 |
| Training face | Regional | p/s | 5.217 | n/s | 11.410 |

For 24 the best single is always s. With separate keys, both recto
pairs prefer p at 431 on the verso. Going the other way, neither
verso pair even includes p. At 202 the five windows are `adas_`,
`das_o`, `as_or`, `s_orq` and `_orqu`. Among all letters the best
is p in both models. Restricted to the transferred pair the Golden
Age model picks s and the regional one picks n. The latter gains
5.983 units there despite producing *nor*. A score gain alone would
give a misleading impression of support for *por*.

Of 59 shared labels, 58 had usable sites and unique fits in both
directions with pooled context keys and 52 with separate keys.
With separate keys no label had the same winning pair and positive
gains in both directions in the Golden Age model. Only 26 did in
the regional model, with e/o. In particular, neither model recovers
a stable two-letter assignment for 24 under that test. Keep the
working s and the contextual exceptions bracketed.

### Which word breaks return por and pueblos?

I tried recovering the words on both sides of sign 24 together.
The price gives *por* in each of three samples when singletons are
included. The first town noun depends on what we allow at position
435. The test misses at least half the accepted s readings of 24
in every sample. I keep the exceptions conjectural.

From this directory set d to the output directory of review_sources.sh.
Apply the [two corrections checked against the printed pages](NOTES.md#2026-12-12--checking-the-printed-sources-behind-the-town-vocabulary)
to a temporary copy. The original corrected.txt already repairs some
*basta* readings, so its support for *hasta* depends on that choice.

~~~sh
town=$(mktemp)
sed 's/\bpuebio\b/pueblo/g' "$d/corrected.txt" > "$town"
python word_paths.py 1 "$d/corrected.txt"
for n in 1 2
do
    python word_paths.py "$n" "$town"
    python word_paths.py "$n" "$d/pg56452.txt"
    python word_paths.py "$n" "$d/acts1.txt" "$d/acts2.txt"
done
~~~

[word_paths.py](word_paths.py) excludes every word containing the
tested labels from the accepted words used to build the key. Remaining
unknowns can take any letter independently. Only clear writing and
editorial marks interrupt the stream. The procedure uses the existing
sign divisions and the editorial spans for training and checking.
It supplies no cipher word boundaries to the search.

Each run of a–z after the usual normalization counts as one word,
including fragments and editorial matter. A match scores the natural
log of its count divided by the original token total. The minimum
count is 1 or 2. A single unmatched position costs the same as a
word seen once and leaves an unknown unresolved. For each possible
word placement add the best scores before and after it, computed
by forward and backward passes. At each test position report the
two best distinct letters with a word, its start and the difference
from the best total. A tie for first receives no control credit.

| Sample, minimum 1 | Accepted s recovered with 24 hidden | 153 | 202 | 431 with 24 hidden | 431 with 24 and V hidden |
|---|---:|---|---|---|---|
| Somoza I–XXV with both repairs | 4/10 | hasta | por | pueb | pueblos |
| Gutenberg 56452 | 5/10 | hasta | por | que | pueblos |
| Justiniano I and II | 4/10 | hasta | por | que | puestos |

The first Somoza result at 431 before repairing *puebio* was that
exact OCR error, ahead of *que* by 8.06 log units. After repair the
fragment *pueb* leads by only 1.66. Excluding singletons gives *que*
in all three samples. With V hidden too, the last column stays the
same at both thresholds. In the first two samples *puertos* competes
at 435, trailing *pueblos* by 1.06 and 0.64 respectively. Hiding V
also removes evidence elsewhere in the letter. This experiment cannot
justify changing the sign to l.

At minimum 2 the Gutenberg result at 202 switches to the last letter
of *asi* starting at 200, just 0.03 ahead of *por*. At 153 the lead
for *hasta* is only 0.34, 0.06 and 0.13 respectively at minimum 1.
In the separate run withholding oHash and kinkTwo, all three samples
give *como* at 525 at both thresholds. At minimum 1 only Justiniano
returns *barco* at 179–183. The others give *barto* and *baru*.
These comparisons reuse the same manuscript and previously explored
texts. The scores describe the chosen vocabulary and segmentation
rule and do not measure confidence in the readings.

### Do adjacent word counts help with the fare and the towns?

Two leading matches in the previous test come from damaged OCR.
In [Somoza I, XIV, PDF p. 12](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2014.pdf#page=12)
the top line reads *harto riesgo*. Compare the h in *harto trabajo*
further down the same page. This removes the only *barto* in this
sample. In [XIX, PDF p. 3](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2019.pdf#page=3)
the phrase *pueble e pacifique* was extracted as *pueb1e e pacifique*.
Splitting at the digit put the fragment *pueb* into the vocabulary.
These repairs apply only to the temporary Somoza sample.

From the target directory use the same d as above.

~~~sh
fixed=$(mktemp)
sed -e 's/\bpuebio\b/pueblo/g' -e 's/\bbarto riesgo\b/harto riesgo/g' \
    -e 's/\bpueb1e\b/pueble/g' "$d/corrected.txt" > "$fixed"
for n in 1 2
do
    python word_pairs.py "$n" "$fixed"
    python word_pairs.py "$n" "$d/pg56452.txt"
    python word_pairs.py "$n" "$d/acts1.txt" "$d/acts2.txt"
done
~~~

[The paired search](word_pairs.py) uses the same masks and letter
controls as [the single-word search](word_paths.py). It scores
the first word by relative frequency. Each later word b following
a receives the log of

    (1 - w) count(b) / total + w count(a b) / count(a)

Pairs are consecutive tokens within a file, including across punctuation
and page breaks. The count threshold restricts eligible words. Counts
in the formula use all tokens. Single unmatched characters stay available
at frequency 1/total, with no pair bonus for unknowns or separators.
For each possible word placement keep the best prefix ending with
that word and the best suffix beginning with the next word. The two
passes must agree on the optimum. Report the strongest path for each
candidate letter as in the previous test.

| Position and signs hidden | Somoza I, I–XXV | Gutenberg 56452 | Justiniano I–II |
|---|---|---|---|
| 153, 24 | hasta | hasta | santa at w=.25, otherwise hasta |
| 202, 24 | por | por at minimum 1, asi at 2 | por |
| 431, 24 | que | que | que |
| 431, 24 and V | pueblos | pueblos | puertos |
| 182, oHash and kinkTwo | rio at 181 | baru at 179 | barco |
| 419, oHash and kinkTwo | nicaragua | para | uaras |
| 525, oHash and kinkTwo | como | como | como |

Each cell covers weights .25, .50 and .75 at both thresholds.
At minimum 1 before the two new repairs, Somoza gave *barto* and
*pueb* at all three weights. The changes to *rio* and *que* remove
two false leads without supplying a name for the vessel. The
Justiniano result for 431 with both signs hidden changes from
*puestos* in the single-word search to *puertos* here. The letter
speaks of settlements called León and Granada, so that result needs
a check against the actual context.

The tests recover just 3–5 of the 10 accepted s readings of 24,
2–7 of 8 controls for V, 7–9 of 9 for oHash and 4–5 of 6 for
kinkTwo. Even the consistent *como* at 525 needs c where the
accepted controls give e. These runs reuse the same texts and
manuscript. They leave the disputed words marked.

### Can the two other bullseyes decide between pueblos and puertos?

The fourth letter of the proposed *pueblos* at 431–437 is a
`bullseye`. Both accepted examples of this sign occur next to V,
in *aribados* at 282 and *sabiendo* at 502. Withholding words
containing V therefore removes all the evidence for b at 434.
*Puertos* needs r in that position, and *puestos* needs s.

Use the three samples and temporary repaired Somoza text from the
previous section. Run from the target directory.

~~~sh
python bullseye.py "$fixed"
python bullseye.py "$d/pg56452.txt"
python bullseye.py "$d/acts1.txt" "$d/acts2.txt"
variant=$(mktemp)
sed 's/\baribados\b/arribados/g' "$fixed" > "$variant"
python bullseye.py "$variant"
~~~

[The script](bullseye.py) splits the sign stream at marks and clear
writing. Each of the three occurrences lies in a separate block.
For each possible letter, take the best paired word score covering
that position, relative to the best unrestricted division of its
block. The unmatched single character is available to every letter.
Add these scores over two blocks to predict the third, or over all
three to check the effect of including the town. This assumes one
value for the three bullseyes. Other unknown positions remain free.
The scores use the earlier word pairs and omit transitions across
block boundaries. Each training mask drops whole words before
estimating sign values. No reading for 434 enters the training key.

With 24 and V hidden, the following are the winning letters with
the town excluded (output line `omit 434`). Each triplet gives the
results for weights .25, .50 and .75 in order.

| Sample | Minimum count 1 | Minimum count 2 |
| --- | --- | --- |
| Somoza I–XXV | b b b | l l l |
| Gutenberg 56452 | l l l | s s s |
| Justiniano I–II | r r l | r r l |
| Somoza with one spelling changed | l l l | l l l |

Only Somoza with singletons predicts b. It uses *aribados* and
*habiendo*, missing the initial s in *sabiendo*. The printed
[Somoza I, VII, p. 1](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2007.pdf#page=1)
has *sereys aribados a castilla del oro*. The second r in the
temporary variant is a deliberate change to the sole example.
The first three rows also give b only in Somoza with singletons
when hiding just the bullseye, or the bullseye and 24 together.

Including the town in the score with 24 and V hidden favors b
in 6/6 Somoza and 5/6 Gutenberg settings. Justiniano gives r in
6/6, but its supporting words at the two accepted positions are
*arados* and *arrendo*. These settings reuse the same three texts.
The Justiniano fit for *puertos* contradicts both accepted b readings.
Neither the individual word matches nor the joint scores establish
the p and l needed at 431 and 435. Keep *pueblos* probable.

### Does the passenger parallel fit with its possessive?

A witness reports instructions allowing a Spaniard who wished to
come on a ship sent to Jamaica to do so *por su flete*. See
[Somoza VI, p. 454, answer X](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo06.pdf#page=456).
[IV, p. 276, question XXVII](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo04.pdf#page=280)
uses the same expression for carrying animals. Both readings were
checked on the printed pages. Neither passage concerns Castillo.
A [1510 order, p. 235](https://www.gutenberg.org/cache/epub/56452/pg56452-images.html#Page_235)
uses both *sus fleytes* and *por el fleyte* for delays in port.
For the spelling variants, Isasi et al. list *fleyte*, *fleytes*,
*fleites* and *freite*, including the last two in a 1539 copy
of Bilbao material from 1515 ([Oihenart 20, p. 127](https://www.eusko-ikaskuntza.eus/PDFAnlt/literatura/20/20073201.pdf#page=55)).

Run `python freight_articles.py "$sample"/??.txt` with the 17 Somoza
layout files above. Within each page join hyphenated lines and
search letter runs for f followed by l or r, e, optional i or y,
te and optional s. Of 98 *flete* and 122 *fletes* tokens, the only
ones within two words after *por* are the two *por su flete* examples
and three *por el flete*. No bare *por flete* occurs in this extraction.
The search can miss OCR errors and page breaks.

[The same script](freight_articles.py) withholds 137–277 and fits
*traer por … que* to 137–158 using accepted words on each face
separately. Both give *traerpor?le??e?as* at the start. The l at
146 has three recto and two verso supports. The e at 147 has eight
on each face. With *su flete* those positions require u and f.
Allowing insertions, deletions and substitutions at unit cost, the
minimum costs on both faces are zero for the bare noun, two with
*su* or *el*, and three with *sus* or *los*. The minima hold with
and without the blot at 148. The search includes the four stems
*flete, fleyte, frete, freite*, matching singular or plural, and
*asta, hasta, fasta*. The passenger parallel supports the meaning
of the proposed noun. Its full wording does not fit, and both
*fleyte hasta* and *fleytes asta* still fit with the blot retained.
