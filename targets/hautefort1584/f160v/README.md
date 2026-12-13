# A possible reference to Revol in Hautefort’s report on Savoy

[Manuscript, left page](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item) ·
[Signs and French by line](lines.tsv) · [Frozen-key output](decryption.tsv) ·
[French](reading_fr.txt) · [English](reading_en.txt)

Hautefort to Villeroy, Grenoble, 16 March 1584. BnF Français 15567,
f. 160v, lines 1–15. Source gallica.bnf.fr / Bibliothèque nationale
de France. The passage continues the [end of the recto](../f160r/reading_fr.txt)
and leads into the [inquiries about Espiart’s papers](../f160v-end/reading_fr.txt).

A man waiting for an answer from the duke of Savoy reportedly writes of
his discontent at court and hopes of an early return. There is an
apparent warning to people who held posts under His Highness. The
writer then names a possible source of further information. Which man
is the subject of each clause remains uncertain. Servain and Chastillon
both appear on the preceding page.

## The name at the end of line 14

In the [enlargement](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/1030,3670,3100,280/max/0/default.jpg),
look just after 15 and the point, up to the oblique divider.

| Group | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Earlier pass 2 | 9 | D | O | q | X | P | W |
| Revised | 9 | 8 | O | Q | X | P | W |
| Frozen values | d | e | r | e | u | o | l |

The earlier pass would give *dmrtuol*. At 2 the downstroke crosses
the curved head like the 8 just after X in *frequente*. At 4 a short
transverse stroke cuts the descender. Compare the barred Q after O in the *-re-*
sequence in *frequente*, and the adjacent plain q and barred Q at the
end of that word. The earlier reader marked all seven groups as lying
under glosses. The first pass omitted the entire name. The seven sign
values already occur elsewhere on this page. This comparison depends
on reading the shapes correctly.

With period u for v, *de Reuol* suggests **de Revol**. An independent
reason to test this name is [“Neither Politique nor Patriot?”, notes 18
and 37](https://www.cambridge.org/core/journals/historical-journal/article/abs/neither-politique-nor-patriot-henri-duc-de-montmorency-and-philip-ii-15821589/02E1FC392775414BB949CC93A38E2725).
The author identifies Revol as French ambassador in Turin and cites
his letter to Villeroy of 21 January 1584 and Villeroy’s letter to Revol of 18 February, BnF fr. 16911, ff. 106 and 144.
I have not seen those two letters. The [Épitaphier du vieux Paris,
no. 2059, note 2](https://upload.wikimedia.org/wikipedia/commons/b/bd/%C3%89pitaphier_du_vieux_Paris_-_Tome_V_Fascicule_1_%28IA_epitaphierduvieu00raun%29.pdf#page=82)
also places Louis Revol on a royal mission to Turin and Saluces in
1580. A [review of his correspondence](https://www.persee.fr/doc/bec_0373-6237_2005_num_163_1_463620_t12_0315_0000_2)
dates his use of the particle *de* to 1590. The reading here is someone
else’s wording, with an uncertain title and two revised sign readings.
I leave the identification conjectural.

## Line 14 at native resolution

Run `python targets/hautefort1584/f160v/revol.py "$d"` after curls.py.
In revol.png, compare the curved stem at 14.3 with 11.12 and the single
central leg beneath the long top at 14.6 with 8.7. The faint stroke on
the left at 14.6 runs into the writing above. The two P examples have
legs at opposite ends. Of the four readings from b or 6 and T or P,
only *frequente* occurs in the project French lexicon.

Both 14.8 and 14.17 have a stroke crossing the head. For the next
disputed sign, 14.19, compare all four q/Q tails on this line. In an
88-pixel strip 39–84 pixels below each marked centre, the largest
number of dark pixels in one row at grey levels below 170 is 58, 14,
52 and 34 in order. The last bar is weaker but still separates from
the plain tail at 14.10 at thresholds 150 and 190 too. These are
manually placed windows on one line. I now read *frequente* and the
spelling *Revol* with the unchanged key. The title and the proposed
identification with Louis Revol remain open.

## Which end curls inward?

The previous edition transcribed 29 signs as D and seven as S. In the
[manuscript](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/950,720,3300,3400/1500,/0/default.jpg),
look at the return of the pen at each end of the curve. A long upper
return can form a loop or almost touch the back of the sign, as in
*souviens* (1.25). The lower end remains open. In *me* (1.23) the
loop is at the foot and the upper end has only a short hook. These
are the S and D of the existing key. The distinction can survive
when the loop itself does not close.

| Return | Line and one-based sign positions, counting dividers | Reading |
| --- | --- | --- |
| Upper, already S | 1.6, 1.25, 1.32, 2.6, 2.29, 3.3, 3.19 | s |
| Upper, revised to S | 2.21, 5.6, 5.24, 6.16, 7.3, 7.7, 8.15, 9.12, 9.22, 10.5, 11.21, 12.6, 12.12, 12.21, 13.14, 13.22, 15.17 | s |
| Lower, retained D | 1.23, 6.4, 7.9, 7.16, 10.20, 14.12, 15.3, 15.10 | m |
| Short return, revised to S below | 3.7, 5.2, 5.15, 8.22 | s |

The most useful check is line 7. The two upper returns and two
lower loops in sequence give *fasche semblablement*. On lines 11
and 13 the two forms of *plus* end in an open base and a longer
upper return. The first is faint. [Pass 2](../f160/read2.txt) already
had S on line 11 before [arbitration](../f160/read_final.txt).
The two occurrences of *plus* agree with one another. The upper
loop of 12.12 gives *son Altese*, contrasting with *mon* before
15 on line 14. The earlier edition left both possessives
bracketed. In *ses parens*, 2.21 resembles the
initial s of *souvent* at 2.6. The older *mes parens* would change
whose relatives are speaking.

Eleven tokens in that first comparison read directly with the existing key. They are
*escrit*, *fasche*, *semblablement*, *tasche*, *esperance*,
*d’estre*, *bientost*, *plus* twice, *estat* and *sonder*.
The project lexicon contains each form (testing *estre* without
the elision) and misses the corresponding m spellings. This is
a retrospective check of selected words. The lexicon is incomplete,
the French was already visible and the visual classifications are
judgments. In particular *mes* and *ses* both occur in the lexicon.
The hand and the scope here are limited to lines 1–15 of this page.

Run the following from the repository root with curl and Pillow.

~~~sh
d=$(mktemp -d)
python targets/hautefort1584/f160v/curls.py "$d"
~~~

The script downloads nine BnF details and makes curls.png with all
36 signs in page order, labelled only by position so a reader can
classify them before consulting the table. Omit the directory for
the sign inventory and word counts alone.

### Testing the short returns

The four D readings left open above have a short return or a faint
one. I now read S at all four. Three more positions already labelled
S were in conjectural words. The comparison uses the same 36 images
as above, withholding all seven sites from the examples.

| Position | Reading | Nearest at 80 pixels | Best S | Best D |
|---|---|---|---:|---:|
| 2.21 | ses parens | 5.6 | .905 | .653 |
| 3.7 | faschoit | 2.6 | .752 | .686 |
| 5.2 | response | 15.17 | .912 | .669 |
| 5.15 | Savoye | 8.15 | .854 | .714 |
| 8.22 | se retirer | 1.6 | .899 | .775 |
| 12.12 | son Altese | 5.24 | .789 | .699 |
| 12.21 | s’ in [?s’attendent] | 8.15 | .901 | .790 |

A second download changed the displayed scores by at most .001.
All seven nearest neighbours at 80 pixels stayed the same.

Run the following after curls.py above, with NumPy and OpenCV.

~~~sh
python targets/hautefort1584/f160v/curl_matches.py "$d/curls.png"
~~~

Each 108 by 114 pixel image is taken above its caption. Match a
centred square of side 68, 80 or 92 against each eligible tile from
a different line. Keep the best normalized correlation over all
translations that fit. All seven queries have S in the first three
places at every size. A half-size rendering of the same scan
helped select this test. It is a retrospective comparison.

Of the remaining 29 labels the nearest image agrees on 29 at 68
pixels and 27 at each larger size. In the latter two tests 2.29
at the end of *parens* favours D and 6.4 in *présentement* favours
S. I keep their existing labels. The upper return at 2.29 and lower
one at 6.4 are visible on the sheet. Requiring three S neighbours
at all sizes recovers 20 of the 21 reference S forms and none of
the eight D forms. The reference labels are editorial judgments.

The revised signs give *fascho-* before the deletion on line 3,
matching *fasche* on line 7. The r of *response* ends line 4.
The [diamond](../diamonds.md) in *Savoye* corresponds to the i
in *Savoie* on [161r.14](../f161r/decryption.tsv). In *se retirer*
the reflexive agrees with the third-person subject of *tasche*.
The earlier *me retirer* would change who hopes to leave.

On [line 12](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/2300,3150,900,450/max/0/default.jpg)
the descending stroke above the last sign of *de* belongs to the q
at the end of *fault* on line 11. I see no separate divider between 8 and S here.
The first pass has none and the second has one.

On 12.12–20 the sequence `S 5 L S2 W q Q A 8` spells *son altese*.
The [other hand on 207v.11](../f207v/lines.tsv) writes
`S w L 4 W q Q A 8`. Both give *son altese* under their respective
keys. On line 2, *ses parens* means his relatives. The identity of
the man remains uncertain. At 12.21 the initial s is supported,
but the following [fork](../f158-enclosure.md#the-word-across-lines-24-and-25)
still leaves the spelling of *s’attendent* open.

## From the masked passages to sentences

Brice Dudout’s [second pass](../f160/read2.txt) preserves 59 marked
positions on seven lines. The [blind measurement](../MESURE-C-f160v.json)
excluded glossed signs. The [earlier edition](../f160/reading_en.md)
counted 50/77 and the preregistered test failed. Those files, the
measurement and the first-hand key are unchanged. Here I compared
both passes with the image, including the writing above the signs.
This is a retrospective reading.

* Lines 1–4. Restore 3 after *du* to give *personaige*. The sign after
  *fascho-* appears struck through. Read [*ouï dire*](#the-curved-foot-in-dire). The preceding recto ends *de l’entendement*.
* Lines 5–6. [After Savoye](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/2360,1840,1900,510/max/0/default.jpg)
  the output *cresentement* could represent *présentement*, requiring
  p for c. The first sign also starts *cour* on line 8,
  where c works. Restoring r O and Q S z O H q gives *il ceur escrit*.
  The reading *il leur escrit* uses the [second hand’s l for c](../crescents.md). I treat the thin oblique at the hook as a
  divider, previously +. The pronoun’s referent is uncertain.
* Lines 7–9. The six omitted groups give *cour et*. The following
  T X H W writes *qu’il* in full. Read *qu’à se retirer* following the curl comparison above.
* Lines 10–12. [After retour](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/2380,2810,1850,320/max/0/default.jpg)
  a barred pair of small loops, a box and two groups resembling a and b
  interrupt the sentence. The earlier passes omit the barred pair.
  Their function and extent are unknown. The bare gap counts once.
  The next eight signs give *mande en o-* and line 11 begins *-utre*.
  At the [next turn](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/950,3150,1650,330/max/0/default.jpg)
  I read a diamond-like ^ after P, where both passes used r. This
  gives *auoint estat de son altese*. The ending of *avoint* remains provisional. *Estat* could also refer to pay or standing.
* Lines 12–15. The working output *sapendent* needs one change
  for *s’attendent*. The [comparison of the forked signs](../f158-enclosure.md#the-word-across-lines-24-and-25)
  suggests tt for Z. The upper loop at 12.21 supplies the initial s. The next
  clause begins *ie sca[◊]*, read as *je scay* by [comparison of the short diamonds](../diamonds.md). Line 14 contains one
  plain and one barred descender after L. Pass 2 had an extra divider
  and Q here. I read the initial curled stem as b (f, compare *fault*
  on line 11) and the figure with a horizontal top as T (q, compare
  line 8). This gives *frequente*. The gloss above it begins with
  what looks like f and r. The title *mon [15]* is especially
  uncertain. The final *ce qu-* joins *en [33]* at line 16.

The [low hook](../hooks.md) v gives i in the frozen key. In these 15 lines, five
instances precede W (l) where *qu’il* fits. The other two precede
forms of *avoir* where *qui* fits. The second hand independently
uses [v for qui](../f207-209/SIGN-MAP.tsv). Compare line 4 *de ce
qu’il*, line 11 *ceux qui* and line 14 *qui aura*. I do not apply
that change globally. The same transcription label covers a much
steeper descending stroke at [f. 158r](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item)
line 17, twice, and at f. 161r line 24 in *fauxbour-*.

## Reproduction

From the repository root run

~~~sh
python targets/hautefort1584/f161v/replay.py --folio f160v
python targets/hautefort1584/f160v/check.py
~~~

The check compares every line with pass 2, allowing for the three
segmentation changes. Of 58 aligned positions previously marked with
!, 48 keep the same label. It checks the count of 387 groups excluding
dividers and the cancellation, the literal output and the connected
reading. Words can cross lines. **85 of 92**
space-separated words have no brackets, including normalized accents
and u/v or i/j. The other 7 include the gap of unknown extent.
This is a count for the passage only. The earlier review assessed the
masked text. The automatic French reading check accepts four of six sentences. The new reading awaits review.

## A second occurrence of the group after *retour*

Compare the [gap before *mande* on 160v](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/2380,2810,1850,320/max/0/default.jpg)
with the [opening after *Monsieur* on 207r](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/6030,1990,1530,400/max/0/default.jpg).
The hands use a similar sequence of four shapes. A horizontal bar
crosses two small loops. Then come an oblique box, a curved S-like
form with an inward turn at the foot, and a short upright with a
leftward tick at the head. The two loops on 207r are much smaller.
These are the only three boxes labeled in the fourteen sign tables.

| Location | Four labels in the existing rows | Next |
|---|---|---|
| [158r.1.1–4](../f158r/lines.tsv) | # box D P | S |
| [160v.10.15–18](lines.tsv) | barredPair box S2 1 | divider |
| [207r.1.2–5](../f207r/lines.tsv) | W box G straight1 | G |

The [158r opening](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f164/4840,775,1320,350/max/0/default.jpg)
instead has a double cross before the box and the start of *Mosieur*
after it. On 160v the diagonal divider rises well above the upright.
The earlier [first pass](../f160/read1.txt) had another S2 before the
divider. The [second pass](../f160/read2.txt) lacks it. I see no
separate second curve before the divider. On 207r the second curve
is visible. The next narrow stroke is cropped separately for comparison
only. It could be part of the following group labeled n-small.

**How much depends on the box?** In each of the three linked crops,
isolate the four shapes by hand. Threshold grayscale below the given
cutoff, trim to ink, fit proportionally in a 48-pixel square and
threshold the resampled ink at 128. Sum the rounded Dice overlaps
in percent. Compare each ordered sum with the best of all other
permutations of those same signs. Repeat without the box. Cells give
ordered / best other. Maximum sums are 400 and 300 respectively.

| Pair | Cutoff | All four | Without box |
|---|---:|---:|---:|
| 160v and 207r | 140 | 192 / 172 | 158 / 131 |
| 160v and 207r | 165 | 200 / 162 | 155 / 113 |
| 160v and 207r | 190 | 284 / 199 | 218 / 129 |
| 160v and 158r | 140 | D disappears | — |
| 160v and 158r | 165 | 77 / 94 | 33 / 50 |
| 160v and 158r | 190 | 106 / 148 | 47 / 89 |

The S-like sign is fragile. At 140 its overlap with the first G on
207r is only 7, rising to 69 at 190. The second G scores 28, 56 and
70 across the three cutoffs. The comparison was chosen by eye and
the script tests order within those crops only. It supports comparing
the two gaps as a group. The frozen keys give a for S2 and G, but
the last upright lacks a secure common value. Neither its function
nor a reading of the sequence follows. Both gaps stay open.

Use Pillow (tested with 12.3.0) from the repository root.

~~~sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148
curl -fsSL "$base/btv1b90639282/f164/4840,775,1320,350/max/0/default.jpg" -o "$d/h158box.jpg"
curl -fsSL "$base/btv1b90639282/f167/2380,2810,1850,320/max/0/default.jpg" -o "$d/h160box.jpg"
curl -fsSL "$base/btv1b9063927n/f215/6030,1990,1530,400/max/0/default.jpg" -o "$d/h207box.jpg"
python targets/hautefort1584/f160v/boxes.py "$d"
~~~


## The curved foot in dire

Both November passes read q at 2.16. Compare the [two tails on line 2](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/2110,1280,790,310/max/0/default.jpg). The last sign of *souvent* descends almost straight. Four signs later the foot curves to the left, as it does at the start of *du personaige* on line 1. Compare the adjacent q and 9 in *poinct de* (4.22–23). Read 9 here too. The unchanged key gives *ouidire* from `P X ^ 9 H O 8`. Compare `9 & O Q` after *nous* on [161r.7](../f161r/README.md#who-was-told).

I compared every q and 9 in these fifteen lines after seeing the proposed reading. Run from the target with OpenCV, NumPy and Pillow. The script writes dire.png with the sites in order and prints measurements in pixels.

~~~sh
d=$(mktemp -d)
curl -fsSL https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/full/pct:50/0/default.jpg -o "$d/167.jpg"
python f160v/dire.py "$d"
python f160v/check.py
~~~

Take the connected ink with the most pixels near the marked stem. Subtract the median x of its last five rows from the median x in rows 37–46 of the crop, counting from zero. Positive numbers mean the foot is farther left. The tail at 11.16 touches a sign below and initially gave 10–11 pixels. I capped all measurements at row 73 to limit that interference. A disconnected or short stroke can leave no measurement.

| Ink below | 22 other q | 13 earlier 9 | 2.16 |
| --- | ---: | ---: | ---: |
| 170 | −1 to 4 | 7 to 27.5 | 9 to 10 |
| 190 | −1 to 4 | 4.5 to 27 | 8 to 9 |
| 200 | −1 to 4 | 7 to 27 | 9 to 10 |
| 205 | −1 to 4 | 7 to 27.5 | 9 to 10 |
| 210 | −2 to 4 | 7 to 26 | 9 to 10 |

Ranges include nine positions per crop, shifting each axis by −2, 0 or 2 pixels. At 170 there are 3 missing q and 39 missing 9 measurements, at 190 six missing 9 measurements. The lighter cutoffs recover all 36 sites in every position. The placements and thresholds were chosen while inspecting this page. This is a check of the transcription, separate from the earlier blind test.
