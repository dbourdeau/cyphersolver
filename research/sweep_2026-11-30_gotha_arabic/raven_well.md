# The Raven Well, a repeated trio and a separate promise of dinars

Gotha Ms. orient. A 1299 and BnF Arabe 2764. Proposed by minimumnz with
OpenAI Codex GPT-6, 13 December 2026. [Replay](raven_well.py)

## Three places to check in Gotha

1. On [116v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_238.tif/full/full/0/default.jpg)
   find the red title near the foot of the page. On the following
   line I read **عن بير تعرف ببير الغراب**, “about a well known
   as the Well of the Raven”. Compare the following references to Leo,
   three sherds and the hour of Saturn. The precise lettering of the
   name in red needs checking.
2. Across the turn on [117r](water.md#a-reward-in-the-prose), I read
   **الى قاعه فيها مال كثير**, “to a hall containing great wealth”.
   The preceding line appears to mention a door at the side of the
   well. The [six panels](water.md#one-set-of-six-in-two-layouts)
   follow this prose.
3. **Another entry starts below the last panel.** On
   [117v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_240.tif/full/full/0/default.jpg)
   count four lines including the new red heading. At x 190–625,
   y 1800–1960 I propose **تجد فيها سبع ويبات دنانير**, “you will
   find in it seven measures of dinars”. The plural *waybāt* is a
   measure of capacity. See [ويبة in the Arabic dictionaries](https://almougem.com/search.php?mdatabase=lmougem&query=%D9%88%D9%8A%D8%A8%D8%A9).
   This would describe coins by volume. The quantity belongs to the
   following entry and cannot be used as a crib for the preceding signs.

These are readings of ordinary prose. The scant dots in the unit and
the number merit review. No physical find or specific modern location
is established.

## The upper grid repeats the last three panels

In the [previous comparison](water.md) I skipped the upper grid on the
left of [Paris view 63](https://gallica.bnf.fr/ark:/12148/btv1b110024829/f63.item).
It now looks like another version of **4, 5, 6** in that order.
The three dots at several divisions in the upper grid are excluded,
as is the narrow column of Arabic at far left. Count from the right.

| Upper column | Lower panel | Visual checks outside the numerical test |
| --- | --- | --- |
| A | 4, left end of the strip | In the first interior row compare the comb and the tall cross with outstretched arms. The shape touching the cross differs. |
| B | 5, lower right | A right angle near each end of the first row. Compare the long descending stroke and leftward foot in the header. |
| C | 6, lower left | In the header compare the three strokes, inverted triangle, hook and final curl. In the first row the snake, loop, two strokes and peak recur. |

The variants matter. In B the two groups of three uprights survive
in the middle row but the double rising stroke at the left of
[panel five](fifth.md) becomes a looped form. In C the bottom
row starts with a looped figure and 9-like sign where panel six
has a figure and two strokes. The narrower headed 9-like sign at
the left end survives in both. Compare also the third rectangle
on Gotha 117v. I have no corresponding Paris confirmation for
the seven measures or the exact name of the well.

## Check against all six earlier samples

Keep the lower readings from [fifth.py](fifth.py) unchanged. Score the
last two interior rows only. Count isolated uprights, 9-like forms
and other signs as three classes. Use one edit for each insertion,
deletion or substitution. Read each row from the right and add the two
row distances. Try the 120 ordered choices of three distinct panels.

| Upper | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 10 | 10 | 7 | 1 | 14 | 10 |
| B | 9 | 12 | 11 | 15 | 2 | 8 |
| C | 7 | 11 | 9 | 12 | 9 | 6 |

The sum for 4–5–6 is 9, just one better than 4–5–1. Joining the rows
gives the same two leaders. Removing all uprights gives 3 against 5
for 4–1–6. Calling the split top at the right of A's middle row an
ordinary other sign preserves the winner in all three tests. The code
prints both alternatives. Selection and segmentation followed visual
inspection. The scores favor a pairing and supply no letter values.

## Replay

Run `python -B raven_well.py` for the scores. With Pillow the following
makes a local sheet with both Paris groups and the two Gotha passages
before and after the panels.

```sh
d=$(mktemp -d)
g=https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299
for i in 238 240; do
  curl -fLsS "${g}_$i.tif/full/full/0/default.jpg" -o "$d/$i.jpg"
done
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f63
curl -fLsS "$base/765,1450,1660,1060/1500,/0/default.jpg" -o "$d/well.jpg"
curl -fLsS "$base/770,2280,1660,900/1500,/0/default.jpg" -o "$d/strip.jpg"
python -B raven_well.py "$d"
echo "$d/raven_well.png"
```
