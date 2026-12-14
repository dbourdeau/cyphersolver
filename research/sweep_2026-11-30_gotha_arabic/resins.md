# Feathers and resins in the Paris treasure manual

> [Later comparison](concordance.md) favors sandarac at E4.5–10. The earlier trial below is preserved.

Follow-up by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
BnF Arabe 2764. The [earlier trial](incense.md) used Gallica views 67
and 69. Views 46, 62 and 72 provide more comparisons for the alphabet
used in lists after *bukhūr*. Some lines carry Arabic letters in paler ink.
The lists concern substances used in the rituals described in the book.
These readings do not establish the meaning of the cave drawings.

[Sign positions, old output and revised readings](resins.tsv) ·
[Replay and local comparison sheet](resins.py)

## A line with a reading aid

On [view 46, right page, foot](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/2460,2980,1650,524/1500,/0/default.jpg),
read **below** the signs from right to left. The small letters give a
particularly useful run. My division of G1 is

> ريش نسر وكركي وغراب

“Feathers of an eagle, a crane and a crow.” The bird identifications are
approximate. Compare the entries for *nasr* and *kurkī* in the
[Rasūlid Hexaglot, col. A](https://altaica.ru/LIBRARY/midturk/Golden%20%28ed.%29_The%20King%27s%20Dictionary.%20The%20Ras%C5%ABlid%20Hexaglot%20%28OCR%29_2000.pdf#page=191).

The same stem with a loop at the foot occurs at **1, 6, 9 and 14**,
each time over ra. The two angular signs at 2 and 11 give ya. At 8
and 10 the same wave gives kaf, a useful check on the earlier *dakar*
trial. Two slanted strokes at 7 and 12 divide the three birds with
*waw*. The first sign at 13 is assigned ghayn from the small letter
and context. The related form in E and H suggests ayn instead.
G2, the short return line, yields نويي mechanically and stays open.
This is a reading of an annotated line. The date and hand of the
annotations are unknown.

## A recurring seven-sign group

[View 46, left, upper part](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/770,975,1670,475/1500,/0/default.jpg)
has a short annotated line, I1. It suggests **ومقل ازرق**. Compare
the historical term *al-muql al-azraq*, “blue bdellium”, in
[Levey, p. 36](https://aikamuna.org/snowgrouse/Books/Medieval%20Arabic%20Bookmaking.pdf#page=36)
and the Arabic list in [al-Nuwayrī, vol. 11, p. 263](https://www.masaha.org/book/view/3080/page/263).
The following comparison excludes the conjunction.

Band | Positions | Shape sequence in reading order
---|---|---
I1 | 2–8 | drop rake arch plus wedge bent flag
E2 | 8–14 | drop flag arch plus wedge bent rake
E4 | 12–18 | drop flag arch plus wedge bent rake
C1 | 15–21 | blot flag arch plus wedge bent rake
D1 | 14–20 | staff rake arch slash wedge bent flag

The two E occurrences are identical under this transcription. In I and
D the two proposed qafs have their shapes in reverse order relative to E.
This is evidence for reading the two positions together, though the coarse
label *flag* also covers likely nuns. A universal replacement of flag with
qaf would break **لبان**. The undotted wedge is tentatively zay and the
longer bent form ra. D has a single slant in the fourth position where
one would expect a plus. It is the weakest of the five matches.

## Readings of the selected runs

The following divisions are interpretive. Arabic is lightly normalized.
The table keeps the exact letter proposals, including ه for final ة.
Each ellipsis in brackets marks an unresolved part of the selected signs.

- **D1**, [view 62, right, foot](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f62/2410,2800,1550,470/1500,/0/default.jpg).
  وكندر و[صندروس؟] و[مقل أزرق؟] — “and frankincense, [sandarac?]
  and [blue bdellium?]”. The first word after waw uses a 2-like form
  for nun. D1.7–12 gives ṣād where C1.8–13 has sin, then the same
  proposed *n-d-r-w-s*. Here the loop at D1.10 is the bow form from
  B2.11. The parallel supports the earlier reading of C1 without
  resolving whether the initial difference is spelling or transcription.
- **E1–2**, [view 72, left](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f72/765,1860,1570,730/1500,/0/default.jpg).
  ميعة ولبان دكر ومقل أزرق وعود — “storax, male frankincense, blue
  bdellium and aromatic wood.” Compare [ميعة in Levey's glossary](https://aikamuna.org/snowgrouse/Books/Medieval%20Arabic%20Bookmaking.pdf#page=65).
  The lam ends E1 and the ba starts E2. The last three signs require
  a local ayn but support the earlier proposal of *ʿūd* at A1.
- **E3–4**, a second list lower on that page.
  بلبان دكر و[صندل؟] […] ومقل أزرق […] — “with male frankincense,
  [sandalwood?] […] and blue bdellium […]”. The first sign of E4 is
  dal followed by the wave and the longer loop. E4.6 and 8 need
  exceptional values for *ṣandal*, and the following sin is unexplained.
- **H1**, [view 46, left, foot](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/770,2850,1690,510/1500,/0/default.jpg).
  […] وميعة ولبان دكر — “[…] and storax and male frankincense.”
  H1.5–16 repeats the E1–2 sequence with a dark block in place of
  the box and a different final loop. The first three signs give ?دن.
  Reading the cross as a lam-alif ligature would produce لادن
  (labdanum). No second instance of that ligature has been checked.

## Reproduction and limits

Run `python -B incense.py` and `python -B resins.py` in this directory.
The second table contains 118 additional positions plus seven revisited
from C. The old column applies the earlier trial to the new shape labels.
The extended column adds proposed shape values. The local column exposes
14 individual choices, including five changes from nun to qaf. No local
choice propagates to the earlier table. The assertions test that the data
reproduce the proposed words. The manual grouping, glosses and dictionary
comparisons entered the analysis together, so this is not a blind test.

For numbered strips run the following with Pillow installed. View the
unaltered files for the faint letters. The C crop is in the earlier note.
Images courtesy of the Bibliothèque nationale de France, Gallica.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f62/2410,2800,1550,470/1500,/0/default.jpg" -o "$d/D.jpg"
curl -fLsS "$base/f72/765,1860,1570,730/1500,/0/default.jpg" -o "$d/E.jpg"
curl -fLsS "$base/f46/2460,2980,1650,524/1500,/0/default.jpg" -o "$d/G.jpg"
curl -fLsS "$base/f46/770,2850,1690,510/1500,/0/default.jpg" -o "$d/H.jpg"
curl -fLsS "$base/f46/770,975,1670,475/1500,/0/default.jpg" -o "$d/I.jpg"
python -B resins.py "$d"
echo "$d/resins.png"
```
