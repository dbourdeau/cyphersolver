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
