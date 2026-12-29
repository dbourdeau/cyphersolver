# naples1486: a report from the court of Naples to Lorenzo de' Medici, undated (catalogue 2560)

Status: in progress. The key is recovered; 97 of 152 cipher words are read exactly (63.8%).
By Bryce Adams with Claude and Gemini (issue #4891, 29 December 2026), CC BY 4.0. Method: key recovered from ciphertext-only.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Italian](reading.md) · [English](translation.md)

## The document

Florence, Archivio di Stato, Mediceo avanti il Principato (MAP), filza XLIX, doc. 11, c. 18r ([viewer](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=60445), image position 28). One page of 41 lines: 31 with cipher, mixed with words in clear, and 10 in clear only. By the contributor the back (position 29) is blank, and the page has no date, place, signature or address (the address is on the back of a second leaf, see below). The right edge is torn through every line. No image is in this folder.

## Date and writer: open

The folder name follows the contributor's date and is only a label.

- **The contributor**: about 1486-90, from the subject (security of the barons, the *censo* owed to the Pope, a Turkish fleet), read as the settlement after the Barons' War.
- **The printed inventory** (Archivio mediceo avanti il Principato. Inventario, II, 1955, p. 484, text on [archive.org](https://archive.org/details/archivio-mediceo-avanti-il-principato.-inventario.-vol.-2), found in the review): under *Petrus de Capponibus. Neapolis* it has "1482 mar. 22, n. 9. 1483 apr. 16, n. 10; gen. 13, n. 11". So it gives no. 11 to Piero Capponi, Naples, 13 January 1483. The Dizionario Biografico has Capponi in Naples from April 1482 to April 1483.

January 1483 is a month after Sixtus IV made peace with King Ferrante. Line 29, in clear, is read "was done by Sixtus himself (?)", which could fit. The contributor's answer (issue #4891, 29 December 2026), from images saved earlier and not checked by the maintainers:

- A second leaf, torn like c. 18 (images 30-31), has the number 11 and the address on its back: "Mag.co ac prestan.mo viro Laurentio de Medicis maio[ri] ... Florentie". No sender, date or note of receipt is on it. So the letter went to Lorenzo de' Medici.
- No. 10 (c. 14) is a short letter in clear, "Neapoli die xvi aprilis 1483", signed "Petrus de Capponibus or[ator]". It has no cipher. The contributor's copy is too small to compare the hands. No. 9 was not seen.
- Just before no. 11, c. 16 is an old label: "[1485 or 1487] 1490 / Napoli / Di diversi part.ri da Napoli / Al M.co Lor. Med." So an older arrangement had this page at the head of a bundle of letters from private persons in Naples, not with Capponi's. It explains the catalogue's "c. 1489-90" and does not prove a date.
- It is not known if the inventory's "1483 ... gen. 13" is in the modern or the Florentine count (then January 1484).

The two have to be compared: either the inventory's no. 11 is another sheet, or this page is part of Capponi's letter and the subject is not the Barons' War. The neighbour no. 8 has the same number in the inventory as on the viewer ([gaddi1482](../gaddi1482/NOTES.md)).

## The key

One sign for one letter, two to four signs for the common letters, one sign for *ll*, one null. 39 signs have a value or are null; six kinds of sign have none (4, N6, D, N7, Pd, I).

The contributor's solver used Italian 5-grams, no crib and no key sheet. Nine values were then corrected by hand from the words, on the image. The contributor compared the key with Gabbrielli's key sheets of the Dieci (vol. 1, frames 12-51): at most 2 of 30 signs agree.

## Tests

- Review: `decode.py` gives the contributor's key output on all 41 lines.
- Review, own script: letters scored with the repository's Italian 4-letter model, -1.68 per letter against -2.28 for the best of 500 keys with the values shuffled among the signs
- Contributor: the solver scores 85.7 on the page, and 73.6 and 71.7 on the same signs in shuffled order.

## What was checked

- Words counted again from `reading.md`: 152 cipher words, 97 exact, 11 with a supplied letter (four of them *M[aestà]*), 2 doubtful, 42 not read. (96 until 29 December 2026; *Re* in line 18 added, issue #4948.) The contributor counts 107, with the supplied letters. 12 words cut by the tear are not counted.
- Clear hand, by the contributor: 94 of 230 words read.
- Scan, by the maintainers (an AI model), 29 December 2026, when the archive's server answered: lines 16 and 18 compared sign by sign, no difference. Other lines were not compared in full. No person has checked the signs or the reading.
- Three words proposed by the contributor (issue #4948). Line 18 *Re*: taken; `M T || M` is plain on the sheet, and the null stands on both sides. Line 22 *de[b]ino*: the bracket stays; the box sign is plain, but its value rests on this word alone, and *devino* is as good. Line 32 *pigl[i]a*: the bracket stays; on the image we see no separate small sign above the line between l and a, only the upright of the l itself, and the next sign is faint.
- Line 24, the fifth sign of `DIPI?A` looks like c (s) on the scan and not like the box of line 22; that would give *di Pisa* or *dipisa*. Not settled, and not counted.

## Prior work

- Not seen: *Corrispondenza degli ambasciatori fiorentini a Napoli* (the volume for 1482-83 as well as vols III-V); Pontieri; the notes of the *Lettere* of Lorenzo.
- Catalogue 2560: DECODE and Tomokiyo negative, 13 November 2026.

## Remaining gaps

- 42 cipher words not read, 2 doubtful, 11 with a letter supplied - blocker: workable (second reading of the faint signs; the values of 4, N6, D and N7)
- the clear hand, 136 of 230 words - blocker: workable (the public image is 1264 x 1807 px; a better reader or a printed text)
- the line ends - blocker: illegible (torn away)

## Escalation

- [ ] siblings: no. 10 (Piero Capponi, 16 April 1483) has no cipher (contributor); no. 9 not seen
- [ ] clear-pages: the clear words of this page are only partly read
- [x] known-keys: Gabbrielli vol. 1, frames 12-51 (contributor); the Medici sheets MAP LXXII 176-189 bis and CXIX 115-127 not seen
- [ ] print: see Prior work
- [x] key-rebuild: from the ciphertext
- [ ] retry: with the date of January 1483 in mind
