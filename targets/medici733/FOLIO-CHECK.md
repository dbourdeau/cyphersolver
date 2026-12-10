# A barred curl on both faces of Medici 733

On folio 741, the scribe twice drew a rounded stroke opening to the left, with a short bar above it. One copy occurs at recto line 19, position 5. The other is across the sheet at verso line 9, position 2, outside the repeated passage that first drew attention to the recto sign. Both the curl and its bar are darker on the face being read. The second occurrence supports keeping this shape distinct when testing keys. Its sound or meaning remains unknown. [Florence archive record](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)

The three copies of the surrounding recto passage put different signs in the corresponding place. At r9.22 the opening points upward and there is a bar above it. At r19.5 the opening points left and the bar is visible. At v8.12 reverse ink overlaps the curl and a separate overbar is uncertain. A more angular sign at r15.1 also opens left and carries a bar, but its horizontal arms meet at a squared end. An independent model reading of the paired images grouped r19.5 with v9.2 before seeing the proposed match. [Earlier three-way comparison](three-way.tsv)

| Accepted family | Newly assigned positions | Diagnostic strokes |
| --- | --- | --- |
| Left-open curl with an overbar | r19.5, v9.2 | Single rounded lobe, open at left, separate bar above |
| Seven with two overbars | r14.25 | Both bars persist above the top stroke, as at v8.28 and r22.30 |
| Upright on a horizontal base with two dots below | r17.22 | Horizontal projects on both sides of the upright, dots stacked immediately below |
| Right-open bracket with an underline | v8.25, since withdrawn | The wider crop in the bracket review below shows a second detached mark above. |

The first edition of these additions brought coverage to **805 of 1,110 positions** in 90 families, with 512 of 692 positions classified on the recto and 293 of 418 on the verso. Of the 305 still open, r3.19 probably matches the dotted upright. Its second apparent upright is stronger on the reverse. At r5.21 and r23.28 the upper and lower marks resemble each other, but a stroke crosses the lower mark at r5.21. Neither comparison adds an assignment. [First-edition assignments](https://github.com/minimumnz/cyphersolver/blob/0336943c14a4414a00157eea1ea5ff8d058b7e3a/targets/medici733/folio-check.tsv)

## What precedes the loop with two ticks below?

Seven of the eight catalogued occurrences follow an upper-left corner. In three examples the corner carries a rising curl (r4.16, r15.8, v9.26). Three corners are plain (r15.26, v5.27, v14.19). At r11.21 the corner carries a small angular seven. The eighth loop, v2.7, follows a full-size seven with a detached bar at v2.6. Its top extends left from a descending stroke at the right. On r11.21 the large corner descends at the left and the small seven sits *above* it. The distinction survives comparison with the reverse.

The exception rules out requiring this particular corner before every instance of the loop. Whether the adjacent shapes encode separate values is still open. The eight were collected in part by looking for matching pairs, so seven in eight is a description of this transcription and should not be used to estimate a frequency for the remaining manuscript. [Corner observations](corner-check.tsv) · [Original concordance](concordance.tsv) · [Earlier additions](further-shapes.tsv)


## Squares, crossed stems and underlined brackets

On 741v the writer twice draws a small closed square with a detached rising curl, at v10.23 and v15.19. The ink of the facing recto accounts for the apparent tall left side at v10.23 and for the crossed uprights immediately to the right of v15.19. The plain rectangle at r13.28 supplies a comparison. At r13.13 a straight overbar sits above a closed square. That possible third form still lacks a checked second occurrence. At v2.21 the stroke descends from the box itself and the high curl belongs to the preceding sign.

Two tall hooked stems at v1.2 and v4.1 share a short horizontal stroke through the lower stem. It is visible on the verso at both positions. At v4.1 a displaced bar is also visible on the registered reverse. The short bar distinguishes the pair from the ordinary looped stem at v3.13. Its position is part of the drawn base in the sign table.

Inspecting three rows together changes one earlier assignment. At v8.25 there is a short underline **and a detached inverted T above** a right-open bracket. At v7.6 both marks accompany a left-open bracket. The upper strokes are sharp on the verso, centered over the respective brackets, and separated from the complete signs on the line above. The previously proposed model for v8.25, r7.25, has only the underline. Its apparent upper-left dash is darker on the reverse. R11.18 also has the underline. V8.25 returns to the unclassified stream, and v7.6 stays open. The two brackets face opposite ways. Their matching arrangement of marks is evidence to preserve in testing future keys.

| Checked form | Newly included occurrences |
| --- | --- |
| Closed square with raised curl | v10.23, v15.19 |
| Looped stem crossed low | v1.2, v4.1 |
| Bowl with leftward foot, as at r10.18 | v5.24, v7.5 |
| Plain top bar with central downstroke, as at r7.29 | r10.7 |
| Plain ring, as at r2.17 | v2.26 |
| Left-open bracket with two dots beneath, as at r7.33 | r20.21, v4.6 |
| Seven with two dots above, as at r8.3 | r10.6 |

A separate model reader compared the native photographs and their registered reverses before seeing the proposed square, crossed-stem and bowl matches. Both readers withheld r11.15. The spots above its seven-like base continue toward the preceding row and are strong on both faces. At v2.26 the curved stroke above the ring is appreciably stronger on the recto. At revision `17ce4e1a`, the eleven additions and one withdrawal brought the classified stream to **815 of 1,110 positions in 92 repeated full-shape families**, 515 of 692 on the recto and 300 of 418 on the verso. The subsequent [doublet check](DOUBLETS.md) revised two boundaries on r12 and resolved v14.4. The identifications concern shapes only. [Current assignments](folio-check.tsv) · [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

## Reproduce from the archive scans

Download the scans with the existing script. The upper panel of each pair shows the numbered face and the lower panel shows the aligned opposite face. The original and 800-position editions remain available for the published solver trials.

```sh
sh fetch-scans.sh
python inspect_signs.py . curl.png r19.5 v9.2 r9.22 v8.12 r15.1
python inspect_signs.py . marks.png r14.25 v8.28 r17.22 v3.5 v8.25 r7.25
python inspect_signs.py . loop.png v2.6 v2.7 r11.21 r11.22
python inspect_signs.py . eight-loops.png --family r15.9
python inspect_signs.py . squares.png v10.23 v15.19 r13.28 r13.13 v2.21
python inspect_signs.py . stems.png v1.2 v4.1 v3.13
python inspect_signs.py . brackets.png v7.6 v8.25 r7.25 r11.18 --context
python sign_stream.py --latest > latest.tsv
```

## A dotted L before a zigzag

The scribe drew an upright turning right at the foot, with two dots stacked below, at r15.4, v8.1 and v9.6. At each occurrence the next sign is the same tall zigzag, already identified in the concordance as r2.3. The sign *after* each zigzag differs. These three copies give a short sequence on both sides of the sheet against which to test a proposed key. The letters represented by the two signs are unknown. [741 recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741 verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

There is a probable fourth copy at r13.19–20. The base and zigzag are clear, and the lower dot has a rounded core. The upper spot overlaps a dark flourish on the verso at approximately recto x804, y980. Its attribution stays open. A separate model reader grouped the signs from the paired images before consulting the concordance. Both readings distinguish the underlined L at r9.25 and the left-pointing foot at r23.19. The five other unclassified positions immediately before an in-line zigzag (r3.22, r9.14, r13.7, v7.3 and v9.11) show different bases. The concordance adds only the three clear copies.

The sequence cannot yet establish a rule for the cipher. Fifteen classified forms occur at least three times and have a classified following sign on the same line at **every** occurrence. Four of them always have the same successor in this sample. For example the underlined L at r9.25, r19.8 and v8.14 is always followed by an obliquely crossed cap. Those three copies lie in a previously identified repeated passage. [Three-way alignment](three-way.tsv)

Reproduce the image comparison and counts from this directory (set `scans` to the directory containing the archive JPEGs).

~~~sh
python inspect_signs.py "$scans" dotted-foot.png r15.4 r15.5 v8.1 v8.2 v9.6 v9.7 r13.19 r13.20 r9.25 r23.19
python - <<'PY'
from collections import defaultdict
from sign_stream import stream

followers = defaultdict(list)
for line in stream(latest=True).values():
    for index, (ref, form) in enumerate(line):
        if form != "?":
            following = line[index + 1][1] if index + 1 < len(line) else None
            followers[form].append((ref, following))
eligible = {form: entries for form, entries in followers.items()
            if len(entries) >= 3 and all(s not in (None, "?") for _, s in entries)}
print(len(eligible), "eligible forms")
for form, entries in eligible.items():
    if len({s for _, s in entries}) == 1:
        print(form, entries)
PY
~~~

The revised stream classifies 515 of 690 recto positions and 303 of 418 verso positions, or **818 of 1,108** under 93 full-sign exemplars. Rerunning the width-12 search still finds just one pair with the same base inventory, now among 4,684 eligible pairs. The dotted L adds no adjacent identical full signs (0/617). The within-line rotation check excludes 1,609 of 4,278 family pairs. The silent-loop test still gives 0/10 matches at radius one for the loop, with 19/463 for other signs (0/296 and 0/196 at radii two and three). Earlier test counts can be reproduced on the [815-position edition](https://github.com/minimumnz/cyphersolver/tree/c9a7e0793c9fa8d9f64eca57270cfda21a6fcea7/targets/medici733).

## The squared loop and the right-terminal bar

All eleven classified copies of the small squared loop with a descending slant are followed by a horizontal bar ending in a right upright. The bar's mark varies. Five copies carry an angular seven above, two an overbar, two a pair of high dots and two have no visible mark. The same bar base also occurs after other signs. Of 44 classified within-line pairs ending in this base, 11 begin with the loop. R11.6 and v7.19 can now be entered under the existing overbarred and dotted exemplars. The earlier seven-sign repeat accounts for two of the eleven examples. The count describes identified shapes and could change if further loops are recognized. [Earlier comparison](WORKLOG.md) · [Positions and counts](square_loop.py)

**Two corrections at the same place on the sheet.** The apparent loop at r7.9 (x351, y583) is v7.22 showing through the paper. On the recto the slant falls the other way. Both cap and slant are darker on the registered verso. The bar at r7.10 is genuine recto ink, but its apparent terminal upright overlaps the darker upright of v7.21. We retain the bar as one unclassified recto sign. On the verso the apparent cups at v7.20 (x831, y582) and the two ticks above them belong to r7.11. An uninterrupted verso horizontal runs through this position to the upright at v7.21, with a detached underline. It is one underlined bar. The original position numbers remain available as image coordinates. A separate model reader checked the loops and their successors against the reverse scans and identified the overlapping strokes. [Recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

**A five-sign constraint.** V7.18–23 now reads, in full shapes, *loop, dotted bar, underlined bar, loop, dotted bar*. The two dotted bars enclose only two positions. A cipher that rotated through four alternate written forms for one letter, using each once before repeating any, would require at least three intervening signs. The four follower forms therefore cannot all stand for the same letter under that rule if the rotation continues through this passage and each written sign gives at most one letter. Free choice of homophones or a reset inside the span leaves other possibilities open. [Earlier rotation test](DOUBLETS.md#did-the-writer-rotate-through-alternate-signs-for-each-letter)

One candidate reading illustrates the distinction. If both loop–dotted-bar pairs spell *qu* under a one-letter-per-sign key, the passage must read `qu?qu`. Guicciardini's *Storia d'Italia* supplies three examples after removing spaces and accents. They occur in *qualunque quantità*, *Adunque, quando* and *propinquo quattro*. The Machiavelli text used in the existing letter trials supplies five more, including *qui quello* and *qua questo*. All eight cross word boundaries. Four different middle letters (*a, e, i, o*) are thus attested, so even that proposed reading gives no unique value to the underlined bar. There is no independent identification of the pair as *qu*. [Guicciardini X.11](https://it.wikisource.org/wiki/Storia_d%27Italia/Libro_X/Capitolo_XI) · [X.15](https://it.wikisource.org/wiki/Storia_d%27Italia/Libro_X/Capitolo_XV) · [XV.15](https://it.wikisource.org/wiki/Storia_d%27Italia/Libro_XV/Capitolo_XV) · [Machiavelli](https://www.gutenberg.org/ebooks/56498)

Run from the target directory. The optional image check uses Pillow and the lexical comparison uses the existing letter-trial normalization (NumPy). The script reports each successor and counts pixels at least 26 grayscale levels darker on one face in specified rectangles. The recto loop cap has 0 such pixels on recto against 36 on verso. The verso cups have 0 on verso against 23 on recto. Every pixel along the verso horizontal at y582, x818–852, has intensity 48–80 on the 0–255 scale. The native crops and registered images allow the comparison to be checked without relying on that threshold.

~~~sh
python inspect_signs.py "$scans" recto7.png r7.8 r7.9 r7.10 r7.11
python inspect_signs.py "$scans" verso7.png v7.18 v7.19 v7.20 v7.21 v7.22 v7.23
curl -fsSL https://linux.studenti.polito.it/static_resources/liberliber/biblioteca/g/guicciardini/storia_d_italia/storia_d.zip -o /tmp/storia_d.zip
curl -fsSL https://www.gutenberg.org/cache/epub/56498/pg56498.txt -o /tmp/medici733-pg56498.txt
python square_loop.py --scans "$scans" --storia /tmp/storia_d.zip --machiavelli /tmp/medici733-pg56498.txt
~~~

The latest stream has **819 of 1,106** positions classified (515/689 recto and 304/417 verso). The two removed positions were formerly unclassified. With the revised figures the within-line rotation check excludes 1,750 of 4,278 family pairs. There are 0 adjacent identical signs in 620 classified within-line pairs. The twelve-base inventory search still finds the one pair in 5,092 comparisons, and the separate silent-loop test still gives 0/10 for the loop at radius one. Earlier counts and their inputs are available in the [818-position edition](https://github.com/minimumnz/cyphersolver/tree/c185bdce38861d6052127b35830329d45b375bd2/targets/medici733).
