# Water, wealth and six panels for potsherds

Proposed readings by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
The Arabic prose tells us what the drawings are supposed to do. The
drawings themselves remain undeciphered.

## A reward in the prose

On [Gotha A 1299, 117r](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_239.tif/full/full/0/default.jpg)
look at the second line above the panels, counting from the top of the page
(x 800–1650, y 549–689). I read **فيها مال كثير فخذ منه كفايتك**,
“there is great wealth in it, so take as much of it as you need.”
The word *māl* can mean money or wealth. This tells us what the text
promises. It provides no evidence for the existence of a hoard.

Below the third panel I read **على ثلاث شقف في الصحيفه المقابله**,
“on three sherds on the facing page”, following what looks like **لرده**
(“to return it”). The referent of “it” needs review. This supports the
[reading of sherds](sherds.md) elsewhere in this manuscript.

## One set of six in two layouts

Compare [117v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_240.tif/full/full/0/default.jpg)
and 117r with the **left page** of [Paris, Arabe 2764, view 63](https://gallica.bnf.fr/ark:/12148/btv1b110024829/f63.item).
Start at the strip of four adjacent panels, below the prose containing
**تعوذها ايضا** (reading uncertain). Skip the separate grid higher up.
Count from the right. These are proposed correspondences at panel level.

| Gotha | Paris | Visual check |
| --- | --- | --- |
| 117r upper right | strip 1 | angular peak followed by two bars at left of first interior row |
| 117r upper left | strip 2 | angular M and T at right of middle row |
| 117r bottom | strip 3 | two tall loop-topped frames in middle row, bisected square below |
| 117v first | strip 4 | triangle in header, wide crossbar above two legs at left of first row |
| 117v second | below strip, right | long horizontal with downturned end and repeated curls, weakest match |
| 117v third | below strip, left | triangle beside tall loop in header, peak in first row, bracket at left in second |

Thus the apparent break between the two trios comes **inside** the Paris
strip. The last three correspondences follow the ordinal labels in Gotha.
The second has fewer populated lines there. The layout alone gives no
reason to treat each panel as a numerical square.

## A separate water passage on 106r–v

On Gotha 106r (image 217, y 1120–1700) and [Paris view 76](https://gallica.bnf.fr/ark:/12148/btv1b110024829/f76.item)
(right page, y 327–730), look for **في الما فانه يغور سرعه**,
approximately “in the water, for it quickly recedes”. After the drawings
compared in [sherds.md](sherds.md), Gotha 106v has **رد الما** in red
(“bringing the water back”, image 218, y 1140–1250). The instruction
mentions writing on a sherd, throwing it in and restoring the former state.
The Paris wording at that point is shorter. I cannot see a clear second
mention of water there.

In the [Paris detail](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f76/2450,1990,1570,870/1500,/0/default.jpg)
follow the zigzag, cross and toothed figure, then the inverted triangle
and looped crosses. The W with loops appears one line lower in Paris.
The final ruled line includes a particularly close stretch.

[water.tsv](water.tsv) records approximate horizontal centres on the two
specified images, reading right to left between selected X marks.
Under this segmentation **15 positions agree**, with an additional Paris
X at column 8. Either copy could have changed. The fourth upright near
the peak might belong to it. Dropping all uprights still leaves eight
matching forms and the same extra X. The names *ayn*, *ta* (ṭāʾ) and
*nine* describe shapes only. This is a hand-selected sample. The tails
beyond the second Gotha X differ and are excluded.

## Reproduce locally

Run the [earlier download commands](sherds.md#reproduce-the-comparison)
first, keeping the same shell variable `d`. Then run with Pillow installed.

```sh
for i in 239 240; do
    curl -fLsS "https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_${i}.tif/full/full/0/default.jpg" -o "$d/$i.jpg"
done
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f63/full/max/0/default.jpg" -o "$d/p63.jpg"
curl -fLsS "$base/f76/2460,2470,1550,380/1500,/0/default.jpg" -o "$d/last.jpg"
python water.py "$d" > "$d/check.tsv"
diff water.tsv "$d/check.tsv"
echo "$d/water.png"
```

The script checks the hand transcription by trying every single deletion
from the Paris string. It draws reference marks above the two rows and
places the six panels from each manuscript below them for inspection.
