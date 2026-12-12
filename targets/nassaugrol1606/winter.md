# B14 and the winter journey

The two upper points and a lower point between them on
[S 995 frame 4](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783102)
(x=1302–1316, y=1070–1084) match *der* in the small patterns written
after the words in the Vocabula column of
[C 667 frame 55](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=5511806&selectId=5860808).
The pattern for *dem* has one point above and two below. Read the
small patterns beside the individual words because a single ruled
row can list several different values.

The following five cells (x=1327–1381, y=1071–1085) give
`∪0 ]? □? ┘? ┌2`, or `f{hr}{eoy}{is}t`. The first cup is empty.
The last corner has two vertically separated marks beside the upright
like final t in *testament* (B16 x=1898–1909). Inside the second
bracket ink meets the base. In the box ink meets the upper stroke.
The fourth cell, previously transcribed as bare i, has a faint darkening
above the foot. The loose sheet on frame 3 covers the group.

**Conjecture** — *der Frost*, followed by cursive *[?der es] …
[?leichtlich]* and cipher *[?verhinderen]*. This supplies a possible
obstacle to a journey by water in winter, near the mention of February.
The key gives neither a whole-word sign for frost here nor a reason to
supply the rest of the sentence. The phrase would describe a risk.
It says nothing certain about the weather at Grol.

## Reproduce the comparison

Run `python3 winter_check.py` for the lexical test. Add
`--frame /path/to/00004.jpg` for the pixel comparisons (Pillow, native
2500 × 1966 JPEG, SHA-256 checked). Coordinates are in the script.
No resampling or thresholding precedes the measurement.

For each lower-right corner use the median grey value 3–5 pixels
left and 9–11 above the bend as the local background. Subtract the
minimum in a 3 × 3 square 3–5 left and 3–5 above the bend. A larger
difference means darker ink. Move the anchor by up to one pixel on
each axis for the range in parentheses.

| Sample | i | s | Unresolved |
| --- | --- | --- | --- |
| B01 *meine* | 10 (4–14) | | |
| B01 *reise* | 18 (11–70) | 70 (15–72) | |
| B11 *reise* | 18 (9–18) | 136 (21–137) | |
| B14 sample 59 | | | 55 (18–75) |

These comparisons were chosen after inspecting the scan. The central
measurement favours s, but the foot can darken the measurement window
and the ranges overlap. The code also prints the less secure examples
in probable *wasser* and *vorwissen*. I leave the dot unassigned.

The project German lexicon contains only *freit* among 54 strings
permitted by the previous transcription, *freit* and *frost* among
the revised 12, and also *prosa* among the 108 using outlines alone.
This list misses period spellings. The choice of *Frost* depends on
the article, the possible relative clause and the earlier journey
passage. The manuscript alone does not settle it.

## Other dot groups

For the four-corner patterns the script measures the darkest pixel
in a central 3 × 3 patch against the median of the surrounding 13 × 13
square. The five-point *ich* groups in B16 and B21 give 52 and 62.
The patterns on B02 before *auch meine* and B13 before *mit* give
32 and 30. Both show weak central traces and stay tentative. The
right-hand group on B13 before *reise* gives only 10. It resembles
the four points for *du*, which I cannot explain in this clause.
P09 gives 42 and stays provisional.

P12 gives 63. Compare frame 4 x=1878–1897, y=1564–1580 with
[frame 3](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783101)
x=1874–1893, y=1552–1568. Both show the middle point of *ich*.
Just before it, the crossed upright x=1823–1839, y=1555–1584 on
frame 4 has loops at the ends of the vertical and a plain horizontal
bar. This matches [*Sachen*](vocabulary-signs.md#cross-comparison-with-the-contemporary-1609-decipherment)
as in B02. The intervening cursive word is uncertain.

The 1609 control is numbered 39 in
[frame 7](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783105)
(x=1885–1899, y=1155–1168). Its five dots include a pale centre.
The corresponding entry on the [frame 8 slip](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783106)
(x=1445–1530, y=1544–1569) appears to read *ich*. With
`--sibling /path/to/00007.jpg` the centre contrast is 41. These
numbers help locate traces. They do not define a threshold for *ich*.

## Language control

With NumPy and the shared language model, run
`python3 winter_check.py --model`. This optional test fetches the
project's German period corpus on first use. It ignores every dot and
ranks all 108 five-letter alternatives with the default five-character
model `de-1500s` (31,288,478 normalised characters on this run).

| Context | Rank of frost | Rank of freit |
| --- | ---: | ---: |
| Single string | 5 | 19 |
| After der | 5 | 1 |
| Between der and der es | 5 | 1 |

The same test on the independently checked opening groups ranks
*meine* 18th of 162 and *reise* seventh of 72 when taken in isolation.
The model fails to recover either control as its first choice.
In the normalised training texts *frost* occurs 22 times as a word.
All 27 tokens starting with *freit* are forms of *Freitag*. Neither
*der freit* nor *der frost* occurs as an exact word pair. The contextual
rank alone cannot establish a reading.

## B13 before the February date

Sample 78 gives **`{is}[?]l`** between the dense ink after probable
*mit* and the start of *im anfang*. I suggest initials, possibly
*S. L.* or *S. F. L.* The choice depends on whether the middle mark
is a filler or a letter. Neither identifies a person. In particular
the reading is too uncertain to put another traveler in the translation.

Compare these two strips of [S 995 frame 4](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00004.jpg)
at the same scale. The inserted sheet obscures both areas on frame 3.

| Sample | Native crop | Corner | Middle | Bracket |
| --- | --- | --- | --- | --- |
| B06, 54, before *andtwort* | x=1690–1740, y=884–906 | clear point | cup with a thick turn | diffuse interior |
| B13, 78, before *im* | x=1498–1548, y=1050–1072 | faint point | low W-like stroke with a separate dark right tip | one dark mark |

The two new rows in `python winter_check.py --frame 00004.jpg`
are labeled 54.1 and 78.1. The corner contrast is 98 (96–102 with a
one-pixel shift) for 54 and 54 (30–55) for 78. The second range overlaps
the *i* in the first *reise*. Keep both i and s. In 78's last bracket
the interior mark at (1537,1059) has grey level 6, with 115 and 128
immediately left and right and 139 two pixels below. Its upper end
approaches the cap. I count one point for l provisionally. The mark
before the bracket is wider than the middle of 54.

### Testing the intervening sign

[C 667 frame 54](https://digitalisate-he.arcinsys.de/hhstaw/171/c_667/00054.jpg)
lists *Nullen*, signs to skip. In the first symbol column under that
heading (x=1590–1650), row 1 looks like a small omega, row 4 like
its inversion, row 6 like 3, and row 14 like a shallow cup. There
is evidence of this practice in the related letter.

* On [S 995 frame 7](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00007.jpg)
  at x=1650–1940, y=911–951, the signs between the last upright cup
  and corner of group 25 and the opening bracket of 26 are **3 and
  omega**. The 13 preceding outlines `┐□∩□]┌[┘└]┌∪┌` fit
  *generalschaft*, including the final f and t. The ten following
  outlines `[□]┐□∪□┐□∩` fit *vorgezogen*. This checks shapes only.
  [Frame 8](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00008.jpg)
  (x=1440–1780, y=1100–1260) glosses 25 and 26 separately. Neither
  intervening sign needs a letter in those words.
* On frame 7 at x=1350–1600, y=1052–1084 another small omega follows
  the five cells for *rathe* in group 33. Compare the end of gloss 33
  on frame 8 at x=1440–1780, y=1380–1490. This second omega also
  falls at a word boundary.

In B13 the middle mark at x=1514–1528 has a short central rise
like the omega. If skipped, the two readings are *il* and *sl*.
If treated as a grid cup, the [lower alphabet](lower-grid.tsv) gives
*ifl, ipl, izl, sfl, spl, szl*. Intersecting the six strings with the B06 replay
leaves *sfl, spl, szl*. The earlier title conjecture favors *sfl*
among those three. The signs alone do not select it. The adjacent ink at x=1474–1501 remains unresolved.

There is a further possible pair of fillers on B15. In frame 4
x=1498–1535, y=1103–1119, a shallow curve and a double arch separate
sample 22 and probable *mitteler Zeit*. Compare rows 14 and 4
of *Nullen*. The arch has two lobes within about one ordinary cell
width. The earlier cup between *begeben* and sample 22 at
x=1377–1387 also resembles row 14, but a cup can encode f, p or z.
The index retains all three marks. The null table alone cannot
justify removing cups from the 1606 text.

## A decision about the journey?

B15 sample 22 admits **entschlossen** (“resolved”) as well as the earlier
*entschleisen* (possibly “to resolve”). The distinction matters for the
timing of the decision. The auxiliary and the punctuation are uncertain.
I would leave open whether the writer has already made up his mind.

### What changed on the page

On [frame 4](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00004.jpg)
inspect x=1438–1497, y=1099–1120 at native resolution. Frame 3 is covered
here. The earlier copy treated cells 8 and 9 as bare. Run
`python3 winter_check.py --frame /path/to/s995/00004.jpg` to compare
their interiors.

- Cell 8 is a box. Read across the middle three rows and average each
  column, taking the integer part. At x=1451–1457, y=1107–1109 the
  values are 23, 92, 168, **69**, 53, 12, 150. Ink extends two pixels
  left of the darkest part of the right wall. The corresponding middle
  values in the two e boxes of this run are 182 and 169. The o of
  *Grol* gives 144. The trace at 8 could be a point joined to the
  right wall or simply a thick wall.
- Cell 9 is a lower-right corner. Using the same comparison as for
  *Frost* above, the contrast at (1463,1112) is **113** (32–122).
  This falls between the central readings for the two s signs in
  *reise*. The projection touches the foot. Moving the anchor left
  can bring the window near the previous box. Cell 10, already open,
  gives −4 (−4–39) at (1471,1112). It too would need a point for
  *entschlossen*. The light trace beside its upright is closer to
  the stroke than the central measurement window.

I reopen the two point counts, retaining both outlines. Cells 8–10
would have counts 1,1,1 for *oss* or 0,0,1 for *eis*. The sequence
*ies* still conflicts with both outlines at 8 and 9. The handwriting
near the end of B14 could include *habe*, but too much of the syntax
is uncertain to use that as a deciding vote.

### Comparison with the writer's other letters

Run `python3 nassau_words.py /path/to/archivesoucorres02groe_djvu.txt`
with the [volume OCR](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe_djvu.txt).
The search considers single tokens and concatenated adjacent pairs,
folds u to v and repeats with all point counts withheld. The counts
below join words hyphenated across lines. Leaving breaks intact splits
one *verhinderen* and one *begeben*. I checked the cited printed pages.

| Sample | Matches retaining recorded points | Comparison |
| --- | --- | --- |
| B14 58 | verhinderen × 5 | Letter CCCXV, [p. 279](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=449), has *leichtlich zu verhinderen*. [P. 280](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=450) has *leichtlich hette verhindern können*. Neither identifies the obstacle here. |
| B15 19 | begeben × 43 | The Groningen extract of 10 January on [p. 278](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=448) has *mich zu begeben* in a journey to an assembly. Outlines alone also admit *begeven* × 4. |
| B15 22 | entschlossen × 1 | Letter CCI of 19 June 1600, [p. 14](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=184), prints *ist entschlossen* about another person. The word also wins with all points withheld. Neither spelling of the proposed infinitive occurs as a match. |
| B15 23 | mittelerzeit × 4 | A separate March extract **above** CCCXV on [p. 279](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=449) has *verhinderen und mittelerzeit*. The two words are further apart at Grol. |

The printed compound makes a word division after *mitteler* optional.
This comparison prompted the second look at the image, so it is not
an independent confirmation of the new dot counts. The printed volume
is a limited vocabulary sample and the marks separating the runs
remain unassigned.

## Testing the two verbs together

I now favor *begeben … entschlossen* for samples 19 and 22, conditional
on the intervening cup adding no letter. A parallel for the whole
construction comes from Abelin, *Theatrum Europaeum* I (1635),
[p. 334, DTA image 385](https://www.deutschestextarchiv.de/abelinus_theatrum_1635/385).
The project’s cached DTA transcription has *sich zu begeben entschlossen*
in a passage about going to a place in the Empire. See line 4137 of
`de-dta-1630-1670.txt`, after marker `[334/0385]`. I used the transcription
for this passage. I could not verify the DTA image directly.

The word order also occurs with different meaning in a
[report on the Bohemian coronation, printed p. 71](https://upload.wikimedia.org/wikipedia/commons/f/f7/Beitr%C3%A4ge_zur_Geschichte_der_Rebellion%2C_Reformation_des_Dreissigj%C3%A4hrigen_Krieges_und_der_..._%28IA_beitrgezurgesch00elvegoog%29.pdf#page=107).
There *zu begeben, entschlossen were* concerns entering an alliance.
The earlier mention of Prague in that sentence belongs to a different
verb. The two words alone cannot supply the destination or even the
kind of decision.

### How restrictive are the outlines?

From the repository root populate the two text caches with
`python3 -m lang.corpora de-dta-1470-1610 de-dta-1630-1670`.
From this folder run `python3 journey_pair.py`. It prints the input
digests, lowercases the text, folds long s to s and u to v, and takes
runs of letters. Punctuation and line breaks do not block a match.
For every window of one to three tokens it tests the seven outlines
of 19 followed by the twelve of 22. Word boundaries can fall anywhere.
It also allows a single extra letter a–z in between, including all
three readings of the cup (f, p, z). No preceding words are required.

| Collection | Tokens | 19 with recorded points | 22 with recorded points | Combined |
| --- | ---: | --- | --- | --- |
| DTA 1470–1610 | 5,088,870 | begeben 561 | entschlossen 77 | none |
| DTA 1630–1670 | 1,472,441 | begeben 595 | entschlossen 152 | begeben entschlossen once |

With all dot counts withheld, 19 also admits *vogelen* in both
collections and *vogeben* in the later one. Neither 22 nor the combined
result changes. The single hit starts at zero-based token 258137.
Neither collection supplies a hit with the extra letter. These results
depend on the vocabulary and do not establish that the cup is a null.

### What the handwriting leaves open

Compare the tall opening and smaller second rise at x=1770–1802,
y=1083–1109 on frame 4 with *hab* on C02 at x=1815–1846,
y=603–624. The heights differ and the first stroke is faint in C02.
I cannot securely attach a form of *haben* to the participle. At
x=1848–1898 before *zu* there is a tall final stroke with another
rise just to its left. Compare the simpler ending in *nit* before
*allein* on B09 (x=1784–1809, y=962–980) and before *haben* on
P06 (x=1371–1395, y=1440–1459). I cannot read a separate *nit*
there, or securely read *mich*. The comparison supplies no basis
to insert a negative. I leave the intervening handwriting open
and translate the decision and the journey as separate fragments.

## How much does the cup resemble a filler?

A second example of a possible filler occurs inside numbered group 33
of the deciphered 1609 letter. It is a poor shape match for the Grol
gap. The comparison leaves the B15 reading conditional.

### Locating the 1609 boundary

On [S 995 frame 7](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00007.jpg)
inspect x=1350–1590, y=1055–1085. The six cells following number 33
could give *trewer*, followed by a small loop touching a wide cup and
then the eleven cells for *brvder rathe*. The latter cells are indexed
in `sibling_shapes.py`. Compare the three words of gloss 33 on
[frame 8](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00008.jpg)
at x=1450–1700, y=1385–1448. I read the first word tentatively as
*treuer*. The w spelling in the cipher would require a lower-left
corner at 4, as seen. The first cell could be a corner with two merged
points for t or an arch. The second has a weak foot. Neither the
initial word nor the division of the loop from the cup is certain.
If the six-letter reading is right, no extra letter is needed before
*Bruder*. I use the cup as a candidate filler, not a labeled example.

### Size and continuity

Run `python3 cup_check.py /path/to/folder` with Pillow. The folder
should contain `s995/00004.jpg`, `s995/00007.jpg` and `c667/00054.jpg`
from the source links above. The script checks the digests and gives
the width and height of the ink bounding box in pixels for four
grayscale cutoffs. Each crop was chosen by hand. All ten occurrences
of `∪0` in the Grol sample file are included. They are provisional
comparisons, including two adjacent cups in sample 25.

| Crop | Below 155 | Below 135 | Below 115 | Below 95 | Weakest column |
| --- | --- | --- | --- | --- | ---: |
| B15 between 19 and 22 | 8×8 | 8×7 | 8×6 | 8×6 | 156 |
| Grol 17, f in anfang | 8×7 | 8×7 | 8×6 | 8×6 | 83 |
| Grol 15, f in gefahr | 8×9 | 8×7 | 7×7 | 6×6 | 141 |
| 1609 group 25, f | 9×10 | 8×9 | 8×8 | 7×8 | 128 |
| 1609 group 26, z | 8×10 | 8×8 | 8×8 | 8×7 | 143 |
| 1609 group 33 gap | 13×10 | 13×10 | 12×8 | 12×8 | 83 |
| C 667 Nullen row 14 | 27×16 | 26×16 | 26×15 | 26×15 | 12 |

The last column takes the darkest pixel in each interior column
between the two outermost columns containing ink below 95, then
reports the lightest of those minima. At x=1383 in B15 even the
darkest pixel is 156. A continuous crossing below 155 is impossible
in the crop. The ten Grol comparison values range from 33 to 141.
Lower values alone do not prove a connected stroke.

The key is drawn at a different scale. Its wide, shallow form has
a width to height ratio of 1.73 at cutoff 95. The 1609 candidate
gives 1.50, and B15 gives 1.33, just like sample 17. The last two
Grol crops agree in size at three cutoffs. The faint base thus
distinguishes B15 more than its proportions do. I cannot tell if
the pen lifted, the ink faded, or the mark consists of two strokes.
I keep the mark in the index and leave the gap in the translation.
