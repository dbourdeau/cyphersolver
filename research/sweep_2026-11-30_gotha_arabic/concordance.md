# Comparing the ingredient lists across twelve Paris views

BnF Arabe 2764, comparison by minimumnz with OpenAI Codex GPT-6,
13 December 2026. [Combined table](concordance.tsv) · [Replay](concordance.py)

## A correction on view 72

I now favor **صندروس ومقل ازرق**, “sandarac and blue bdellium”, at
E4.5–18. My [earlier trial](resins.md) read *ṣandal* (sandalwood) at
5–8 and left an unexplained sin at 10. Reading the fourth letter as ra
instead of lam makes 9–10 the last two letters of *ṣandrūs*. The next
waw at 11 introduces the second resin.

Compare these passages right to left. A question mark means a sign
with no value in that column. The middle column applies the same
[common key](parallels.py) throughout. The last column includes **only
previous** contextual proposals, before this comparison.

| Positions | Common | Earlier |
| --- | --- | --- |
| [C1.8–21, view 69](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f69/2430,2930,1850,392/1500,/0/default.jpg) | سندروس؟؟نلازرق | سندروس؟مقلازرق |
| [D1.7–20, view 62](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f62/2410,2800,1550,470/1500,/0/default.jpg) | صندروسو؟قل؟زرن | صندروسومقلازرق |
| [E4.5–18, view 72](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f72/765,1860,1570,730/1500,/0/default.jpg) | ص؟د؟وسومنلازرق | صندلوسومقلازرق |

D1 and E4 agree in 8 of 14 shape labels, 8 common readings and 13
earlier readings. **The 13 agreements depend on contextual choices.**
C1 and E4 agree in 9 labels, 9 common readings and 11 earlier readings.
C1 uses sin where the other two suggest ṣād.

Two specific gaps can be tested by covering one passage at a time.

* At the fourth position, C1.11 and D1.10 both give ra under the
  common key, from different shapes. The staff at E4.8 ends in a
  short upturn. It lacks the tall arch seen at Q2.5 in the
  [view 24 sandalwood passage](ladan.md). I propose ra here locally.
  Q2 still reads صندل. The similar staff label has other proposed
  values elsewhere.
* At the seventh position, D1.13 and E4.11 both have a pair of
  slants giving waw. C1.14 has two more upright strokes between
  the comb and a dark blot. I propose waw for this pair as well.

A separate comparison suggests **شعر اسد**, “lion hair”, at E4.20–25.
Compare [K2.1–6 on view 33](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f33/2560,2160,1650,1160/1500,/0/default.jpg).
Four shape labels and five common readings agree. The first sign
at E4.20 has a descending left stroke like the brush at K2.1.
Its lower loop is unclear. I propose shin there, keeping the
original label *teeth* and its usual reading ayn visible. This is
the weakest of the three changes.

## Scope and checks

The concordance merges six transcription tables by band and index.
It checks that repeated entries agree on coordinates and shape,
and lists their source files by stem. The earlier column also
includes the separately argued G2.3 and H1.1 readings. The proposed
column changes only the three positions described above.

The 342 positions in 28 selected bands have 45 shape labels. The
common key leaves 23 positions blank. Contextual proposals supply
15 of those and change 13 other values. Eight positions still have
no reading. These are counts of assignments, **not** a decipherment
rate. For instance the label *flag* has 22 proposed nuns and eight
qafs. An assigned value may still give an unintelligible word.

The script compares all same-length spans across distinct Gallica
views, skipping line breaks and marked gaps of ordinary writing.
The four scores count matching labels, common readings, earlier
readings and revised readings, in that order. Unknowns never count
as matching letters. The 1,183 pairs of length 14 include overlapping
windows. The top two common scores (10 each) start one and two signs
later in the C1/E4 alignment. Of 16,342 pairs of length six, 24 share
exactly five common readings. These results describe a search of
previously selected material in one copy. Neither overlapping windows
nor the revised scores provide independent confirmation.

## Reproduce

Run `python -B concordance.py` to check the committed table and print
the comparisons. Use `python -B concordance.py --emit` to regenerate
the TSV on standard output. For the five Gallica details discussed
above, use Pillow and the following commands. The sheet repeats E4
to show the two comparisons separately. Red numbers mark the three
proposed changes.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f69/2430,2930,1850,392/1500,/0/default.jpg" -o "$d/C.jpg"
curl -fLsS "$base/f62/2410,2800,1550,470/1500,/0/default.jpg" -o "$d/D.jpg"
curl -fLsS "$base/f72/765,1860,1570,730/1500,/0/default.jpg" -o "$d/E.jpg"
curl -fLsS "$base/f24/2600,1530,1650,650/1500,/0/default.jpg" -o "$d/Q.jpg"
curl -fLsS "$base/f33/2560,2160,1650,1160/1500,/0/default.jpg" -o "$d/K.jpg"
python -B concordance.py "$d"
echo "$d/concordance.png"
```
