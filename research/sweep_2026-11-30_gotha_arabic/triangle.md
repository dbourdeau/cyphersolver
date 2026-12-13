# Two rows before the third writing

Gotha Ms. orient. A 1299, 106v and BnF Arabe 2764, view 76.
Comparison by minimumnz with OpenAI Codex GPT-6, 13 December 2026.
[Sign coordinates, scores and local sheet](triangle.py)

The November [Paris transcription](BnF2764_view76_tokens.txt)
left the left end of E as `x_left` and stopped before the short
line underneath it. Restoring those signs explains much of the
[weak comparison](A1299_vs_BnF2764_alignment.txt) for Gotha row 3.
Both lines immediately precede the [third writing](sherds.md).
The panels on views 63 and 64 are separate material.

## What to look for

On [Gotha 106v](https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_218.tif/full/full/0/default.jpg)
find the third ruled line and the short fourth line beside the red
heading. On [Paris 76, right page](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f76/2470,830,1680,1370/1500,/0/default.jpg)
start at the bottom two rows, E and F. Stop F at the pale heading.
The numbering below follows the older files in physical order from
left to right. It makes no claim about the direction of decipherment.

```text
Gotha 3    loop S    - 9 ||| 9 Tri | 9 S   3 3 9 9 X 9 |
Paris E.7  loop S dots 9 ||| 9 Tri | 9 ayn 3 3 9 9 X 9 ||

Gotha 4    V 9 ta ra fa ayn ||
Paris F.1  V 9 ta ra fa ayn ||
```

* On G3 the old `Tbar` at x 524 has two sides meeting below the
  horizontal. Compare E.13 at x 616. The top of the Paris triangle
  is slightly detached. The Paris cluster of three dots at E.9 may
  belong to an adjacent sign. I kept it separate. The two initial
  loops differ in shape, with the Gotha one more angular.
* The previous Paris E begins at **E.15**. The new copy retains all
  13 earlier labels and adds the final pair of strokes at E.28.
  The division between the short strokes and the next 3 at E.26–27
  is uncertain. Neither enters the proposed alignment.
* The short group G4 corresponds to F.1–7. Read from the right,
  the central connected forms look like **عفر** in both copies,
  with the upper dot on the middle letter clearer in Gotha. The
  tall stroke to their left resembles ط. I retain the name `fa`
  for the middle shape but also score it separately. No translation
  or letter values for the remaining shapes follow from this.

## Testing the pairing

Use all [seven earlier Gotha rows](A1299_tokens_v2.txt) and preserve
the November convention of counting a block of uprights as one token.
Compare each whole Gotha row against every nonempty continuous stretch
of E and F, charging one edit for each insertion, deletion or change.
The control reverses the order in just the Paris row.

| Comparison | Best edit count | Paris reversed |
| --- | ---: | ---: |
| G3 to E | 3 | 9 |
| G3 to E without uprights | 2 | 6 |
| G3 to E without uprights or 9s | 2 | 5 |
| G4 to F | 0 | 5 |
| G4 to F without uprights or 9s | 0 | 3 |

G3 previously needed nine edits against the partial E. It needs four
against the expanded E with the old Tbar label, or three with Tri.
Both E.7–22 and E.7–23 reach three. Including the last stroke group
changes a deletion to a substitution. If the initial loops are also
distinguished and Tbar retained, the cost rises to five. Treating the
Gotha dot at G4.5 as distinctive raises the G4 cost to one.

For comparison the old whole-row SequenceMatcher ratio for G3/E
was 0.483. It becomes 0.591 with the added material and 0.636 with
Tri. A local fit benefits from searching many spans. The transcriptions
were compared during inspection, and shorter Gotha rows have fewer
opportunities for edits. These are descriptive checks. The first
two Gotha rows and the unmatched Paris ends need further comparison.

## Reproduce

Run `python -B triangle.py` here to check the earlier tables and print
the scores. The optional local sheet uses Pillow. Blue numbers follow
the table order. Each red tick marks the approximate horizontal center
of a sign or group.

```sh
d=$(mktemp -d)
curl -fLsS 'https://dhb.thulb.uni-jena.de/api/iiif/image/v2/ufb_derivate_00004297%2FMs-orient-A-01299_218.tif/full/full/0/default.jpg' -o "$d/218.jpg"
curl -fLsS 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f76/2470,830,1680,1370/1500,/0/default.jpg' -o "$d/first76.jpg"
python -B triangle.py "$d"
echo "$d/triangle.png"
```
