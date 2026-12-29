# naples1486: a report from the court of Naples to Lorenzo de' Medici, undated (catalogue 2560)

Status: in progress. The key is recovered; 96 of 152 cipher words are read exactly (63.2%).
By Bryce Adams with Claude and Gemini (issue #4891, 29 December 2026), CC BY 4.0. Method: key recovered from ciphertext-only.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Italian](reading.md) · [English](translation.md)

## The document

Florence, Archivio di Stato, Mediceo avanti il Principato (MAP), filza XLIX, doc. 11, c. 18r ([viewer](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=60445), image position 28). One page of 41 lines: 31 with cipher, mixed with words in clear, and 10 in clear only. By the contributor the back (position 29) is blank, and the page has no date, place, signature or address. The right edge is torn through every line. No image is in this folder.

## Date and writer: open

The folder name follows the contributor's date and is only a label.

- **The contributor**: about 1486-90, from the subject (security of the barons, the *censo* owed to the Pope, a Turkish fleet), read as the settlement after the Barons' War.
- **The printed inventory** (Archivio mediceo avanti il Principato. Inventario, II, 1955, p. 484, text on [archive.org](https://archive.org/details/archivio-mediceo-avanti-il-principato.-inventario.-vol.-2), found in the review): under *Petrus de Capponibus. Neapolis* it has "1482 mar. 22, n. 9. 1483 apr. 16, n. 10; gen. 13, n. 11". So it gives no. 11 to Piero Capponi, Naples, 13 January 1483. The Dizionario Biografico has Capponi in Naples from April 1482 to April 1483.

January 1483 is a month after Sixtus IV made peace with King Ferrante. Line 29, in clear, is read "was done by Sixtus himself (?)", which could fit. The two have to be compared: either the inventory's no. 11 is another sheet, or this page is part of Capponi's letter and the subject is not the Barons' War. The neighbour no. 8 has the same number in the inventory as on the viewer ([gaddi1482](../gaddi1482/NOTES.md)).

## The key

One sign for one letter, two to four signs for the common letters, one sign for *ll*, one null. 39 signs have a value or are null; six kinds of sign have none (4, N6, D, N7, Pd, I).

The contributor's solver used Italian 5-grams, no crib and no key sheet. Nine values were then corrected by hand from the words, on the image. The contributor compared the key with Gabbrielli's key sheets of the Dieci (vol. 1, frames 12-51): at most 2 of 30 signs agree.

## Tests

- Review: `decode.py` gives the contributor's key output on all 41 lines.
- Review, own script: letters scored with the repository's Italian 4-letter model, -1.68 per letter against -2.28 for the best of 500 keys with the values shuffled among the signs
- Contributor: the solver scores 85.7 on the page, and 73.6 and 71.7 on the same signs in shuffled order.

## What was checked

- Words counted again from `reading.md`: 152 cipher words, 96 exact, 11 with a supplied letter (four of them *M[aestà]*), 2 doubtful, 43 not read. The contributor counts 107, with the supplied letters. 12 words cut by the tear are not counted.
- Clear hand, by the contributor: 94 of 230 words read.
- The scan was not compared: the archive's server did not answer the review. No person has checked the signs or the reading.

## Prior work

- Not seen: *Corrispondenza degli ambasciatori fiorentini a Napoli* (the volume for 1482-83 as well as vols III-V); Pontieri; the notes of the *Lettere* of Lorenzo.
- Catalogue 2560: DECODE and Tomokiyo negative, 13 November 2026.

## Remaining gaps

- 43 cipher words not read, 2 doubtful, 11 with a letter supplied - blocker: workable (second reading of the faint signs; the values of 4, N6, D and N7)
- the clear hand, 136 of 230 words - blocker: workable (the public image is 1264 x 1807 px; a better reader or a printed text)
- the line ends - blocker: illegible (torn away)

## Escalation

- [ ] siblings: the letters of Piero Capponi from Naples, 1482-83 (MAP XLIX 9 and 10), not compared
- [ ] clear-pages: the clear words of this page are only partly read
- [x] known-keys: Gabbrielli vol. 1, frames 12-51 (contributor); the Medici sheets MAP LXXII 176-189 bis and CXIX 115-127 not seen
- [ ] print: see Prior work
- [x] key-rebuild: from the ciphertext
- [ ] retry: with the date of January 1483 in mind
