# A barred curl on both faces of Medici 733

On folio 741, the scribe twice drew a rounded stroke opening to the left, with a short bar above it. One copy occurs at recto line 19, position 5. The other is across the sheet at verso line 9, position 2, outside the repeated passage that first drew attention to the recto sign. Both the curl and its bar are darker on the face being read. The second occurrence supports keeping this shape distinct when testing keys. Its sound or meaning remains unknown. [Florence archive record](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)

The three copies of the surrounding recto passage put different signs in the corresponding place. At r9.22 the opening points upward and there is a bar above it. At r19.5 the opening points left and the bar is visible. At v8.12 reverse ink overlaps the curl and a separate overbar is uncertain. A more angular sign at r15.1 also opens left and carries a bar, but its horizontal arms meet at a squared end. An independent model reading of the paired images grouped r19.5 with v9.2 before seeing the proposed match. [Earlier three-way comparison](three-way.tsv)

| Accepted family | Newly assigned positions | Diagnostic strokes |
| --- | --- | --- |
| Left-open curl with an overbar | r19.5, v9.2 | Single rounded lobe, open at left, separate bar above |
| Seven with two overbars | r14.25 | Both bars persist above the top stroke, as at v8.28 and r22.30 |
| Upright on a horizontal base with two dots below | r17.22 | Horizontal projects on both sides of the upright, dots stacked immediately below |
| Right-open bracket with an underline | v8.25 | Two arms on the same upright, third stroke separate below, as at r7.25 |

These additions bring coverage to **805 of 1,110 positions** in 90 families, with 512 of 692 positions classified on the recto and 293 of 418 on the verso. Of the 305 still open, r3.19 probably matches the dotted upright. Its second apparent upright is stronger on the reverse. At r5.21 and r23.28 the upper and lower marks resemble each other, but a stroke crosses the lower mark at r5.21. Neither comparison adds an assignment. [Machine-readable additions](folio-check.tsv)

## What precedes the loop with two ticks below?

Seven of the eight catalogued occurrences follow an upper-left corner. In three examples the corner carries a rising curl (r4.16, r15.8, v9.26). Three corners are plain (r15.26, v5.27, v14.19). At r11.21 the corner carries a small angular seven. The eighth loop, v2.7, follows a full-size seven with a detached bar at v2.6. Its top extends left from a descending stroke at the right. On r11.21 the large corner descends at the left and the small seven sits *above* it. The distinction survives comparison with the reverse.

The exception rules out requiring this particular corner before every instance of the loop. Whether the adjacent shapes encode separate values is still open. The eight were collected in part by looking for matching pairs, so seven in eight is a description of this transcription and should not be used to estimate a frequency for the remaining manuscript. [Corner observations](corner-check.tsv) · [Original concordance](concordance.tsv) · [Earlier additions](further-shapes.tsv)

## Reproduce from the archive scans

Download the scans with the existing script. The upper panel of each pair shows the numbered face and the lower panel shows the aligned opposite face. The original and 800-position editions remain available for the published solver trials.

```sh
sh fetch-scans.sh
python inspect_signs.py . curl.png r19.5 v9.2 r9.22 v8.12 r15.1
python inspect_signs.py . marks.png r14.25 v8.28 r17.22 v3.5 v8.25 r7.25
python inspect_signs.py . loop.png v2.6 v2.7 r11.21 r11.22
python inspect_signs.py . eight-loops.png --family r15.9
python sign_stream.py --latest > latest.tsv
```
