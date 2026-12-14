# Three incense passages in Paris, Arabe 2764

minimumnz with OpenAI Codex GPT-6, 13 December 2026. Research note for
the [Gotha survey](README.md). The strongest result is a recurring
sequence consistent with **لبان**. The text has faint interlinear
letters. This is a reconstruction with a reading aid in the manuscript.

[Gallica 67](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f67/full/max/0/default.jpg)
has **two** sign passages on the right page (A, B).
[Gallica 69](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f69/full/max/0/default.jpg)
has another near the bottom right (C), opposite the table of scripts.
Numbers here count views, not folios. Compare [de Sacy, p. 291](https://archive.org/details/bub_gb_tNivq4w3_EAC/page/291/mode/1up)
on the use of a special alphabet for fumigants. He gives no key there.
The discovery of two more samples makes it possible to test the suggestion
in the survey using the Paris copy alone.

## The alignment

Read right to left. The [table](incense.tsv) numbers signs from one
within each band. The names describe shapes, not Arabic letter names.
Inspect the pale letters above A1 and B2 and **below** C2. At C2 the
uprights, the bowl and the following letters suggest the sequence
ا ل ب ا ن د ك ر. Some dots and letter boundaries are uncertain. Starting
from the repeated plus in positions 2 and 5, compare the following runs.

Band | Positions | Shapes in reading order
---|---|---
A1 | 6–11 | eye plus arch box plus flag
B2 | 3–11 | eye plus arch box plus flag three wave bow
C2 | 1–9 | eye plus arch box plus flag three wave tail

The preceding pair and bolt in B2 also occur at **the end of C1**.
This gives ten consecutive matching shape labels across a line break
before the final loop differs. A1 has humps instead of the bolt. The
common core gives *alif, lam, ba, alif, nun*. Separating the initial
alif from the next word gives *lubān*. The following three signs fit
**دكر** (compare standard ذكر). The trade expression [لبان دكر](https://lawyeregypt.net/قانون-رقم-127-لسنة-1955-فى-شأن-مزاولة-مهنة-الص/)
also occurs in an Egyptian list of commodities. This helps with word
division but supplies no historical key.

## Selected readings with gaps

- **A1–2** … عود و[…]ا لبان […] — “… aromatic wood [possibly oud] and
  […] frankincense […]”. The three first shapes are teeth, pair, three.
  The proposed waw and dal recur in other lists. The first letter is
  less secure. The following pair would be the conjunction again.
- **B, middle** … و[حصا؟] لبان دكر […] — “… and [grains of?] male
  frankincense […]”. Compare **حصا لبان** in a [Persian formulary](https://ablibrary.net/book_content/b/17607/206).
  The initial two consonants and the exact sense of the compound are tentative.
- **C1–2** … و[سندروس؟] […] و[حصا؟] لبان د[كر؟] […] — “… and
  [sandarac?] […] and [grains of?] male frankincense […]”.
  Compare the [resin name](https://parsianjoman.org/wp-content/uploads/2020/05/Comparative-Dictionary-of-Arabic-Persian-...-1.pdf#page=171).
  At C1.8–13 the two combs bracket flag, three, tail, pair. Using
  the B values for nun, dal and waw gives **?ند?و?** with matching
  outer letters. Sin is suggested by the faint writing and the word
  fit. Reading tail as ra in C2 also fills the gap in **سند?وس**.
  This is one joint hypothesis. Neither use of tail independently proves
  the other.

These excerpts leave most of the surrounding text open. The two
columns of [mechanical output](incense.tsv) retain unknowns. The base
already includes conjectures. The trial adds eye = ṣād, bolt = ḥāʾ and
tail = rāʾ. Shape grouping is provisional, especially for looped signs,
isolated strokes and the transitions to plain writing. The pale letters
might be later annotations. No date or authorship is assigned to them.

## Which alphabet?

On the opposite page of view 69, find the pale **قلم آخر** before
a plus and a three-sided box near the bottom. Counting tentatively in
ordinary Arabic alphabetical order gives a plus at 1, box at 2,
3-like form at 8, loop at 10 and comb at 12. These fit alif, ba,
dal, ra and sin. This is a partial check only. Sign boundaries and the
remainder of the alphabet need testing.

By contrast, the [view 70 table](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f70/2700,600,1600,580/1500,/0/default.jpg)
headed *ʿalā abjad* starts with a hooked form and teeth where a direct
application of this trial would require plus and box. Its fourth position
under dal is unlike the 3-like sign. Do not transfer the trial to the
[third writing](sherds.md) or the numeral-like strings at Gotha 106r–v.
The material within one manual can use several different notations.

## Replay

Run `python incense.py` here to recompute all the rows, compare them with
the deposited table and test the recurring spans. A slash in the source
separates signs interrupted by ordinary writing. The replay checks
internal consistency, not the accuracy of the manual transcription.
To inspect the numbered shapes use Pillow and the following commands.
No scans are distributed here.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f67/2520,1290,1550,640/1500,/0/default.jpg" -o "$d/A.jpg"
curl -fLsS "$base/f67/2520,2250,1550,650/1500,/0/default.jpg" -o "$d/B.jpg"
curl -fLsS "$base/f69/2430,2930,1850,392/1500,/0/default.jpg" -o "$d/C.jpg"
python incense.py "$d"
echo "$d/incense.png"
```

The sheet places each index below its shape. Use the unmarked files
for checking faint annotations. Credit Bibliothèque nationale de France,
Arabe 2764, via Gallica.
