# The small arch before u

The sign at [207r.8.12](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item)
looks like a sloping roof with a hook turning **up** at the left foot.
Compare [207v.8.12](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
and [208v.6.22](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).
In an ordinary short diamond the lower left stroke generally turns down
toward the bottom point. The distinction is easiest to see on 207v.
The [earlier comparison](beck/transcription.tsv) gives i at both sites
on 207. All three previously had the label ^ in the collated rows.

In the original diamond comparison, five of those short forms immediately
precede a sign giving u under the frozen key. Here are all five.
Locations count signs from one within a line.

| Site | Earlier result | Reading now |
|---|---|---|
| 207r.5.10 | baiues, with 1 as b | Keep *[?bagues]*. This looks like the diamond in *depuis*. |
| 207r.8.12 | iuelque | *quelque peu de temps* |
| 207v.8.12 | esiuartes | *s’estant esquartés*, having drawn apart |
| 207v.20.7 | suiure | *suivre*, unchanged |
| 208v.6.22 | ce iuen est | *ce qu’en est* |

The three arches give q in different words, with both X and r for the
following u. Compare the separate T sign giving q before both of these
u signs in *cinquante* on 207r.6 and *que* on 209r.2. The reading
of *quelque* also uses B for *que*. See the [usage note on esquarter](f207v/README.md).
I use `arch` in the sign tables and [q] in the proposed replay. The
literal replay shows [arch]. The separate early test files are unchanged.

## Compare the shapes

Run `python arches.py` to check the inventory. With Pillow, run
`python arches.py /tmp/hautefort` to download the three half-size BnF
views if absent, write arches.png and report the closest matches.
The original sheet includes every ^, ^! and arch as first classified from 207r.1–14, 207v.1–10 and
208v.1–10, plus the *suivre* control. Labels give folio and line.sign.

For each of the five signs compare the other 39 at square widths 27,
31 and 35 pixels. Count ink below grayscale thresholds 100, 140 and
180 separately. Translate one bitmap up to ten pixels each way in
both axes. Keep the largest Dice overlap, twice the shared ink count
divided by the sum of both ink counts.

At width 35 and threshold 140 each arch picks another arch (scores
.758, .700 and .758 in page order). The three together pick another
arch in 4 of 9 comparisons at width 27, 7 of 9 at 31 and 8 of 9 at
35. Neither control ever picks an arch. The sign in *baiues* picks
207r.7.29 every time. Narrow crops and dark thresholds lose part of
the upturn. These are repeated measurements of the same images.
The examples and feature were selected after reading the passages.
The three glosses rest on the combination of shape and context,
and the proposed sign class awaits review.

Source gallica.bnf.fr / Bibliothèque nationale de France.

## The first sign on 207r.14

After *lui manda* at the end of line 13, the [first sign of line 14](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/5780,3890,1090,660/max/0/default.jpg)
has a short upturn at left and a long stroke sloping down to the right.
Compare the more upright stroke of the second sign on line 16 below it.
The [earlier transcription](f207-209/transcription_fable.txt) and our
previous table have a at 14.1. That gives *duil*. Taking it as the
arch in *quelque* gives `arch r H W`, or *qu’il*. The proposed replay
prints `[q]uil`. The frozen key leaves the arch open.

The same command now also writes arches-a.png. After the original
40 crops come the 23 places on 207r previously labelled a, in reading
order. Compare each of the 23 with all 62 other crops using the nine
settings above. At 14.1 the closest match is 208v.6.22 five times
and 207r.8.12 four times. No other a picks any of the three earlier
arches or the newly identified fourth one. To repeat with a displaced
centre, change (38,507) in the added coordinates by one unit on either
axis or both, equivalent to two pixels on the scan. Across the nine
centres including the original, the same two sites win 45 and 36 times
respectively. These are sensitivity checks. The conjecture *qu’il*
predates the measurements.

## Three short diamonds where the words suggest g

The diamonds in *[?bagues]*, *[?acompaigné]* and *[?grandeur]* all
give i under the key. The last one has [clear space above it on
208v.19](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/2010,4680,520,410/520,/0/default.jpg).
Compare the tall g in [*généraulx* on 208v.15](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).
On [207r.24](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/6530,5550,200,250/max/0/default.jpg)
the descender above the diamond comes from the preceding line.
The [jewels passage](f207r/escus.md) has the same problem.

Run `python diamond_words.py "$folder"` with the [five volumes of
Henri IV’s letters](mais.md#reproduction). For each of 105 short and
24 tall diamonds in the second hand, compare i and g in the same
surrounding letters. The script uses the sign rows without the
editorial word divisions, stops at page edges and omits windows with
unknowns or numeral codes. It counts matching strings in the OCR,
including notes, after dropping accents and spaces, taking v as u
and j as i. It repeats the test with the single 1 read as b.

With two signs on each side and the literal key, 71 short diamonds
favour i, four favour g, two tie and 28 lack a full window. Here
are all four that favour g. Counts are **i / g**. The last column
uses 1 as b, changing only the first row among these four.

| Site | Two each side | Three each side | Three with b |
|---|---|---|---|
| 207r.5.10 | sa_ue 1 / 10 | ssa_ues 0 / 0 | sba_ues 0 / 7 |
| 207r.24.8 | ai_ne 4 / 546 | pai_ned 0 / 11 | 0 / 11 |
| 207v.21.8 | lo_er 14 / 97 | plo_erl 1 / 0 | 1 / 0 |
| 208v.19.10 | la_ra 108 / 400 | tla_ran 0 / 11 | 0 / 11 |

The short test would damage *l’emploier* on 207v. Its one longer
match comes from *déploier*. In the other direction, both widths
prefer i at the tall diamond in *si généraulx*. Even the longer
matches can concern different words. Six of eleven `paigned` hits
contain `accompaigned`, and three of eleven `tlagran` hits contain
`tlagrandeurd`. The seven `sbagues` hits span four volumes. The one
with `sbaguesdu` continues with *duc*, so it gives no evidence about
the king’s property. Each of the three proposed g readings still
wins with any one volume removed at width seven using b. The readings
predate the test. I keep all three bracketed and retain the sign labels.
