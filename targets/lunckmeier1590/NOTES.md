# Three metals in an alphabet of metal signs, Kassel, about 1586 to 1600

Status: read. 5 of 6 words letter for letter; the sixth, *quecsilbr*, has one letter changed and one left out on the page and is counted as a hole (short-text rule).
Key state: recovered.

Not in the catalogue; sent as a new cipher with its solution by Jacob Houtrouw (issue #3664, 24 Dec 2026, 22:35 UTC).

Universitätsbibliothek Kassel, 4° Ms. chem. 60[2,6, [f. 32v](https://orka.bibliothek.uni-kassel.de/viewer/image/1383634063589/68/): two lines in a page of alchemical signs headed "Caractura der Alchi:". By the printed catalogue the book belonged to Georg Lunckmeyer.

## What it says

*Golt, silber, quecsilber. Sol, luna, mercurius.* Probably a try-out of the alphabet in the box above.

## The key

24 signs for metals and substances stand above the lines, with no letters beside them. Taken in order as the 24 letters of the German alphabet of the time (i and j as one, no v apart from u) they read the lines. Fourteen letters occur; d, f, h, k, p, q, w, x, y and z rest on the order alone.

## Checks

- `python decode.py --check`: 6 words, 35 signs.
- The second line is the first in Latin, in the same order.
- The library's image server (ORKA) shows scripts a bot check, so we did not compare the signs with the scan.

## Who read it before

Nobody found. The catalogue says only "chemische Zeichen" (as reported). The volume 4° Ms. chem. 60[2,6 has no other target here.

## Transcription doubts

- first sign of the third word - read: p, changed on the page to q; checked: image (contributor), decode; a tail was added in brown ink
- end of the third word - read: b r with no e; checked: image (contributor), decode
- third sign of the last word - read: r; checked: image (contributor), decode; squeezed between its neighbours, by shape it could be d

## Remaining gaps

- quecsilbr, the q and the missing e - blocker: too-short; the word is not in doubt

## Escalation

- [x] siblings: the 214 images of the volume were paged at small size; no other text in these signs was seen (contributor)
- [n/a] clear-pages: the page has no clear version of the lines
- [x] known-keys: not one of the Kassel alphabets already in this repository, by the drawings
- [x] print: Broszinski 2011 gives no reading (as reported); printed books were not searched for the alphabet
- [x] key-rebuild: the order of the row gives all 24 values
- [x] retry: replayed in the review

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3664. This does not cover the library's images; none are in this folder. No person has compared the signs with the images.
