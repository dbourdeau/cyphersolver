# Extent and addressees of the Nassau letter of 30 October 1606

The right leaf of S 995 frame 4 contains the salutation, the mixed
clear and cipher body, the dated closing, the divided-box signature
and the postscript in smaller writing below it. Frame 3 shows the
same right leaf with a loose sheet covering much of the body. Align
the flourished initial, the rotated November docket, and the last
lines of the postscript to see the correspondence between the two
frames. Frame 4 is the unobstructed view.

The left leaf of frame 5 has the folded outer address and a round
seal trace. Rotate native coordinates x=590–1185, y=975–1195 by 180°.
The readable parts are *A messieurs* and *Contes Jean et George*,
with *Nassau* on the next line. Some intervening words are faint.
It addresses Johann and Georg, both brothers of Wilhelm Ludwig.
A second Codex reader independently read both names and the plural
German salutation on frame 4.
The right leaf of frame 5 starts a fresh letter in clear script, with
its own salutation and a 1609 annotation.

The loose sheet in frame 3 gives individual alphabet equivalences,
with no connected passage visible. In the native crop x=1200–1540,
y=570–1390, the outlines beside a, b and f appear to be ┘, ∪ and [.
Those are the shapes for those letters in the upper grid of C 667
frame 55. The lower grid used in the 1606 letter puts a, b and f
under ┌, [ and ∪. The loose sheet therefore cannot be substituted
for the 1606 key. Its date and compiler remain open.

Two more rows give a check on the grid identification. In frame 3,
x=1210–1355, y=690–730 shows c beside an open lower-left corner
(└). Both printed grids put c in that cell. At x=1220–1360,
y=875–925, the h row has an open-bottom enclosure (∩), with a
second similar outline alongside it. The upper grid puts h in
that cell, while the lower grid puts h in the open-left bracket
(]). These observations support the upper-grid identification
independently of the a, b and f rows. The marks on the second h
outline are too faint to read securely.

The k row, at x=1240–1340, y=950–997, offers a further
tentative distinction. Its visible sign has a low horizontal
stroke ending in a right upright, compatible with ┘, the
upper-grid cell for k. The lower-grid form ┌ has its horizontal
stroke at the top. The mark inside the enclosure is difficult
to separate from the ink. The m row below (x=1250–1370,
y=1025–1070) has a clearer └ with one dot, a form shared by
the grids. Several rows contain more than one outline. The
comparisons identify upper-grid forms on the sheet, while
the purpose of the extra signs remains open.

Groen van Prinsterer, *Archives ou correspondance inédite de la
maison d’Orange-Nassau*, second series, volume II (1858), pp. 370–376,
prints different correspondence in the October 1606 sequence. I
checked the searchable scan for Grol, Grolle and Groenlo and inspected
the nearby printed letters. This edition check found no counterpart
to the letter from Grol. The edition does print a December 1609
letter to Johann, separately cited in the Cyphersolver notes.

- [Frame 3 with the loose sheet](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783101)
- [Frame 4 showing the full writing](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783102)
- [Frame 5 with the address](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783103)
- [Groen van Prinsterer, digitized volume](https://archive.org/details/archivesoucorres02groe)

## Testing both grids on the letter itself

The seven reviewed groups in `frame04-samples.tsv` have all their
dot counts specified. Applying the two grids to the same signs gives
the following readings. Every distinct group changes under the upper
grid, including the place and date preposition. The repeated groups
are counted in the last column.

| Lower grid | Upper grid | Occurrences |
| --- | --- | ---: |
| meine | meare | 2 |
| reise | neake | 1 |
| grol | gnop | 1 |
| den | her | 1 |
| mich | macd | 2 |

The upper grid in C 667 frame 55 gives the cell strings `akt blv cmw`,
`dnx eoy fpz`, and `gq hr is` in row order. To reproduce the table
from the target directory:

```python
from replay_frame04 import decode, read_tsv

upper = dict(zip("┘∪└]□[┐∩┌",
                 ("akt", "blv", "cmw", "dnx", "eoy", "fpz", "gq", "hr", "is"),
                 strict=True))
lower = {
    row["shape"]: [row[column].replace("-", "") for column in ("zero", "one", "two")]
    for row in read_tsv("lower-grid.tsv")
}
for row in read_tsv("frame04-samples.tsv"):
    if row["status"] == "reviewed" and "?" not in row["signs"]:
        signs = row["signs"].split()
        print(row["run"], *("".join(decode(sign, grid) for sign in signs)
                             for grid in (lower, upper)))
```

This tests the two published grids on the same selected transcriptions.
The reviewed words were identified in context, so the comparison is a
consistency check on the grid choice.
