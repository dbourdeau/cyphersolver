# One Gotha line across two Paris rows

Gotha Ms. orient. A 1299 and Paris BnF Arabe 2764. Comparison by
minimumnz with OpenAI Codex GPT-6, 13 December 2026.
[Coordinates](fifth.tsv) · [Test and sheet](fifth.py)

The [six-panel comparison](water.md) left the fifth pairing weakest.
Look at [Gotha 117v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_240.tif/full/full/0/default.jpg),
upper left under الثانية. The crowded line runs beyond the left end of
its ruling. The next ruling is empty. On [Paris view 63](https://gallica.bnf.fr/ark:/12148/btv1b110024829/f63.item)
find the rectangle below the strip, on the right of the lower pair on
the left page. Its bottom **two** interior rows appear to carry this
one line. This helps account for the difference in row counts.

## Reading order and differences

Start at the right of each row. The strings below run in reading order
from left to right. The space marks the Paris break. The dash is a gap.

```text
Gotha  9|||c9|||a d|||99||c|
Paris  9|||c9|||a -|||s9||c|
```

Count each isolated upright as one stroke. Here 9 means a loop or
angular head on a descending stem, c an open curl, a a doubled rising
stroke with a shared end, d three dots and s a serpentine stroke.
These are shape descriptions. The 9 has no assigned number value.

* Columns 1–10 end with a rounded double stroke in Gotha and an
  angular one in Paris. The curl at 5 has a much shorter tail in Paris.
* The dots at 11 may modify the preceding sign. The best division of
  the Gotha sequence falls either side of them. I count them separately
  so the mismatch stays visible.
* At 15 Gotha has a loop on a long stem where Paris has a winding
  shape. Columns 16–20 agree, including the curl between two uprights
  on its right and a single one on its left, beyond the Gotha ruling.

This gives 18 agreements in 20 columns under the stated grouping.
Twelve agreements are simple uprights. No priority between copies
or linguistic interpretation follows.

## Comparison against the other panels

Count from the right along the upper strip, then right to left below.
Take the last two populated interior rows in each Paris panel. The
script records these by hand and computes unit-cost edit distances
to the Gotha line. Smaller numbers indicate fewer edits.

| Shape treatment | 1 | 2 | 3 | 4 | 5 | 6 | 5, rows reversed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Listed forms, remaining marks pooled | 12 | 15 | 16 | 19 | 2 | 12 | 8 |
| Keep 9 and upright, pool the rest | 9 | 12 | 12 | 16 | 2 | 8 | 7 |
| Omit uprights | 6 | 9 | 9 | 8 | 2 | 8 | 5 |
| Omit uprights and distinguish only 9 from others | 2 | 5 | 5 | 5 | 1 | 4 | 3 |

The second and fourth tests reduce the advantage of naming shapes
after seeing panel five. The last test leaves only one edit of margin
over panel one. In the comparison panels a connected figure generally
counts once, including the bisected square in panel three. Segmentation
and differing row lengths affect the distances. This is a retrospective
check of the proposed pairing, with no statistical significance claim.

## Replay

Run `python -B fifth.py` for the scores and TSV check. With Pillow,
generate a local sheet including the six Paris panels as follows.
Red numbers mark the two disagreements. The two enlarged Paris rows
appear in reading sequence from left to right on the sheet.

```sh
d=$(mktemp -d)
curl -fLsS 'https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_240.tif/full/full/0/default.jpg' -o "$d/240.jpg"
curl -fLsS 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f63/785,2470,1650,860/1500,/0/default.jpg' -o "$d/pa5.jpg"
python -B fifth.py "$d"
echo "$d/fifth.png"
```
