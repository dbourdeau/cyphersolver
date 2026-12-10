# The two loops in Castillo’s proposed landing day

At r.4.7, the fourth sign in the proposed *cinco*, the upper loop closes in both recto reproductions. Among the twelve recto signs traditionally grouped as 8, this is the only one with two enclosed areas in both images at each of the 40%, 45% and 50% contrast levels tested. The printed verso supplies a counterexample to using two loops alone as a letter value. It has two enclosed areas both in the proposed *c* of *causa* (v.12.18) and in the second *a* of *cavallo* (v.2.16). The contextual reading of the landing day still depends on a different, unique sign at the start of the word. [Colour recto, PDF p. 60](https://www.archivonacional.go.cr/web/educativo/catalogo_pacifico.pdf#page=60) · [Publisher’s recto](https://journals.openedition.org/caravelle/docannexe/image/672/img-1.png) · [Publisher’s verso](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png) · [Printed plates, PDF pp. 33–34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33).

## Compare the twenty signs

The full-line verso reader used one graphic label for v.12.18 and the ordinary 8 at v.12.13. In a separate check, a fresh reader saw all twenty examples in shuffled order, with no locations or words, and was asked specifically whether the upper stroke closed. It classified the date sign (P) and the *causa* sign (B) as clearly closed, fourteen as open and four as doubtful (A, M, R, T). This repeats the earlier visual check. The native-pixel measurements below test how much of the distinction survives reproduction and threshold choice. Multiple renderings show the same manuscript.

| Site | Working reading | Continuous-tone plate, thresholds with two enclosures (out of 11) | Second reproduction |
|---|---|---:|---|
| r.4.7 (P) | Fourth letter of proposed *cinco* | 8 | 4/11 on the separate recto plate |
| r.7.5 (R) | Ordinary 8 in *Española* | 5 | 1/11 on the separate recto plate |
| r.11.18 (D) | Ordinary 8 in the proposed vessel unit *toneladas* | 0 | 1/11 on the separate recto plate |
| r.20.7 (Q) | Ordinary 8 in *Honduras* | 2 | 4/11 on the separate recto plate |
| v.2.16 (A) | Second *a* in *cavallo* | 6 | Two areas of 94 and 39 pixels in the printed scan |
| v.12.18 (B) | *c* in the second *causa* | 7 | Two areas of 62 and 16 pixels in the printed scan |
| v.12.13 (M) | *a* in *recaudo* | 6 | One area of 13 pixels in the printed scan |
| v.5.16 (T) | *a* in *poblados* | 6 | One area of 23 pixels in the printed scan |

The date sign first passes at 40% on both recto plates. At that same threshold two verso signs pass, B and M. None of the eleven threshold settings on the primary images isolates just P and B. On the one-bit printed verso only A and B have two enclosed areas. Thus the binary scan distinguishes B from M, the example in the same line, while also closing the loop of the earlier ordinary *a*. The landing date remains *[?cinco] de [?março]*. These counts measure which pockets of paper remain surrounded by ink when a reproduction is thresholded. They do not measure the probability of a letter value.

## Reproduce

Save the three linked continuous-tone images at native size. For the colour recto, extract the 566 × 796 JPEG from the exhibition catalogue. For the one-bit verso, extract PDF page 34 of the Mena García scan. Run from the repository root with Pillow and Poppler.

~~~sh
pdfimages -f 60 -l 60 -j catalogue.pdf /tmp/castillo-plate
pdfimages -f 34 -l 34 -png mena.pdf /tmp/castillo-print
python targets/castillo1527/verso_collation/eight_forms.py \
  /tmp/castillo-plate-006.jpg img-1.png img-2.png /tmp/castillo-print-000.png
~~~

[Centres in native pixels](eight_forms.tsv) give all twenty sites and their counterparts in the second reproduction. The two recto JPEG/PNG plates have dimensions 566 × 796 and 537 × 729. The publisher’s verso is 530 × 735. The script rotates the 1700 × 1100 one-bit page 90° counterclockwise before sampling it. The SHA-256 digests of the colour recto, publisher’s recto and publisher’s verso respectively begin `4de102db9aa7`, `479c716d5ccd` and `f17fff48f34d`. The Mena García PDF digest begins `9d4c29aad1bd`.

At each centre the continuous-tone crop extends 13 native pixels left and right and 12 up and down. In grayscale the low and high anchors are the values at sorted indices ⌊0.02N⌋ and ⌊0.80N⌋. The eleven cutoffs run from 25% to 75% of that interval in 5% steps, assigning pixels at or below each cutoff to ink. The script takes the largest eight-connected ink component coming within six pixels of the centre. An enclosure is a four-connected area of paper fully surrounded by that component within the crop. The script prints the second-largest enclosure’s area at every threshold. A threshold passes when both enclosures contain at least two native pixels. For the one-bit verso the crop extends 19 pixels in each direction, the central radius is 11 pixels and the script reports all enclosure areas at the original binary cutoff. The eleven levels are sensitivity checks on one crop, not eleven independent observations. A second implementation reproduced the table from the images and coordinates.
