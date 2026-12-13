# Three hooks after l

The [first hand](hooks.md) uses a steep hook in *seulz* and twice
in *Huguenotz*. The second hand has two examples labelled bs and a
shorter one labelled small-v. All three follow W (l). Look at the
contrast on [207r.5](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item).
Two signs apart, 22 starts horizontally and 24 descends to the right.
Reading both as *qui* would give *qu’ilqui*. The steep form gives
*qu’ilz*, with Ségur and Calignon as the likely pair.

| Position | With the steep hook read as z | Other evidence |
|---|---|---|
| 207r.5.24 | qu’ilz i | Two travellers on lines 3–4. The next diamond gives adverbial y. The [auxiliary](f207r/escus.md#did-the-writer-group-the-two-z-shapes) is unresolved. |
| 207r.24.28 | gentilzhom·es | *Plusieurs* immediately before, *de son parti* after. The last two signs are on line 25. The edition doubles m. |
| [208r.12.3](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item) | ilz | Compare *ceux de leur parti*, [*estoient*](f208r/README.md#a-cancellation-in-estoient) and *menacés*. |

I print z for the plural ending in all three. The exact choice between
s and z remains editorial. The [earlier reading](beck/transcription.tsv)
gave i at the two sites on 207r and n at the third. The same plural
ending accounts for all three contexts. It could be specific to l.
For *plusieurs gentilzhommes* compare [Henri IV, volume III](https://archive.org/details/recueildeslettre03henr),
OCR line 8326. The spelling check uses the [five OCR files](mais.md#reproduction).

## Measuring the diagonal

From the target directory with curl, Pillow, NumPy and OpenCV, run

~~~sh
d=$(mktemp -d)
python hooks.py "$d"
python arches.py "$d"
python plurals.py "$d"
grep -hiowE 'gentil[sz]?hom+m?es|ilz|ils' "$folder"/*henr_djvu.txt | tr A-Z a-z | sort | uniq -c
~~~

The last command uses the separate OCR folder. Both *ils* and *ilz*
occur, as do *gentilshommes* and *gentilzhommes*. The OCR contains
editorial text. These examples only test whether the spellings occur.

The red pixels in plurals.png show the measured component at grey
cutoff 185. In an 80-pixel square at half scale, take the component
of over 60 ink pixels whose centroid is closest to the centre.
Compute the Pearson correlation of column and row over its pixels,
with rows increasing downwards. A strong positive correlation means
the ink runs down to the right. The three columns below use different
cutoffs on the same scans.

| Signs | 175 | 185 | 195 |
|---|---:|---:|---:|
| Eight *qui* controls, maximum | .52 | .18 | .18 |
| 207r.5.24 | .63 | .63 | .62 |
| 207r.24.28 | .87 | .87 | .86 |
| 208r.12.3 | .90 | .89 | .88 |

Controls include all four v signs on 207r and the four from 208r
already in hooks.py. At 185 the 22 first-hand low hooks range from
−.35 to .53 and the eight steep ones from .43 to .93. These ranges
overlap. The script can pick a fragment (161r.12.1) or include a
neighbour (161v.5.25). All three disputed hooks separate from the
eight second-hand controls at each cutoff. This comparison is
retrospective. The shape supports the distinction from *qui* and
the context supplies the plural. The sign columns and frozen key
stay unchanged. Only the proposed replay assigns z.

Source gallica.bnf.fr / Bibliothèque nationale de France, Français
15567 and 15568. Comparison by minimumnz with OpenAI Codex GPT-6.
