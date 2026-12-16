# Liquid storax above the sandarac line

BnF Arabe 2764, Paris. Proposed by minimumnz with OpenAI Codex GPT-6,
13 December 2026. [Positions](storax.tsv) · [Replay](storax.py)

On [view 50](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f50/2480,2080,1700,665/1500,/0/default.jpg)
start immediately to the left of the ordinary word صورة. In the small
letters over the signs I propose **ميعه سايله** (normalized **ميعة سائلة**),
“liquid storax”. The table uses ه for the two round endings and ي
for the medial seat in the adjective. Dots are uncertain. I take the
dots after position 4 as a divider and the marks between 9 and 10 as
another possible divider. Positions 10–11 appear to start **وصـ**.
I leave the rest of that word open.

## Checks within view 50

Count from the right in the top strip. The two proposed words have the
same repeated letters in the same order, separated by different gaps.

* Compare 2 and 7. Both have a cup with a long rising stroke on the
  left. The gloss at 7 in isolation could look like a different letter.
  Compare also the cup at x 203 farther left under a clearer ya.
* Compare 4 and 9. Each has a loop and a low foot. The connection
  to the foot at 9 is thinner, so this grouping is less secure.
* Compare 5, 10 and 11 with [lower positions 7, 1 and 2](sandarac.md).
  The sloping teeth, hook and loop on a stem recur under sin, waw
  and ṣād respectively. These are manual shape comparisons. The
  script reports the consequences of those choices.

## Checks outside this line

The middle strip shows the lower line at left, [view 46](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/770,2850,1690,510/1500,/0/default.jpg)
H1.5–8 at center, and [view 96](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f96/2530,950,1650,720/1500,/0/default.jpg)
at right. The existing common readings for H1.5–8 give the same noun
with different forms, particularly at ya. On view 96, line six of the
right page, I read **ميعه سايله** in ordinary Arabic between two
weight expressions. The occurrence there is several lines below the
sandarac passage. The intervening signs remain unresolved.

For independent usage see the Arabic edition of
[Scents and Flavors, printed p. 11](https://dhjhkxawhe8q4.cloudfront.net/library-of-arabic-literature-wp/assets/20240905133843/Perry-Scents-and-Flavors-Arabic-only-1.pdf#page=12),
the two paragraphs beginning بخور and ند in the middle of the page.
Both include ميعة سائلة. This checks the phrase as perfume vocabulary.
I have no evidence of direct copying between these recipes.

The bottom strip shows positions 2, 7, the extra cup, 4 and 9 from
left to right. The gloss, context and shape choices informed each
other. I leave the [common key](concordance.tsv) unchanged.

## Local reproduction

Run here with Python 3.10+ and Pillow. The coordinates in the table
are pixels from the left edge of the downloaded view 50 crop.
A dot in common46 marks the end of the four-letter comparison. Two
downloads of view 96 gave slight tonal differences in the strip
(mean absolute difference 0.66 on a 0–255 scale). Check the table
and visible alignment. The PNG bytes can vary.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fsSL "$base/f50/2480,2080,1700,665/1500,/0/default.jpg" -o "$d/spice50.jpg"
curl -fsSL "$base/f46/770,2850,1690,510/1500,/0/default.jpg" -o "$d/H.jpg"
curl -fsSL "$base/f96/2530,950,1650,720/1500,/0/default.jpg" -o "$d/liquid96.jpg"
python3 storax.py "$d" > "$d/readings.tsv"
diff -u storax.tsv "$d/readings.tsv"
echo "$d/storax.png"
```
