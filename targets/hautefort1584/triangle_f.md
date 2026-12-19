# One proposed f in each hand

At [161v.9](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f168.item)
read *d’en fere fere ou avoir d’autre*. The repeated verb is causative,
“to have more made”. At [207v.9](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
read *après plusieurs préfaces et adjurations*. Larry Beck [proposed the
latter phrase](beck/reading.md). Both conjectures were visible before this check.

| Location | Signs | Literal frame |
| --- | --- | --- |
| 161v.9.25–32 | b Q O 8 triangle-loop Q n 8 | fere_ere |
| 207v.9.18–25 | 3 O Q triangle-loop G S3 8 S | pre_aces |

The missing sign has a small angled head at upper left, a dark right
stem and a much wider loop turning left at its foot. The [earlier
transcription of 207v](f207v/read_final.txt) took it for a dotted
oval (O2). Compare the much shorter O2 on 207v.22.14. The mark inside
that oval is isolated. In the target sign it joins the top of the stem.
The first-hand transcription previously used a question mark at 161v.9.29.
Both literal replays now show the shape label. Only the proposed replays
supply f. No entry in either key changes.

## Textual checks

With the indicated word boundaries, the project's French lexicon allows
13 initials in *–ere*. Only *prefaces* fits *pre–aces*. The initial f
also gives the same word as the four signs immediately before it on 161v.
There the r is O. On 207r.19.9 the established b for f is followed by
exactly Q n 8, the other spelling of this sign sequence. Eight literal
instances of *fere* occur within single lines across the two hands.
The [Eure inventory for Lyre](https://archives.eure.fr/ark%3A/26335/kz7tx6w32phb)
also records *fere fere* in an undated repair account among later
documents. This is a usage parallel only.

## Comparing the strokes

Reuse the strip in [the earlier bowl comparison](bowl.md). Count rows
containing dark ink in a 17 × 38 strip at the right stem. Each range
covers 75 combinations of three cutoffs and offsets up to two pixels
on each axis. The four previously proposed f signs have a more open
return. The test measures the stem only. In particular it cannot
distinguish every other long stem or establish a letter on its own.

| Signs | Rows |
| --- | ---: |
| 161v.9.29 and 207v.9.21 | 38 and 37–38 |
| Four earlier bowls | 38 |
| Two forks | 16–32 |
| g labels at 160r.9.23 and 207r.2.35 | 18–34 |
| O2 at 161v.1.1 and 207v.22.14 | 12–23 |

The image sheet follows this order. Positions include dividers. The
strip origins were chosen by eye. The readings depend on the proposed
word divisions and the visual grouping across two hands. This is a
retrospective comparison. Source gallica.bnf.fr / Bibliothèque nationale
de France, Français 15567 and 15568.

From targets/hautefort1584 with Python, Pillow and curl installed run

~~~sh
d=$(mktemp -d)
for v in 166 168 215 216 217; do
    ark=btv1b90639282
    if [ "$v" -gt 200 ]; then ark=btv1b9063927n; fi
    curl -fsSL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/$ark/f$v/full/pct:50/0/default.jpg" -o "$d/$v.jpg"
done
python triangle_f.py "$d"
python f161v/replay.py --proposed
python f209v/replay.py --folio f207v --proposed
~~~
