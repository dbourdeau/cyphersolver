# The lower arm of X in capitaine and three other words

Hautefort twice calls Beauregard *capitaine*. In both places an X with
a long falling stroke occurs where the title requires p. The three
other X-flat labels in this letter have the same low ending. The
[earlier visual inventory](f209r/x-controls.tsv) distinguished four
of these from ordinary X. The [later comparison](tall_j.md) included
*s’apelle*. Here I measure the space inside the hook at the end of
the stroke. A pronounced return leaves room between the strokes.

| BnF view | Folio.line.sign | Edited word | Median gap in pixels | Range |
|---|---|---|---:|---:|
| [215](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item) | 207r.12.5 | s’apelle | 0 | 0–0 |
| [216](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item) | 208r.24.24 | capitaine | 0 | 0–0 |
| [217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item) | 208v.3.28 | capitaine | 0 | 0–14 |
| 217 | 208v.10.17 | apoincter | 0 | 0–15 |
| 217 | 209r.3.25 | aprendre | 1 | 0–5 |

The 37 ordinary X signs in this comparison give medians from 4 to 14.
They include every ordinary X in the five lines above and on 209r.
On 208v.3 the two other Xs, in *au Roy* and *adjouxta*, give 11 and
9. On 209r.3 those in *d’adventure* and *pourrois* give 11 and 9.
The low medians support reading p at all five sites with the previously
proposed word divisions. The first gives *sapele* before editorial
doubling of l. The last skips a deletion between *nd* and *re*.
Compare also the [independent account of Beauregard](f208r/README.md#captain-beauregard)
and the [other hand’s noun apoinctement](tall_j.md#the-low-right-arm-of-x).

## How to check

Run `python x_arms.py` here to check the inventory. With Pillow and curl,
run `python x_arms.py /tmp/hautefort` to obtain the half-size BnF views,
write x_arms.png and print the sheet index, folio, line, sign, type,
number of usable measurements, minimum, median and maximum. The
[proposed replay](f209v/replay.py) prints [p] and the frozen replay
retains [X-flat].

At each recorded centre, take ink 3–30 pixels to the right and from
5 pixels above to 27 below. Keep the largest eight-connected component
as the main stroke. From two rows above the centre to 25 below, measure
the white run from a pixel of this component to the next ink on that
row, requiring the latter to be at least 11 pixels right of centre.
Use the widest such run, zero if none. Ignore windows with no ink.
Repeat at grayscale cutoffs 120, 160 and 200, centred and displaced
two pixels in each cardinal direction. All 43 second-hand sites have
15 measurements. The ranges show that individual settings can mislead.

## Counterexamples and scope

* The overwritten 209r.21.21 has median zero too. Its underlying shape
  is uncertain. It is excluded from both groups and remains unresolved.
* The final 13 crops repeat all first-hand sites from the earlier
  X comparison. On [161r.4](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
  both the proposed p of *apoinctement* and the u of *du* at sign 27
  give zero. The latter has a visible hook. The method can miss it.
  No first-hand reading changes.
* The sites were classified visually before measuring them. The window
  and statistic were chosen after looking at the crops. Neighbouring ink
  can supply the right endpoint. This checks a specific feature of the
  five proposed readings and does not validate a general classifier.

Source gallica.bnf.fr / Bibliothèque nationale de France.
