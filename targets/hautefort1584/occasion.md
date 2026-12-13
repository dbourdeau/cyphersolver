# The hooked foot in *occasion*

The [November translation](f161/reading_en.md) already proposed *occasion
de se doubter*. The [second hand](f209r/lines.tsv) supplied the sign
comparison. In all three passages below, the f-shaped sign has an open
upper curve and a long stroke returning left at the foot. In the four
other f labels on 160r, 161r and 161v the pen forms a triangle at the
crossbar. One of those four, [160r.4.24](navarre.md), also has a short
return. A return alone would be insufficient.

| Start of word | Signs | With the proposed cc |
|---|---|---|
| [160r.11.19](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f166.item) | P hookfoot 4 S H 5 L | occasion |
| [161r.12.27](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item) | 5 hookfoot 4 then S H 5 L on line 13 | occasion |
| [209r.8.20](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item) | P hookfoot 4 S H w L | occasion |

All three sequences agree in all five positions outside the
two o signs. On 161r I read *Or si tant est qu’il i ait occasion de
se doubter de l’Espaignol*. The exact number of c’s is editorial.

## The lower curve on 160r

The [detail at 11.22](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f166/6920,3910,680,330/680,/0/default.jpg)
had been labelled D, giving m. The pen returns farther left at the
bottom than at the top. This also happens in the S of *cause* on
line 10. In the D of *mesme* on line 8 a small lower loop sits well
to the right. I now read S in *Voire i auroit occasion de…*. Both
first-hand rows also had f, giving n with the frozen key. The revised
replay marks the hooked form separately.

The [comparison](f160r/loops.py) includes all 34 S and D labels on
the page. It measures the left edge of the bottom 32% of the ink
minus that of the top 32%. Negative means the foot extends left of
the head. Distances below are in pixels on the half-size scan.

| Position | Word | Half-size range | Full detail rescaled |
|---|---|---:|---:|
| 4.12 | advertisement | 10 to 27 | 10 to 27.5 |
| 8.3 | mesme | 3 to 24 | 3 to 24 |
| 9.1 | Montpelier | 0 to 15 | 0 to 14.5 |
| 11.22 | occasion | −4 to −3 | −3.5 to −3 |
| 16.7 | [combatte](f160r/README.md#the-third-sign-in-combatte) | 18 to 26 | 18 to 26.5 |
| 18.23 | entendement | 9 to 16 | 7.5 to 16 |

Seven of the 28 other S signs give negative offsets at all six
thresholds. None of the five D signs do. A library stamp overlaps
9.1. Faint strokes can break up, especially at lower thresholds.
The script takes the connected component with most ink in the central
square after smoothing. The thresholds and measurements were chosen
after inspection. The crops at two sizes show the same manuscript.
The repeated word and shape together motivate the correction.

## Reproduction

Run `python occasion.py /tmp/hautefort-occasion` from this directory
with Pillow and curl. The script checks all f and hookfoot labels on
the three first-hand faces and the comparison at 209r.8.21. In
`occasion.png` the four controls are above the three compared signs
in table order. Centres were selected manually. Run
`python f161v/replay.py --folio f161r --proposed` to see the proposed
expansion in brackets. Both frozen keys are unchanged.

With NumPy, OpenCV, Pillow and curl installed, run
`python f160r/loops.py /tmp/hautefort-occasion`. This writes
`loops-160r.png` with the revised labels and prints the measurements
at grey thresholds 165, 180, 190, 195, 200 and 205.

Source gallica.bnf.fr / Bibliothèque nationale de France, Français
15567 and 15568. Retrospective comparison by minimumnz with OpenAI
Codex using Brice Dudout’s keys and the earlier readings.
