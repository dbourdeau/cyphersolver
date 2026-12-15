# Entendre across the turn from 207v to 208r

Alexandre offers to explain more if Lesdiguières will decide to
consider the proposal. The left page ends *resouldre d’i en-* and
the right begins *-tendre, il lui en parleroit*. The word was
already proposed in the edition. The change here is to read the
last sign of 207v as L (n) and remove the conjecture marks.

[View 216](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item) ·
[Detail at the gutter](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/3430,5790,920,365/max/0/default.jpg) ·
[Parallel passages on 208v](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).
Source gallica.bnf.fr / BnF, Français 15568.

## Withhold the final sign

Without using the prose readings, find every six-sign run giving
`e?tend` under the existing second-hand key. Allow any second sign.
The script includes runs across lines and pages.

| Start | Eight signs | Literal result |
|---|---|---|
| 207v.25.30 | 8 ? q Q f 9 O Q | e?tendre |
| 208v.1.3 | Q L q 8 f 9 r S | entendus |
| 208v.3.1 | 8 L q Q L 9 O 8 | entendre |

Both parallels use L. The project's French lexicon allows *entendre*
and *estendre* for the eight-letter pattern. Beck's earlier
[transcription](beck/transcription.tsv) labels the final two signs
alike, so it is worth checking e as well as n and s.

## Compare the surviving strokes

The gutter hides the end of the descending stroke. A curved top and a
short stroke rising from the lower left are visible. On the last three
lines I compared every other sign assigned n, s or e in key_hand2.json.
This includes 1 under its frozen value s, although the edition reads
it as b in *bien*. The four L examples rank first by median similarity.

| Location or group | Median correlation |
|---|---:|
| 207v.24.20, *en* before *doneroit* | 0.750 |
| 207v.23.18, *bien* | 0.747 |
| 207v.25.5, *moien* | 0.706 |
| 207v.23.4, *infanterie* | 0.679 |
| Highest of fifteen e signs | 0.623 |
| Highest of five frozen s signs | 0.613 |
| Other two n signs, f and 2 | 0.507 each |

Use the half-size view, 4821 × 3401. Each template covers y2960–2991.
Start at x1978, 1980 or 1982 and stop before x1996, 1998 or 2000.
For each of the nine strips, translate the reference point (1993,2976)
to within eight pixels in each direction of the control centre.
Take the maximum normalized, mean-subtracted correlation, then the
median across the nine strip settings. Individual ranges overlap.
The crop choices and word were known in advance of this comparison.
The missing part of the stroke cannot be reconstructed from it.

Run here with Python 3.10+, OpenCV and curl. Without a JPEG argument
the script checks only the text and lexicon, using the standard library.

~~~sh
curl -fsSL 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/full/pct:50/0/default.jpg' -o /tmp/216.jpg
python entendre.py /tmp/216.jpg
~~~

The page counts include the divided word on each page. The joined
edition counts it once, using the same whitespace count as before.
The earlier masked test on lines 1–11 of 207v is unchanged.
