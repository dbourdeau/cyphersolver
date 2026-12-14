# Ingredients on both pages of Paris view 71

BnF Arabe 2764 and Gotha Ms. orient. A 1299. Proposed readings by
minimumnz with OpenAI Codex GPT-6, 13 December 2026.
[Sign positions](seeds.tsv) · [Replay](seeds.py)

## Two ordinary Arabic lists

* On [Gotha 31r](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_067.tif/full/full/0/default.jpg),
  line six toward the left, I tentatively read **ونوي خروب ونوي لبخ**,
  “and carob seeds and labakh stones”. Check the dot above the first
  consonant of خروب. For the name see [Ceratonia, Arabic names](https://www.plantnames.unimelb.edu.au/Sorting/Ceratonia.html).
* On [Gotha 37r](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_079.tif/full/full/0/default.jpg),
  near the left end of line one, I read **وريش نسر ونوي لبخ**,
  “and vulture feathers and labakh stones”. Compare the first six
  signs on [Paris G1](resins.md) and the beginning of [C1](gotha_list.md).

These give vocabulary parallels. I have no evidence that either is
the same entry as Paris view 71. I retain the undotted final ya of نوي
as ي in comparisons to the sign table.

## The left page of [view 71](https://gallica.bnf.fr/ark:/12148/btv1b110024829/f71.item)

Read the last four signs of S1, then the first three of S2.
The first three shapes match the opening of C1. The angular sign at
the end of S1 and the long loop starting S2 are the weak points.

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1–2 with [earlier values](parallels.py) | ن | و | ي | ? | ? | و | ب |
| Carob trial | ن | و | ي | خ | ر | و | ب |
| View 67 A1.19–25 with [local nun](kernels.md) | ن | و | ي | س | ر | و | ب |

Carob explains the last ba on A1. It costs a change at A1.22 where
the comb reads sin twice in the [matched sandarac group](gotha_list.md).
The earlier **نوي سرو** (cypress seeds) agrees through position six
and leaves ba unexplained. Keep both candidates. The angular sign in
S1 differs from the comb, so S1 cannot establish a new value for it.
A long loop could also be confused with the drop used for mim.

The next five signs S2.4–8 remain open. After ordinary writing
apparently reading عتيقه, start S2b at the double stroke.

* S2b.2–7 gives **قشر بيض** (eggshell) with the same local qaf
  for flag as [K1.1–6](parallels.md). The ra has a different shape.
  Reading the next four as نعام (ostrich) by analogy would require
  both an unexplained oval for nun and a tee for alif. I leave them open.
* S2b.12–14 and S3.1–5 suggest **ولبان دكر** (and male frankincense).
  Seven signs carry over. The last resembles a capped jay, which we
  previously tried as nun elsewhere. Compare the loop with the last
  pin of K3 on view 33 before accepting ra here.

## Right page, first pair in the crop

R1 and R2 flank an ordinary waw. The faint writing above the dark
signs appears consistent with **زعفران وزنجبيل** (saffron and ginger).
The same wedge starts each word. R1 needs ra at the long loop, as in
the carob trial, and alif for the short stroke as proposed at D1.17.
Compare pole at P2.6 for fa. R2 needs jim at the M shape, different
from the proposed angle in T1. These are contextual readings. The
two long loops cannot independently prove one another.

## Checks against older proposals

The script uses the [342 positions](concordance.tsv) with the five
[kernel trials](kernels.py), keeping breaks at ordinary writing and
line ends. Among 169 seven-sign windows, A1.19 alone agrees with six
letters of نوي خروب. The next best has three. Among 193 six-sign
windows, A1.19 matches all six of نوي سرو and K1.1 matches all six
of قشر بيض. Neither spice matches more than two letters anywhere.
Among 146 eight-sign windows, K3.4 and H1.9 match ولبان دكر.
The words were chosen after seeing the pages. These counts measure
recurrence, not statistical confidence. Shape assignments themselves
are judgments. No shared values or earlier tables changed.

Run `python -B seeds.py` to check the transcription and print the
comparisons. For the optional Pillow sheet, red numbers restart at
each selected run in R and S. Coordinates are in the downloaded crops.

```sh
d=$(mktemp -d)
g=https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299
for i in 67 79; do
  curl -fLsS "$g"_0"$i.tif/full/full/0/default.jpg" -o "$d/got$i.jpg"
done
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f67/2520,1290,1550,640/1500,/0/default.jpg" -o "$d/A.jpg"
curl -fLsS "$base/f71/2400,470,1750,630/1500,/0/default.jpg" -o "$d/R.jpg"
curl -fLsS "$base/f71/780,760,1660,680/1500,/0/default.jpg" -o "$d/S.jpg"
curl -fLsS "$base/f33/2560,2160,1650,1160/1500,/0/default.jpg" -o "$d/K.jpg"
python -B seeds.py "$d"
echo "$d/seeds.png"
```
