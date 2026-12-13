# Two forms of *pouvoit* on adjacent lines

On [view 216, left page](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
Alexandre says much could be hoped for from the enterprise, and a long
series of wars could follow. Compare the two verbs in the [sign rows](lines.tsv).

| Line and position | Signs | Literal |
|---|---|---|
| 15.17–23 | 3 5 X r P ^ K | pouuoit |
| 16.19–25 | 3 5 X r w ^ K | pouuoit |

The first sign on each row of the table has a lower hook swinging down and
back to the left. Compare the flat foot of z in *cela* on line 16. The
unresolved z-or-3 on line 15 is a 3. Beck also [recorded 3](../beck/transcription.tsv).
The two fifth signs P and w both give o under the frozen key.

## Local check

The upper row of the comparison image generated below shows every 3
and z on lines 14–16, in order. Measure the vertical span of dark ink
in an 18 by 48 pixel strip. Vary the centre horizontally by up to two
pixels each way and the grey threshold from 120 to 200 in steps of 20.
The ranges below cover all 25 settings. The centres were selected by
eye. At 14.28 the strip is shifted four pixels left because a descending
stroke from the next sign intrudes at lower right. Wider strips picked
up that stroke, giving a misleading height of 33. The visible hook and
the parallel verb are the main evidence.

| Sign | Ink height in pixels |
|---|---|
| 14.6, 3 | 37–40 |
| 14.10, z | 18–22 |
| 14.28, z | 16–19 |
| 15.17, disputed | 32–36 |
| 16.6, 3 | 32–36 |
| 16.15, z | 19–23 |
| 16.19, 3 | 36–39 |

## The phrase between the verbs

Beck's line 16 gives *paricela*. Between the raised loop of X° and
the small diamond there is another sign. Its stroke curves down into
a low loop and rises to a separate dark point on the right. Compare
the lower row of the image, showing 2.20 (*compagnie*), 3.29 (*demanda*),
12.27 (*main*), 13.21 (*tellement*) and 16.13. The clearest parallel
for the rising stroke is 3.29. Compare the [pointed m on 208v](../m_forms.md).
The X° also begins *part* at 24.14. Reading gamma as m gives
*par-m-i cela*. The literal replay retains [gamma].

For the expression compare Montaigne's *j’estois parmy cela si poisant*
in [De l’institution des enfans](https://hyperessays.net/gournay/book/I/chapter/25/).
The spelling varies. The translation takes the phrase here to refer
to the course of the enterprise. The precise connection is interpretive.

Run [pouvoit.py](pouvoit.py) from this folder with Python and Pillow.
The second argument writes the two rows locally.

```sh
curl -fsSL 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/full/pct:50/0/default.jpg' -o /tmp/216.jpg
python pouvoit.py /tmp/216.jpg /tmp/pouvoit.png
```

## Where the two t’s meet

At [207v.16.25–26](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/2860,4350,1140,500/max/0/default.jpg)
I originally transcribed K K. The first sign has the extended loop seen
at the end of *pouvoit* one line above. The second has a plain descender.
Compare the barred descender three places to its right. Read **K q**,
as in [Beck’s transcription](../beck/transcription.tsv) under his labels
t Q. Both signs give t. The reading *pouvoit tirer* is unchanged.

I found this discrepancy by looking for identical adjacent signs.
Run `python alternation.py` from the target directory. The script uses
the frozen keys, counting only single letters. It compares consecutive
occurrences of each letter within a physical line. Distance counts
all sign columns, including dividers. The expected column gives the
mean if the signs for each letter were shuffled among its positions
on that same line. For n occurrences with counts c for each sign,
the repeat probability is the sum of c(c−1) divided by n(n−1).

| Hand | Distance | Pairs | Identical signs | Expected |
|---|---:|---:|---:|---:|
| First | 1 | 48 | 4 | 16.51 |
| First | 2 | 171 | 32 | 73.67 |
| First | 3 | 217 | 71 | 96.79 |
| First | 4 or more | 1229 | 734 | 730.65 |
| Second | 1 | 55 | 2 | 19.04 |
| Second | 2 | 221 | 14 | 78.27 |
| Second | 3 | 256 | 47 | 92.49 |
| Second | 4 or more | 1540 | 512 | 578.39 |

Both hands tend to vary signs at short distances. The pattern also
appears for e alone. At distance two in the second hand, 8 of 120
pairs repeat a sign against 49.84 expected.

The two remaining adjacent repeats in the second hand are the
[z shapes before *portées*](../f207r/escus.md) and the
[r shapes after *particulièrement*](../f208v/README.md).
Both are in gaps. The calculation counts them as ordinary letters
to test that interpretation. It cannot decide whether the first
pair is code 22 or supply its value. The counts describe an edited
transcription and include uncertain key assignments. They give a
way to locate signs worth checking. Changes require evidence from the scan.
