# Where the middle sherd row falls on Paris view 76

Gotha Ms. orient. A 1299, 106v and Paris BnF Arabe 2764.
Comparison by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
[Coordinates and replay](middle.py) · [Previous comparison of rows 3 and 4](triangle.md)

The likely counterpart to the second Gotha row runs from the **left
of D to the right of E** in the Paris copy, moving right to left.
The rows on either side give much better matches than this interval
itself. The evidence locates a gap in the correspondence. There is
no secure sign-by-sign reading of the middle row.

## What changed on the images

Compare the first two ruled lines of [Gotha 106v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_218.tif/full/full/0/default.jpg)
with [Paris 76](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f76/2470,830,1680,1370/1500,/0/default.jpg).
D is the first sign line below the pale heading الثانية and E is
immediately below D. Numbers on the local sheet increase from the left
as in the original transcription. The earlier tables remain unchanged.

* D.11–14 at x 660, 696, 739 and 769 show four descending stems
  before the isolated slant at x 790. I tentatively compare them
  with the four 9-like signs at the left end of G1. The leftmost head
  is filled in Paris and the third is filled in Gotha. The smaller
  opening at D.12 is less distinct than the next two.
* G1 and D.11–27 now agree in 14 of 17 groups. At G1.10 the shape
  looks like 2 against a 4-like figure in Paris. At G1.14 the angular
  4 faces an S shape. Beyond the V at far right I count eight strokes
  in Gotha and seven in Paris. Each uninterrupted run counts once.
  Reversing the Paris segment costs 14 edits compared with three
  in the displayed order. Charging one or two doubtful heads as
  mismatches brings the latter cost to four or five.
* On G2 I count two strokes at x 424–444, an ayn-like curve at
  x 578 and three strokes near x 884. The earlier readings were
  one, a 4 and two. On D at left I count five strokes and distinguish
  a dotted curve at x 380 and upright at x 423 before the S.
  The dot association and the 2-like shape at D.4 are uncertain.

## Test of the break

Keep the start at E.7 identified in [the triangle check](triangle.md).
Compare the complete sequence E.7–28 followed by D.1–27 against G3,
G2 and G1 in that physical order. Try every division into three
nonempty intervals. Add the three unit-cost edit distances. No free
gaps at the ends. The forced test requires one division at E/D.
The last column reverses only G2 and compares the joined strings.

| Input | Best total | Forced break | G2 cost at best split | G2 reversed, total |
| --- | ---: | ---: | ---: | ---: |
| Earlier D and G2, expanded E and revised G3 | 18 | 24 | 11 | 18 |
| New comparison | 15 | 23 | 9 | 20 |
| Unresolved D.11 | 16 | 24 | 9 | 21 |
| Unresolved D.11–12 | 17 | 25 | 9 | 22 |
| Omit all isolated upright groups | 11 | 14 | 7 | 13 |

The new comparison has one best division. G3 takes E.7–23, G2
takes E.24–28 plus D.1–10 and G1 takes D.11–27. Testing the six
orders of whole Gotha rows gives 15 edits in this order and at least
29 in any other. The earlier D and G2 permit two equally good cuts,
after D.6 or D.8. Both keep the middle interval across the break.

This is a retrospective comparison. Agreement of the outer rows
could bracket a passage even if a copyist replaced its entire middle.
In particular, reversing G2 makes no difference with the older
labels. The test does not establish which copy preserves the original.

## Replay

Run `python -B middle.py` for the scores. For the optional Pillow
sheet use the same two downloads as for the triangle check.

```sh
d=$(mktemp -d)
curl -fLsS 'https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_218.tif/full/full/0/default.jpg' -o "$d/218.jpg"
curl -fLsS 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f76/2470,830,1680,1370/1500,/0/default.jpg' -o "$d/first76.jpg"
python -B middle.py "$d"
echo "$d/middle.png"
```
