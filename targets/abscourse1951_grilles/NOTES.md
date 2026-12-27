# Six turning grilles from a Czechoslovak course in codebreaking, about 1951 (HCPortal 847, 848, 850, 770-772)

Status: read. 133 of 135 words on the six sheets read as they stand. In 772 one X stands where the sister sheets have A; in 850 the writer left out one A (*mesta venkova*).
Key state: recovered in full. The holes of the grille for each sheet.

Archiv bezpečnostních složek (Prague), ZSGS, box BF388a, 27-19/6-099. HCPortal records [847](https://api.hcportal.eu/api/cryptograms/847), [848](https://api.hcportal.eu/api/cryptograms/848), [850](https://api.hcportal.eu/api/cryptograms/850), [770](https://api.hcportal.eu/api/cryptograms/770), [771](https://api.hcportal.eu/api/cryptograms/771), [772](https://api.hcportal.eu/api/cryptograms/772), listed there as not solved. The photographs are linked, not copied. Not in the catalogue.

[Holes](key.tsv) · [script](decode.py) · squares, outputs, readings and translations in [texts/](texts/). The Vigenère sheets of the same box are in [abscourse1951](../abscourse1951/NOTES.md).

## What they say

- 847: the First Czechoslovak Independent Brigade in the Soviet Union fought under Lieutenant-Colonel Svoboda.
- 848: the French Communist Party says that the workers of France will never fight against the Soviet land.
- 770, 771, 772: one text on three sheets, orders to an agent about a dead letter box, caution and money by courier.
- 850: a sentence on the alliance of workers, peasants and intelligentsia, with its source, the army paper *Obrana lidu*.

The sheets are undated. HCPortal dates the box to about 1952.

## Keys

A square card with holes lies on the square of letters. The letters in the holes are read row by row, then the card is turned a quarter, four times in all.

| Sheet | Squares | Turn | Centre |
|---|---|---|---|
| 847 | one 9 × 9 | clockwise | letter read last |
| 848 | two 7 × 7 | clockwise | letter read first |
| 770, 771 | two 8 × 8 each | clockwise | no centre |
| 772 | two 8 × 8 | counter-clockwise | no centre |
| 850 | one 15 × 15 | clockwise | blank |

Both squares of a sheet use the same grille.

## How they were read

Gustav Fagerlind, working with Claude, searched for the holes by simulated annealing: one hole in each set of four cells, scored with Czech four-letter groups. For 850 the search used the pupil's own grille, which is photographed with the sheet.

## What was checked

- The maintainers' review of 23 December 2026 solved the six sheets again from the photographs with its own program. It found an X missing in the text of 847, and the starting position of 850.
- The contributor corrected both on 25 December, and one letter in the second square of 772.
- `decode.py` gives every letter of the ten squares from the corrected holes.

## Prior work

The contributor found no reading of these six. The grilles 849, 851 and 852 of the box were read by Zijian Zeng (github.com/ArtificialZeng/history-unlocked-ai).

## Transcription doubts

- 848, second square, CIBJA with the A corrected by hand to U - read: U; checked: image, decode.
- 770, two barred U first taken for other letters - read: U; checked: image, decode.
- 772, second square, row 5, column 3 (from 0), first read Y - read: X; checked: image (by the contributor), decode.
- 850, one group inserted by hand in the typed copy - read: as laid out on the solver's sheet; checked: image (by the contributor), decode.

## Remaining gaps

None. The X for A in 772 and the missing A in 850 are the writer's.

## Provenance and licence

Transcription, grilles, readings and translations: Gustav Fagerlind with Claude, issue #3245, CC BY 4.0 (stated on 25 December 2026). Script and layout from the review.
