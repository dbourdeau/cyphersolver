# Hautefort, fr. 15567 f. 161r, lines 1–14

[Right page of view 167](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item).
Source gallica.bnf.fr / Bibliothèque nationale de France. See also the
[opening](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/4890,700,1750,430/max/0/default.jpg)
and [lines 10–13](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/5140,2450,2440,750/max/0/default.jpg).

Brice Dudout's two November passes with Claude marked signs under glosses
with !. Here the glosses were visible. On aligning pass 2 to the image,
37 of 45 such positions keep their label. The other eight are revised.
Run `python f161r/check.py` from the target for every difference, including
those outside the glosses. It joins 1+z and z+o, allows for the crossed group
on line 7 and aligns three clear words at one boundary on line 8.
The 368 cipher groups exclude dividers, two deletions or blots and the
clear words. The earlier [blind reading](../f161/reading_en.md), its
measurement and [review](earlier-review.json) stand separately.

[Literal output](decryption.tsv) uses key_hand1_v3.json unchanged.
For *la derniere fois* see the [two other double-barred signs](../fois.md).

The [French](reading_fr.txt) has 96 unbracketed words in 100 minimum
cipher positions. The other 4 comprise 3 conjectures and one gap of
unknown length. Angle brackets mark clear script. See the [English](reading_en.txt).

## Why spare the Huguenots suspicion?

The earlier translation already had the negative advice. After *pour ne*
and a blot, line 11 now gives `m S2 H O n & 8 L` → *hairrien*.
Compare the rounded open arch S2 with descending S3 in *cas* above,
and the angular L with the n of *tant* just to its right. With those two
shape decisions the key supplies *haïr rien* directly. The continuation
is *tant que l’in|isition*. Expanding the shallow hook v at the start
of line 12 as *qui* gives *l’Inquisition*. See the [comparison of all thirty hooks](../hooks.md).
The writer attributes the argument to Lesdiguières.

The next clause starts literally *or si tant est*. A similar hook
before l can give *qu’il*. Read [*occasion*](../occasion.md) across lines 12–13 and *senble*
as *semble*. See [the division of *qu’en ce*](#the-start-of-line-10). The steep hook in
*Huguenotz* may represent final z as in *veuz* on line 3. The last s
on line 14 starts the word counted in [the continuation](../f161r-end/).
At the opening *duquel* refers back to Marquet, and the [crescent comparison](../crescents.md) supports f
across *chi|[C2]re*. The same comparison shows the bars in *derniere*,
*querele* and *le* before 15.

## The end of veuz

The [first](../f161/read1.txt) and [second](../f161/read2.txt) November passes have !b at 3.13, just after
a divider in those transcriptions. On [view 167, line 3](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/6200,1050,800,340/max/0/default.jpg)
I see only one dark hooked stroke after X. Compare the separate
upright after the third sign on line 2. I count the hook as 3.12.
The first eleven signs give *les auons ueu*. Adding b
would give *les avons veuf*. The [dark stroke](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/4850,1040,1900,540/max/0/default.jpg)
has a small loop at its foot, but its stem slopes down towards the right.
Compare the b four signs later at the beginning of *feniere*.

The comparison covers every b in the revised rows of 161r and all
three [steep hooks](../hooks.md) on this page. Measure the change in
the left edge of the ink between two strips 18 pixels apart, positive
to the right. At grey cutoffs 190, 195 and 200 the ten b examples
move **5 to 13 pixels left**. The disputed sign moves **9 pixels right**.
The endings in *Huguenotz* and *fauxbourz* move 11 pixels right.
At 165, 180 and 185 some light strokes break up. The script reports
missing measurements for 9.22 at 165 and for 22.5 at all three.
No measured sign changes direction. The comparison is retrospective.

In the [third volume of Henri IV’s letters](https://archive.org/details/recueildeslettre03henr)
a letter to Rennes has *nous les avons veus* (OCR line 28441).
This supports a plural participle. I print *veuz* following the
[plural convention](../plurals.md). The spelling with s is also
possible. The final sign at the page edge of line 2 still gives e in the
transcription, so *nous* remains conjectural.

Run `python f161r/veuz.py "$d"` here with the [hooks.py image folder](../hooks.md#reproduction),
Pillow, NumPy and OpenCV. The script writes veuz.png. In each 66-pixel
square on the half-size scan, take the ink component with over 50
pixels whose centre of mass is closest to the crop centre. Compare
the median leftmost column on occupied rows 18–26 and 36–44,
counting from zero. A blank strip gives no measurement.

## Two accounts of the same dispute

Compare [lines 3–4](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/4850,1040,1900,540/max/0/default.jpg)
and [the names](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/6250,900,2100,930/max/0/default.jpg)
with [fr. 15568 f. 208v](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item),
[lines 9–13](../f208v/lines.tsv). The other hand names Maugiron
and describes going to the *feniere* to settle the quarrel of Glandaige
and Gouvernet. Here the parties occur in reverse order. The letters
appear to describe the same meeting. The meaning or location of
*feniere* remains open.

- Line 3 gives `b Q L H Q O 8` against `bowl 8 L H Q O 8` on 208v.10.
  The last five labels match and Q and 8 both give e. In revising
  `!q 8 H q` to `Q L H Q`, compare the short crossbars of Q and the
  descending L in *rien*. The second hand's bowl gives f elsewhere
  in *fort* and *fere*.
- Line 4 gives *lauoinctement*. The [open arm of the thick X](../tall_j.md) supports p, as in
  the other hand's proposed *apoincter*. Line 5 has a crossbar on
  the e of Gouvernet. Read [17 as *sieur*](../sieur.md). Read [15 as *dit*](../dict_code.md#testing-15-in-the-first-hand).
- Line 7 has a crossed 17 followed by [20 for *nous*](#who-was-told).
  [Line 8](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/6540,1630,1700,750/max/0/default.jpg)
  interrupts `15 17 9 8` with clear *Je vous diray*, followed by a
  [double shaft with a returning foot](../hooked_ff.md) and *de la ...
  intelligence*. Compare the same intrusion after
  *Monsieur de* on [207v.5](../f207v/README.md)
  ([left page](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)).
  Neither the function of this phrase nor the missing name is secure.

## A report naming both men

[Laurent Dupuy to Gordes, 17 March 1574, lines 3–9](https://www.projetgordes.fr/displayLettres%5B1676%5D%5BlettresGordes%5D)
lists *Glandage, Gouvernett* together near Mirmande. The order agrees
with [208v.11–12](../f208v/lines.tsv) and reverses that on 161r.5.
The report concerns an earlier occasion. It does not describe the
dispute or identify the suspect on 161r.8. A [Châtillon obligation
of 1587, Drôme, CC 45, inventory p. 44](https://archives.ladrome.fr/media/d7ab242b-f3b8-47d7-b486-2663efe4822b.pdf#page=44)
names René de La Tour as seigneur de Gouvernet et La Charce. His
identification in the cipher remains tentative.

## The spelling Glandaige

The second hand gives *Glandaige* directly on [208v.11](../f208v/lines.tsv).
Two earlier letters to Gordes have *sieur de Glandaige* across a
line break. See [Barbier, 11 November 1573, lines 18–19](https://www.projetgordes.fr/displayLettres%5B1128%5D%5BlettresGordes%5D)
and [Urre, 19 March 1574, lines 13–14](https://www.projetgordes.fr/displayLettres%5B1694%5D%5BlettresGordes%5D).
These support the proposed g in *glandai[g]e* on 161r.5.

Hugues de Lhère is a possible identification. Barbier’s lines 4–8
place Glandaige at Die and discuss reducing his company to a hundred
men. A [letter from Die, 11 February 1574, lines 46–50 and 79](https://www.projetgordes.fr/displayLettres%5B1478%5D%5BlettresGordes%5D)
recalls the same figure in connection with the previous November.
It is signed *glandage*. The editors supply Hugues’s name.
Grenoble catalogues a signed document from Die under [Hugues de
Guiffroy de Lhère, November 1582](https://ccfr.bnf.fr/portailccfr/ark%3A/16871/004D57B11460)
and an earlier one under [Claude de Lhère, June 1570](https://ccfr.bnf.fr/portailccfr/ark%3A/16871/004D57B11461).
Both bear the title. Neither cipher supplies a first name.

## The spelling at the meeting

I read *feniere* on 161r.3. The [unchanged first-hand key](../key_hand1_v3.json)
gives all seven letters directly. The English retains *fenière* because
[the regional usage](../f208v/README.md) allows both a hayloft and a
place name. The initial on 208v is a different sign, now [read as f](../bowl.md).
The parallel supports the spelling but the two accounts concern the
same dispute.

The [November pass](../f161/read2.txt) flagged all seven signs and
had q, 8 and q where the current transcription has Q, L and Q at
3.17, 3.18 and 3.20. I checked all
Q, q, L and 8 signs on lines 1–3 apart from 2.27 against the dark
page edge. The interlinear writing was visible during this review.

With the half-size view 167 downloaded as below, run
`python f161r/feniere.py /tmp/167.jpg` from the target directory.
[The script](feniere.py) checks both literal sequences and measures
ink at grey cutoffs 170, 180 and 190, moving each hand-picked centre
up to two pixels in both axes.

* For Q and q, count dark pixels across a 31-pixel strip in each row
  22–34 pixels below the centre and take the largest count. The two
  plain q signs have 6–8. The four other Q signs have 18–31.
  At 3.17 the range is 23–31 and at 3.20 it is 15–24. Both have a bar.
* At 3.18 the loop closes to the left of the rising stroke. Compare
  the loop on the right in the last sign of the word at 3.22.
  In rows 7–20 below centre, the leftmost ink reaches the left edge
  of a 50-pixel strip in all 75 settings at 3.18. The eight examples
  of 8 reach at most 20 pixels left. Extending the search from 25 to
  32 pixels left gives 25–30 at 3.18, but five examples of 8 now
  admit ink at the new edge in some settings. The measurement depends
  on the crop. The visible direction of the loop and the matching L
  on 208v are important here.

## Does a tall diamond give g?

On 161r.5 *glandaiie* has H ^ Q where 208v.11 has H ^! 8.
The [second hand](../f207-209/SIGN-MAP.tsv) distinguishes a diamond
with a rising stroke. Try that distinction here without changing the key.
Using Python with Pillow, download the half-size views and run

```sh
for v in 165 167
do
  curl -fL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f$v/full/pct:50/0/default.jpg" -o "/tmp/$v.jpg"
done
python f161r/stems.py /tmp/165.jpg /tmp/167.jpg
```

For all 15 diamonds on 158v and 161r the script takes a 49 × 88 pixel
tile at a manually chosen centre. It measures the height of the largest
eight-connected ink component touching the central 21 × 21 square.
The cutoffs are 25%, 35% and 45% of the local range below the brightest pixel.

| Line and group | Heights in pixels | Literal | Possible reading |
|---|---|---|---|
| 158v.5.27 | 82 / 80 / 67 | charie | charge |
| 161r.5.26 | 77 / 76 / 72 | glandaiie | Glandaige |
| 161r.24.21 | 76 / 41 / 32 | carmaiinole | Carmaignole |

The other twelve stay at or below 37 pixels. Compare *charge* on
158v.4. The third staff disappears at the darkest cutoff. Centres and
thresholds were chosen after reading the text, so this illustrates
the proposed distinction and cannot independently validate the names.

## Comparing the same words in both hands

I read *charge* on 158v.5 and *Glandaige* on 161r.5. In each case
changing only the tall diamond from i to g reproduces the entire word
in the other hand. The [charge on 207v.11](../f207v/lines.tsv) has
`z m G O ^! Q`. On 158v.5 the sequence is `z m 4 n ^ Q`. The writer
has just used *chargé* on line 4, with + for g. For *Glandaige*, compare
the two accounts of the dispute with Gouvernet above. The second key
already gives g for ^! in both words.

The ink sometimes breaks between the stem and the diamond. For example
the connected height for *charge* on 207v is only 30 / 17 / 19.
[This comparison](../rising.py) counts rows containing ink 16–36 pixels
above each centre, from one pixel left to 21 pixels right. It uses the
same three contrast settings as stems.py. In the sample from arches.py
plus the two parallel words, all 30 ordinary second-hand diamonds give
at most 8 rows and all eight ^! give at least 10 at each setting.

Of the 15 first-hand ^ signs here and nine [short diamonds](../diamonds.md),
only *charge* and *Glandaige* have all 21 rows occupied at every setting.
Both parallels in the second hand also give 21 / 21 / 21. Inspect the
tiles too. Ink from above enters the windows at *hier* and *Moyrenc*,
where the diamond itself stays short. *Carmaignole* gives 21 / 18 / 3
and is inconclusive by this test alone. These windows were chosen after inspection.
The comparison supports these individual readings and leaves both
original keys and literal outputs unchanged.

Run from the target with Pillow and a directory of half-scale views.
The output includes rising.png with all 62 labelled tiles.

```sh
mkdir -p /tmp/hautefort-strokes
for v in 165 166 167 215 216 217
do
  code=btv1b90639282
  if [ "$v" -gt 200 ]; then code=btv1b9063927n; fi
  curl -fL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/$code/f$v/full/pct:50/0/default.jpg" -o "/tmp/hautefort-strokes/$v.jpg"
done
python rising.py /tmp/hautefort-strokes
```

## The upright in Carmaignole

Read *de Carmaignole* on [161r.24](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/6860,4840,500,380/max/0/default.jpg).
The thin upright rises from the top of the diamond between H and L.
The descender from the previous line ends separately to its right.
The proposed replay now gives `carmai[g]nole`. Compare the spelling
*Carmagnol* on [Laficte’s letter three days earlier](../middle-leaves.md#captain-hercule-and-the-officer-at-carmagnola).

Run `python upright.py /tmp/hautefort-strokes` on the six views above.
Use the same 62 tiles as rising.py. Add the similar sequence H ^ f
on 207r.24.7–9 in the proposed *acompaigné*. There the descending
stroke above the diamond stops short of it.

For each 49 × 88 tile find the darkest cutoff at which a path of
ink pixels joins the central 21 × 21 square to the row 36 pixels
above centre. Allow contact at edges and corners. Express the cutoff
as a fraction of the way from the brightest pixel to the darkest.
A larger value means the path survives a darker cutoff.

| Sample | Count | Fraction at 36 pixels |
|---|---:|---:|
| Second hand, ordinary ^ including 207r.24.8 | 31 | at most .152 |
| Second hand, ^! read as g | 8 | .173–.936 |
| First hand, *charge* and *Glandaige* | 2 | .508 and .498 |
| First hand, *Carmaignole* | 1 | .340 |
| Remaining first-hand diamonds in this sample | 21 | at most .137 |

At 30 and 42 pixels the value for *Carmaignole* stays .340. Moving
the crop by three pixels either way on each axis gives .340–.349 at
36 pixels, even with edge contact alone. The nearby *acompaigné*
comparison gives .077 and remains conjectural. This is a comparison
of selected signs after reading the passages. It does not establish
a universal cutoff or alter the frozen key. The earlier review of
[lines 15–26](../f161r-end/earlier-review.json) predates this reading.

## A spelled-out counterpart of code 33

On [f. 161r, line 12, right](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
the first hand writes *tant est* letter by letter before the hook and
barred loop transcribed `v W`. Compare [f. 208r, line 12, right](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
in the second hand. The same two signs follow 33 there.

| Page | Left | Middle | Right |
|---|---|---|---|
| 161r | q 4 L K | 8 S q / | v W |
| 208r | K G f q | 33 | v W |

Each hand's frozen key gives *tant* on the left. The first gives
*est* for the middle, starting at sign 17 including the earlier
divider in the count. The divider after the t separates the hook.
The second has 33 at sign 24. The comparison does not require
expanding the hook as *qui*. It supports the existing reading of
33 and predicts the different endings of *est-é* and *est-oit* on
[207r.13](../f207r/lines.tsv) and [207v.19](../f207v/lines.tsv).
Those readings were already known when the comparison was made.

Run `python targets/hautefort1584/code_context.py` from the root.
Across fourteen sign tables, ignore slash dividers and retain page
boundaries. For every grouped two-digit number with four preceding
single-letter decodes and two following signs, look for the same
four letters and two sign labels in the opposite hand. Allow one
through eight intervening single-letter signs. Use no editorial
French. Only two matches result. The other is a warning about word
boundaries. [209v.2](../f209v/lines.tsv) has *pour* 20 `8 S` in
*pour nous estre*. [158r.2](../f158r/lines.tsv) has *pour* `z 8 S`
in *pour ceste*. Replacing 20 by c would contradict its other uses.
The comparison supplies candidate values, with the surrounding
syntax and other occurrences needed to check them.

### Two unresolved groups

* The first hand has 13 twice before *compaignie* and *[dit]e
  compagnie* on [158r.22 and 24](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item).
  The second has it once before *amitié* on [209v.4](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f218.item).
  The existing conjectures *sa* and *bonne* cannot both be a single
  invariant expansion. *Nostre* fits all three noun phrases
  grammatically, but would change whose company the writer means.
  The [three-context test](../thirteen.md) adds *vostre* as a possibility. Leave 13 open.
* The two adjacent small z shapes on [207r.5](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item)
  at signs 26–27 occur together only here in these tables. The
  [second hand's inventory](../f207-209/GLYPHS-hand2.md) allows a
  z shape as the second digit of 12. Grouping both as 22 would
  permit a conjecture like *qu’ilz y [ont] portées*, but neither
  the grouping nor the tense is independently established. The
  program counts the existing labels and retains both signs.

## Who was told?

After the crossed group on [line 7](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item),
both November passes have `z o`. Taken separately these give *co*, which
the previous draft changed to *ce*. The long lower stroke of the 2 and
the detached, slanting oval also appear in the four other first-hand
examples of 20. Compare *que nous aultres* (158r.16), *nous* at the
start of 158v.6, *que nous avons* (160r.17) and *plus nous tient*
(161v.10). The space between the two marks is normal for this group.

Reading one group here gives `iusquesa{del}nousdire` with the existing
key. Lesdiguières went so far as to tell **us** of the suspicion. That
fits *les avons veuz* earlier in the account. The subject pronoun there
is still conjectural. This comparison was made with the text in view.

Run `python f161r/twenty.py /tmp/hautefort-occasion` from the target
with Pillow and curl. The script checks both hands and writes
`twenty.png` in that folder. The first tile is the proposed join, then
four examples from the same hand and five from the second hand.
The last tile shows the only remaining separate first-hand o at 161v.9.4.
It follows a barred loop rather than a 2. Keep *[?leur]* there.

## The start of line 10

The [earlier reading](../f161/reading_en.md) already gives *qu’en ce cas*.
I had bracketed *qu’en* in the new edition. Both November passes
agree on the first five signs of [line 10](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/4920,2380,1280,420/max/0/default.jpg).
Together with the last two of line 9 they give `3 4 | S B L z 8`,
or *pas qu’en ce* under the unchanged key. The e is part of B = que.
Compare B L at [158v.10.3–4](../f158v/lines.tsv) in *que nous*
and L z 8 at 161r.9.13–15 in *inteligence*. The two comparisons
overlap at L. The first disagreement between the passes on line 10
is the next sign, the initial of *cas*. Run `python f161r/check.py`
to verify the two matches and the word division.

At the end of [line 7](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/7350,1750,940,450/max/0/default.jpg)
the page edge obscures the sign after B W. The [second pass](../f161/read2.txt)
calls it U, a label for a clipped sign in [the reconciliation](../f161/read_final.txt).
The key file gives U the value o. Compare B W 5 L in *que l’on*
at [15.11–14](../f161r-end/lines.tsv). This supports the phrase,
but the obscured sign cannot be securely identified as 5. Keep *l’on*
bracketed here.
