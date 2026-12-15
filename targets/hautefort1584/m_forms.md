# Two ways to write m on 208v

The [left page of BnF view 217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item)
gives *sa Majesté* across lines 5–6, *Vous scavés mieulx* on line 6
and *vous a pleu m’en mander* on line 8. The first and last phrases
require changing one sign label each. The second already had the
necessary signs. These readings use the existing value m for D and
the [earlier proposed m for gamma](f209v/README.md). Source gallica.bnf.fr / BnF.

## The upturned stroke

Compare all 26 examples of 8, D and gamma on lines 4–9. At 6.10 a
fine stroke runs from the waist of the loop toward a dark point at
upper right. The same feature appears in *moins* just below and in
the first of the two adjacent signs previously labelled 8 at 8.7–8.
The second has a diagonal through the letter, as at 6.12. The
[earlier transcription](f207-209/transcription_fable.txt) has 8 at
all five sites. The revised transcription gives these sequences.

| Start | Signs | Reading |
|---|---|---|
| 6.10 | gamma H 8 r W 7 | mieulx |
| 7.6 | gamma P a' f S | moins |
| 8.7 | gamma 8 L D 4 L a Q O | m’en mander |

All six signs with a dark point show it at all 75 settings below.
Their median point areas in pixels are 16 at 6.10, 14 at 7.6,
16 at 8.7, 14–15 at 9.6 (*Monsieur*), 27–28 at 9.12 (*Maugiron*)
and 17 at 9.28 (*fusmes*). Every other sign has median zero.
Two show occasional hits, 8.8 in 5 settings and 8.10 in 5–15.
The ranges cover two JPEG renderings of the same view, SHA-256
prefixes 3f1438d9e831 and 13077900883f. The measurements are
sensitive to compression. The settings repeat observations on the
same signs and were chosen after visual inspection.

On [207v.23–24](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
the corresponding six signs are gamma ^ q r W 7. This gives *mitulx*
with the proposed m. Reading *mieulx* there requires Q for q. The
short bar is unclear, so that earlier word remains marked.

## The plain loop

At 5.29 follow the line upward from the loop. It runs into the 9
of *de* at 4.31, one line above. There is no short diagonal through
the body like the one in the next 8 at 5.32. Compare the uncrossed
forms at 6.16 (*Monsieur*), 8.10 (*mander*) and 9.22 (*moi*).
The tip test alone cannot separate D from 8. The visual distinction
and a second occurrence of the entire title support D here.

| Passage | Signs | Result |
|---|---|---|
| 208v.5.27 through 6.2 | S G D 4 H 8 S K Q | samaieste |
| 209r.1.14–22, facing page | S 4 gamma G H Q S K 8 | sa[m]aieste |

## Reproduce

From this directory run the following with Python 3.10+, Pillow,
NumPy and OpenCV. The optional last argument saves a local comparison
sheet. With no arguments the script prints the sign runs using only
the standard library.

~~~sh
curl -fsSL 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/full/pct:50/0/default.jpg' -o /tmp/217.jpg
python m_forms.py /tmp/217.jpg /tmp/loops.png
~~~

For each centre (x,y), take the rightmost pixel below gray 100 in
x−7 to x+18, y−2 to y+6, using x if none qualifies. From that
column move 3–23 pixels right and 1–26 up from y. Take the largest
eight-connected dark component entirely inside the box, excluding
anything touching its edges. Use zero if none survives. Shift the
centre up to two pixels each way and repeat with gray values below
70, 90 and 110. The last two output columns give the median area
and the number of settings with area at least five pixels.
