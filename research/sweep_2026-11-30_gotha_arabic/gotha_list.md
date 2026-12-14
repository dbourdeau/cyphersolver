# A plain Arabic counterpart to 32 signs on Paris view 69

Gotha Ms. orient. A 1299, fol. 34v, and Paris BnF Arabe 2764, views 69–70.
Comparison by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
[Position table](gotha_list.tsv) · [Replay](gotha_list.py)

The list on [Gotha 34v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_074.tif/full/full/0/default.jpg)
is in ordinary Arabic. It supports the [previous Paris reading](https://github.com/minimumnz/cyphersolver/tree/afffe9a6278047b72214bd851e0d9a92f5ea87ab/research/sweep_2026-11-30_gotha_arabic)
of the [two sign lines C1 and C2](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f69/2430,2930,1850,392/1500,/0/default.jpg).
The two middle items exchange places. After that exchange, 31 of 32
positions agree with the previous proposals, including the last
unresolved position of the first word group. The earlier proposals
include context-dependent readings.

## Locating the same passage

Start six lines down from the top of the Gotha text, just above the
circle, x 150–990 and y 1020–1165. I read, with word breaks supplied,

> نوي لبخ ومقل ازرق وسندروس وحصا لبان ذكر وميعة

Approximately “labakh fruit stones, blue bdellium, sandarac, grains of
male frankincense and storax”. The first group is tightly written.
The initial dots and the division of حصا لبان merit a second reading.
The ingredient names are historical terms. No botanical species is inferred.

* Before the list, both copies mention writing a circle on the head,
  then rosewater and musk. Compare [the prose on view 69](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f69/2540,1990,1650,1510/1500,/0/default.jpg)
  with the lines above the Gotha list.
* In both, the fifth item **وميعة** is in ordinary script. It supplies
  an end boundary and is excluded from the score. Paris continues
  in ordinary Arabic, with a table of scripts intervening before
  [the passage resumes on view 70](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f70/2630,750,1550,1100/1500,/0/default.jpg).
  Compare the reference to a second door and the [circle with its nine-letter top line](sherds.md#a-control-for-the-direction-of-reading-on-34v)
  in Gotha.

## The alignment

| Paris positions | Earlier Paris trial | Gotha item | Gotha word group |
| --- | --- | --- | --- |
| C1.1–6 | نوي لبخ | 1 | نوي لبخ |
| C1.7–13 | وسندروس | 3 | وسندروس |
| C1.14–21 | ومقل ازرق | 2 | ومقل ازرق |
| C1.22–23 and C2.1–9 | وحصا لبان دكر | 4 | وحصا لبان ذكر |

The three conjunctions remain at item boundaries. The sole discrepancy
is C2.7, where the 3-shaped sign gives dal and I see a dot above the
corresponding Gotha letter, suggesting dhal. The same sign occurs
inside sandarac at C1.10 with dal in both copies. Keep the two readings
visible even if normalizing the word *dhakar*.

The new evidence bears on several earlier uncertainties. It supports
kha at [C1.6](kernels.md), waw at [C1.14](concordance.md), mim at
C1.15 and qaf at C1.16. The other three occurrences of the same
*flag* shape in C give nun. The Gotha list supports these particular
word readings without supplying a reliable graphic distinction.

## Check against all 24 orders

The script keeps each Gotha item intact, inserts waw between items and
counts exact positional matches with no gaps. It uses the earlier
Paris convention for final ya and unmarked alif. A question mark
scores zero. The table retains the dal/dhal distinction.

| Paris values | Assigned | Gotha order | Best order 1,3,2,4 | Next best |
| --- | ---: | ---: | ---: | ---: |
| Unanimous on at least two other views | 21 | 11 | 20 | 13 |
| Most other views, ties blank | 28 | 15 | 26 | 15 |
| Common key | 29 | 16 | 27 | 16 |
| Previous proposals | 32 | 17 | 31 | 19 |

For the first two rows, omit all of view 69 from the concordance's
*earlier* column. Count each other view once per shape and candidate
letter, even if the letter recurs. A view with competing readings
can support both. The strict row discards every disputed shape.
The last row uses the concordance's *proposed* column plus the
subsequent C1.6 proposal from the Paris-only comparison. The script
also reports scores with dhal folded to dal.

This is a retrospective check. I had seen the Paris readings before
transcribing Gotha, and the earlier Paris comparisons influenced one
another. Removing a view from the counts cannot remove that influence.
The numbers rank arrangements of the four proposed items. They do
not establish a chance probability or a general decipherment of the
separate inscriptions on sherds.

## Reproduce

Run `python -B gotha_list.py` to check the TSV and print the scores.
For a local comparison sheet use Pillow and the following commands.
Red labels mark the starts of the four groups and the line break.

```sh
d=$(mktemp -d)
curl -fLsS 'https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_074.tif/full/full/0/default.jpg' -o "$d/74.jpg"
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f69/2540,1990,1650,1510/1500,/0/default.jpg" -o "$d/intro.jpg"
curl -fLsS "$base/f69/2430,2930,1850,392/1500,/0/default.jpg" -o "$d/C.jpg"
curl -fLsS "$base/f70/2630,750,1550,1100/1500,/0/default.jpg" -o "$d/after.jpg"
python -B gotha_list.py "$d"
echo "$d/gotha_list.png"
```
