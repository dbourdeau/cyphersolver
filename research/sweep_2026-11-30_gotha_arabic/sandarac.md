# Sandarac with letters written above the signs

BnF Arabe 2764. Reading by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
[Alignment](sandarac.tsv) · [Comparison script](sandarac.py)

On [view 50](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f50/2480,2080,1700,665/1500,/0/default.jpg)
look at the right end of the lower sign line. I read the small letters
above the signs from right to left as **و ص ن د ر و س و**,
“and sandarac and …”. The dotted nun above the wedge and the
teeth of sin above the long diagonal help fix the spacing.

Compare [view 62](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f62/2410,2800,1550,470/1500,/0/default.jpg),
D1.6–13. All eight letters agree with the existing
[common column](concordance.tsv). This includes the two conjunctions.
I found the gloss while reviewing short runs of detached ink marks
on the scans, already knowing the [proposed word](concordance.md).
This is a retrospective comparison. The date and authority of the
gloss are unknown.

The spelling with ṣād gains support. Transferring the signs is risky.
At 2 both rows have a loop on a stem. At 3 compare the dark wedge
with the crossed flag, and at 5 compare the low cross with the bow.
At 1, 6 and 8 view 62 consistently has two strokes. View 50 has
two short hooks and then a wider cup at 8, where the division from
the following marks is less secure. The labels describe these forms
locally. I have left the key unchanged.

On [view 96](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f96/2820,555,1600,600/1500,/0/default.jpg)
the first ordinary line ends its opening group with **وصندروس**
just before two strokes. I tentatively read the whole group as
**ومقل ازرق وصندروس**, “and blue bdellium and sandarac”.
The first noun has indistinct pointing. This would give the order
on [Gotha 34v](gotha_list.md), reversed relative to D1.
The adjacent cipher remains open.

## Reproduce locally

Run here with Python 3 and Pillow. The sheet shows views 50, 62 and
96 from top to bottom. The first two strips have numbered ticks.
Coordinates refer to the downloaded JPEGs before cropping or scaling.
The script aligns manual readings and checks the table via the diff below.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fsSL "$base/f50/2480,2080,1700,665/1500,/0/default.jpg" -o "$d/spice50.jpg"
curl -fsSL "$base/f62/2410,2800,1550,470/1500,/0/default.jpg" -o "$d/D.jpg"
curl -fsSL "$base/f96/2820,555,1600,600/1500,/0/default.jpg" -o "$d/first96.jpg"
python3 sandarac.py "$d" > "$d/readings.tsv"
diff -u sandarac.tsv "$d/readings.tsv"
echo "$d/sandarac.png"
```
