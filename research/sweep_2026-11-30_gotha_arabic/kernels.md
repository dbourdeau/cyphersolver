# Two incomplete phrases on Paris views 67 and 69

BnF Arabe 2764. Comparison by minimumnz with OpenAI Codex GPT-6,
13 December 2026. This tests gaps left in the [concordance](concordance.md).
The five trials below remain separate from its shared key.

## A tree name split between two kinds of writing

On [view 67, B1](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f67/2520,2250,1550,650/1500,/0/default.jpg)
start at the capped hook near the left margin, at x 267, y 189.
Read three dark signs to the left. I take the last group beyond
them as ordinary **لبخ**. The dot over the final letter is faint.
On [view 69, C1](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f69/2430,2930,1850,392/1500,/0/default.jpg)
start at the crossed staff after the introductory Arabic.
Here all six positions are included in the sign transcription.

| In reading order | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| B1 signs then ordinary writing | ? | و | ي | ل | ب | خ? |
| C1 shared key | ن | و | ي | ل | ب | ? |
| Trial | ن | و | ي | ل | ب | خ |

The four middle letters agree before filling either gap. Only the
two signs for waw and ya have the same shape labels on both lines.
The proposal is **نوى لبخ**, “stones of the labakh fruit”, with
final ya normalized to alif maqṣūra. Compare the historical
[botanical entry 1274, لبخ](https://najafdesertlibrary.com/book/عمدة-الطبيب-في-معرفة-النبات/v/1/p/340),
which describes stones inside the fruit. The entry supports the
combination of words. It supplies no cipher values.

**نوى بلح**, “date stones”, would require reversing the values
of the arch and the box at C1.4–5. Those shapes occur in the same
order in the repeated [frankincense group](incense.md). That counts
against the date reading even without deciding the last letter.
The test depends on the segmentation and on reading the end of B1
as ordinary script. In particular the proposed kha at C1.6 has
a different shape from the two bolts read as kha on views 33 and 44.

## How far can we carry the first letter?

There are four three-sign windows ending in وي under the common key.
Two are the passages just compared. The other two give useful checks.

* [A1.19–24, view 67](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f67/2520,1290,1550,640/1500,/0/default.jpg)
  begins with the same three labels as B1. Trying nun gives نوي سرو.
  Compare [سرو in Lane](https://www.arabic-english-dictionary.com/content/12_s/103_srw).
  “Cypress seeds” is possible. The following ba at A1.25 is
  unexplained and there is no certain word boundary.
* G2.1–3 gives نوي too. The proposed [raven name](raven.md) instead
  takes position 3 as ḥāʾ. The three-letter match alone is insufficient.

The capped hook also occurs at B2.14. Forcing nun gives حناقري at
B2.13–18. I cannot verify a division of this string. Keep B2.14 open.

## A competing use of the other hook

On view 67, A2.1–7 gives و؟يع؟ين. The other three windows ending in
يع all have mim first, in E1, H1 and Q1. The loop at A2.2 resembles
the one tentatively read as mim at [B3.1](witnesses.md). This suggests
**وميع؟ين**. One possible completion is **وميعتين**, “and two kinds
of storax”. The [Lisān al-ʿArab entry on ميعة](https://ar.wikisource.org/wiki/لسان_العرب_:_مور_-)
distinguishes liquid and dry forms. It does not establish this dual.

This is the weakest completion. A2.5 has a loop at its foot, unlike
the straight staff proposed as ta at P1.6. Both A2.5 and C1.6 were
called *hook* in the original transcription. The lower stroke of C1.6
turns back without forming a closed loop. Giving
both signs the same value would cost one of the proposed readings.
The alternatives are left visible in the replay.

## Reproduce

Run `python -B kernels.py` to list the matches in the common column,
using the line and plain-text breaks from the concordance. It also
prints the results of forcing each proposed hook value elsewhere.
The two endings were selected after inspecting the text. Agreement
with this small sample is exploratory. The Arabic next to B1 is
entered by hand. For the numbered crops run the following with Pillow.
Red numbers show local proposals. The images come from Gallica.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f67/2520,1290,1550,640/1500,/0/default.jpg" -o "$d/A.jpg"
curl -fLsS "$base/f67/2520,2250,1550,650/1500,/0/default.jpg" -o "$d/B.jpg"
curl -fLsS "$base/f69/2430,2930,1850,392/1500,/0/default.jpg" -o "$d/C.jpg"
curl -fLsS "$base/f46/770,2850,1690,510/1500,/0/default.jpg" -o "$d/H.jpg"
curl -fLsS "$base/f22/805,1300,1660,640/1500,/0/default.jpg" -o "$d/P.jpg"
python -B kernels.py "$d"
echo "$d/kernels.png"
```
