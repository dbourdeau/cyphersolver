# The last four signs of the bird list

Paris, BnF Arabe 2764, [view 46, right page, foot](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/2460,2980,1650,524/1500,/0/default.jpg).
Proposed reading by minimumnz with OpenAI Codex GPT-6, 13 December 2026.

The [first comparison](resins.md) stopped at **غراب** on the long
annotated line G1. Immediately underneath its left end are four more
signs, G2. I propose joining these to the last bird name.

> ريش نسر وكركي وغراب نوحي

Approximately “feathers of an eagle, a crane and a *nūḥī* raven”.
The small glosses under G1 do not extend to G2. Keep the division
between the two kinds of evidence when quoting this reading.

## One proposed change

Read G2 from right to left. The earlier labels were flag, pair, curl,
curl, giving **نويي**. Retain nun and waw, try ḥāʾ at **G2.3** and keep
the longer final stroke as yāʾ. This gives **نوحي**. The alternative
**نوبي** would require bāʾ where there is a zigzag. Compare the very
different flattened bāʾ immediately above at G1.16.

I considered the name after seeing the sequence. The exact phrase
**غراب نوحي** occurs in an [Egyptian bird list, row 219](https://www.eeaa.gov.eg/Uploads/Project/Files/20221211122056645.pdf#page=88)
and with final undotted ya in [Egyptian bird descriptions, PDF p. 8](https://www.cbd.int/iyb/doc/celebrations/iyb-egypt-birds-ar.pdf#page=8).
Both modern lists associate the name with the brown-necked raven.
Neither identifies the species meant by the manuscript. I have no
second manuscript reading of this line.

## What distinguishes the two zigzags?

The [measurements](raven.tsv) include every curl or bolt previously
labelled in G, H and B2. At a grey threshold of 150, G2.3 stands 60
pixels tall. The neighbouring G2.4 is 88 pixels tall and has a long,
nearly upright descending stroke. The two glossed yāʾ signs in G1
measure 93 and 88 pixels. The proposed yāʾ in *mayʿa* on the facing
page (H1.6) measures 86. G2.3 stays shorter at all five thresholds.
The closest comparison is within G2 itself because the two signs
sit side by side on the same line.

There is a counterexample to using height as a general rule.
On view 67, B2.13 (bolt) and B2.18 (curl) both measure 64 pixels.
Also, the short sign in G2 is narrower than any of the B2 bolts.
The image supports separating the two signs locally. The choice of
ḥāʾ relies on the bird name and remains conjectural. The earlier
transcription and shared key are unchanged.

## Reproduce

Run `python -B raven.py` to replay the single substitution with the
committed tables. For the image comparison, use Pillow and these
Gallica details at the specified width. Each red rectangle marks
the nearest eight-connected ink component at least 12 pixels in
both dimensions, by distance from its bounding box centre to the
earlier hand-marked coordinate. The sheet shows threshold 150.
The TSV also gives the results for 100, 125, 175 and 200.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f46/2460,2980,1650,524/1500,/0/default.jpg" -o "$d/G.jpg"
curl -fLsS "$base/f46/770,2850,1690,510/1500,/0/default.jpg" -o "$d/H.jpg"
curl -fLsS "$base/f67/2520,2250,1550,650/1500,/0/default.jpg" -o "$d/B.jpg"
python -B raven.py "$d" > "$d/check.tsv"
diff raven.tsv "$d/check.tsv"
echo "$d/raven.png"
```
