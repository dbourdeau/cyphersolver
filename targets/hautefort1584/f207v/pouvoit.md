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
