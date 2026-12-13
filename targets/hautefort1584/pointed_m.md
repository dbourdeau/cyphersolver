# Three pointed loops in Hautefort’s March letter

I read **m** for the pointed loop at 160r.8.6, 161r.17.15 and
161r.17.23. Each stroke curls back at the bottom and rises to a
dark point on the right. The second hand uses this shape in
[*Monsieur*, *Maugiron* and *fusmes*](m_forms.md). Both hands also
use a plain loop for m. The manuscript label y covers one further
sign at [158r.25.1](f158r/README.md). That one has a fork and a
broad foot. Its proposed expansion stays uncertain.

| Site | Literal letters around y | Reading |
|---|---|---|
| [160r.8](f160r/decryption.tsv) | mes[y]e du long seiour | mesme |
| [161r.17](f161r-end/decryption.tsv) | mes[y]ement de | mesmement |
| 161r.17–18 | [y]arsei / le et de tholon | Marseile |

The project French word list allows *mesle*, *mesme* and *messe*
at the first position. At the second it gives only *mesmement*.
These share a root, so the second is a weak independent check.
The other hand writes `gamma 8 S gamma Q` in *lui-mesme* on
[209r.7](f209r/lines.tsv). I leave the different, [problematic
spelling on 208v.19](f208v/atendu.md) open.

The name supplies a check outside this root. The word list gives
no match at all for *?arseile*. With two l signs it gives only
*Marseille*. The manuscript has one. The last four signs across
the break are `8 H k Q`, exactly the *eile* in *pareilement* on
161r.20. Both words take a single l here. The following *Tholon*
and the [records of Captain Hercule](middle-leaves.md#captain-hercule-and-the-officer-at-carmagnola)
support the identification. There is no inserted l in the French.

## What the point distinguishes

[pointed_m.py](pointed_m.py) checks every first-hand y and all D
and 8 forms on the two lines in question. It also uses all 26
positions from the [earlier test](m_forms.py) on 208v.4–9.
I widened the earlier search area to include the longer rising
arms and used a fixed box relative to hand-selected centres.
The earlier method of locating the right edge missed both points
on 161r at these centres. The new measurement was chosen after
inspecting the images.

For each centre take x offsets 9 through 36 and y offsets −27
through 7. Record the pixel area of the largest eight-connected
dark component clear of the edges, or zero. Move the centre up
to two pixels each way on both axes and use grey cutoffs 70, 90
and 110. These 75 settings test sensitivity on a single scan.

| Sign | Minimum, median, maximum area |
|---|---|
| 160r.8.6 | 18, 22, 28 |
| 161r.17.15 | 34, 42, 53 |
| 161r.17.23 | 53, 60, 66 |
| Fork at 158r.25.1 | 0, 0, 0 |

The six second-hand gamma signs all retain at least nine pixels.
All 29 D and 8 signs across both hands have median zero. The 8
at 160r.8.4 reaches 29 in some settings, so a single large area
cannot identify the form. JPEG rendering may affect the counts.
The proposed replay prints [m] at the three pointed loops and
still shows [tt?] at the fork. The original keys are unchanged.

## Reproduce

Run from this target with Python, NumPy, OpenCV, Pillow and curl.
Without a directory the script only checks the signs and vocabulary.
The comparison image is pointed-m.png. Source gallica.bnf.fr /
Bibliothèque nationale de France, Français 15567, views
[164](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item),
[166](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f166.item),
[167](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
and Français 15568, [217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).

~~~sh
d=$(mktemp -d)
for v in 164 166 167 217
do
    book=btv1b90639282
    if [ "$v" = 217 ]; then book=btv1b9063927n; fi
    curl -fsSL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/$book/f$v/full/pct:50/0/default.jpg" -o "$d/$v.jpg"
done
python pointed_m.py "$d"
python hooks.py
~~~
