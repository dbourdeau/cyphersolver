# Labdanum beside the storax group

> [Later comparison](concordance.md) revises the view 72 parallel. The view 24 reading of sandalwood remains unchanged.

Paris, BnF Arabe 2764, [view 24, right page](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f24/2600,1530,1650,650/1500,/0/default.jpg).
Proposed readings by minimumnz with OpenAI Codex GPT-6, 13 December 2026.

Two bands on this page let us check three proposals from the
[earlier resin lists](resins.md). I read the selected passage approximately as

> لادن وميعة و[ورق آس؟] يابس وصندل وكندر

“Labdanum and storax and [myrtle leaves?], dried, and sandalwood and
frankincense.” The middle item is the least certain. The unnumbered
text immediately before Q1 and Q2 supplies لادن and يابس respectively.
The [table](ladan.tsv) counts the 21 intervening and following signs
right to left. It stops after the proposed *kundur*. There is more
writing below.

## A check on the first sign of H1

On [view 46](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/770,2850,1690,510/1500,/0/default.jpg)
the first three signs of H1 are a cross, a 3 and a crossed staff.
The last two suggest د ن. On view 24 look directly to the right of
the first pair of slanting strokes in Q1. I read the looped form as
ordinary lam-alif followed by dal and nun. Both passages continue
with the same six shapes, giving وميعة و. Q1.2–6 also repeats E1.1–5
on view 72. The next ingredient differs between Q1 and H1.

This supports the proposed **word** لادن in H1. The cross could stand
for the two letters لا together. Q1 supplies no second instance of that
cross, and the script table on view 69 gives me no secure value for it.
For the spelling with dal compare the [discussion of the resin name,
p. 53](https://jjar.huji.ac.il/jjar/publications/incense-sheba-jerusalem-temple#page=12).

## A tentative division across the page

The two pairs of slants at Q1.6–7 would be the conjunction and the
first letter of ورق. Q1.8 has an angular lower end compared with the
usual loop on the ra sign. Reading Q1.9 as qaf instead of nun has
[precedents](witnesses.md). The plus at Q1.10 supplies alif. Q1.11
has a comb with a descending loop. I tentatively read sin from the
faint letter below and the fit with [آس, myrtle, in Lane](https://www.arabic-english-dictionary.com/content/01_a/160_aws).
The handwritten يابس at the right of the following line would then
qualify the preceding item. Neither the word division nor the last
two consonant assignments are independently established.

## Two comparisons with fewer assumptions

* Q2.1–5 gives **وصندل** directly with the previous common values.
  In [E4.5–8 on view 72](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f72/765,1860,1570,730/1500,/0/default.jpg)
  the second and fourth signs of the proposed noun are different.
  Keep E4 provisional. Q2 gives no reason to assign those variants
  nun and lam generally.
* Q2.6–10 gives **وكندر**. Compare [D1.1–5 on view 62](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f62/2410,2800,1550,470/1500,/0/default.jpg).
  Both use a 2-like form between the wave and the 3. The last signs
  differ, a stem with a loop in Q2 and a double loop in D1. Both
  already have proposed ra values.

## Reproduce

Run `python -B ladan.py | diff ladan.tsv -` to check the transcription
against the earlier labels and letter assignments. The visual labels
were chosen with knowledge of the proposed words and the pale annotations.
The check tests consistency. It cannot establish accuracy. To inspect the
positions and the earlier comparisons locally with Pillow, use these
Gallica details.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f24/2600,1530,1650,650/1500,/0/default.jpg" -o "$d/Q.jpg"
curl -fLsS "$base/f46/770,2850,1690,510/1500,/0/default.jpg" -o "$d/H.jpg"
curl -fLsS "$base/f72/765,1860,1570,730/1500,/0/default.jpg" -o "$d/E.jpg"
curl -fLsS "$base/f62/2410,2800,1550,470/1500,/0/default.jpg" -o "$d/D.jpg"
python -B ladan.py "$d" > "$d/check.tsv"
diff ladan.tsv "$d/check.tsv"
echo "$d/ladan.png"
```
