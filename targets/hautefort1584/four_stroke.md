# The first letter of avoir, f. 161v line 9

At [9.35, between X and r](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f168/3970,2090,370,240/max/0/default.jpg)
a thin diagonal rises from the left arm of the cross to the head of
its stem. A second trace descends from the blot above X, crossing the
first. Compare the faint triangle in the next line, 10.5 in *d’autre*.
Read 4 here. The first-hand key gives a for 4 and g for +.

| Folio and line | Signs | Key output |
| --- | --- | --- |
| 160v.2.1–5 | 4 X P H O | auoir |
| 160v.13.6–10 | 4 X P H O | auoir |
| 161v.9.35–10.2, earlier | + r 5 H O | guoir |
| Same, revised | 4 r 5 H O | auoir |

The other two examples use different signs for u and o. They attest
the word, while the shape comparison supports the initial. I retain
the question mark on the preceding second *fere*.

## Check the stroke

Use [view 167](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
and [view 168](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f168.item)
of BnF Français 15567. From targets/hautefort1584 with Pillow installed run

~~~sh
d=$(mktemp -d)
for v in 167 168; do
  curl -fsSL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f$v/full/pct:50/0/default.jpg" -o "$d/$v.jpg"
done
python four_stroke.py "$d"
python f161v/replay.py | diff - f161v/decryption.tsv
~~~

The sheet four-stroke.png shows every 4 and + in 160v.1–5, 161r.1–6
and 161v. The target is the second tile of the final row. The first
two blocks were checked after choosing the comparison on 161v. I
could see both the images and the proposed readings throughout.

I marked the intersections by eye. For nine columns left of the stem
the script tests rising lines at five slopes and thirteen heights.
For each pixel on the line it measures how much darker it is than
the darker of two pixels displaced diagonally by two pixels each
way. It takes the median over columns, then the highest median over
lines. A comparison with the upper background alone had also picked
up the horizontal strokes of crosses and was discarded.

| Group | Count | Score at marked point | Range with one-pixel shifts |
| --- | ---: | ---: | ---: |
| Other 4 signs | 36 | 11 to 144 | 7 to 144 |
| Crosses | 7 | −3 to 2 | −4 to 2 |
| 161v.9.35 | 1 | 13 | 10 to 13 |

These are grey-level differences on the downloaded JPEGs. Changing
the diagonal offset to three pixels drops the target to 4. There
is little room between the diagonal, the stem and the descending
trace. Treat this as support for a visual judgment. No new blind
test or change to the key is implied.
