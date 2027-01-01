# Diego de Zúñiga to Don John of Austria, Paris, 2 October 1575 (BNE Mss/783, f. 597)

Status: read in part, open avenues. 410 of 456 words (89.9%); most holes are line ends lost in the inner margin.
Key state: recovered for syllables; partial for the words written as one sign.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11982, one letter of eight (fols. 145, 259, 324, 497, 504, 566 and 612 are not covered). Madrid, Biblioteca Nacional de España, Mss/783, f. 597r-v ([scan](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2), images 515-516): 36 lines of cipher, with the first sentence and the farewell in clear.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

Two thousand horse from Germany have crossed the mountains at Saverne. Catherine de' Medici has met her son Alençon at Chambord, near Blois. He asks for the release of Marshal Montmorency and the other prisoners, a truce of three months, the removal of four men from the king's side, and Blois or Orléans as a safe place. Zúñiga fears that the agreement may harm Philip II, and reports a talk about Genoa on the way to Mass.

## Key

- One sign gives the consonant and a mark gives the vowel: ' a, + e, . i, b o, s u. A stroke across adds r, a stroke below adds l. Two dots above make a null.
- Numbers with a bar above are words, partly in alphabetical order (12 *como*, 58 *dicho*, 72 *duque*, 83 *parte*).

## How it was found

Zúñiga's letter of 3 October 1575 (ff. 599r-600r, [signs](letter_3oct_transcription.txt)) has its text written out at the time on f. 601 ([text](letter_3oct_period_text.txt)). Carlos Ortega (coforfe), with Claude Code, aligned the two and built the table, with the last 13 lines set aside. The frozen table gave those lines with a similarity of 0.84 to the old text; the best of 200 shuffled tables reached 0.28 (contributor's record; not repeated here). The table was then applied to the letter of 2 October, and about 20 values were added from the sense.

## What was checked

- The review applied the key to all 36 lines: 825 groups, 167 different, the same output as the contributor's.
- Lines 597r.2-5 agree with a crop of the scan published by the contributor. The rest was not compared: the library's site refused the review's script.
- Words were counted again: 46 of 456 are holes. The review also marked *concerta[r]on* and *v[e]ras*, which the signs do not give exactly.

No person has checked the signs or the reading.

## Prior work

No reading found by the contributor. The letter is not in Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*. Other editions and archives were not checked.

## Transcription doubts

- *concerta[r]on* - read: concertaton; checked: image, decode (by the contributor); r by the sense
- *v[e]ras* - read: vreras; checked: image, decode (by the contributor); by the sense
- the last signs of about 30 lines - read: not read; checked: image, decode; lost in the inner margin, open

## Remaining gaps

- line ends lost in the inner margin - blocker: needs-physical-access (a photograph with the volume opened wider)
- words from the sense (*hay, agora, despues, pero, Venecia* and others) - blocker: no-key-material

## Open avenues

The other cipher letters of the volume are in other keys (contributor, issues #4171 and #4196):

- f. 612 (Gandía, 1575): key of Zúñiga's own letter of 9 October 1575, `targets/gandia1575`.
- f. 324 (Juan de Zúñiga, 1573), and ff. 497, 504, 566 (Guzmán de Silva, 1573): `targets/zuniga1573`. The last three have their decipherment in the margin.
- ff. 145 (Alba, 1571) and 259 (Guzmán de Silva, 1572) carry decipherments of the time; about six lines of f. 259r have none. By the look of the signs they are not in this key; not tested.

Another letter by Zúñiga in this key, of September or October 1575, could confirm the words taken from the sense.

## Escalation

- [x] siblings: the letter of 3 October, with its text of the time, gave the key
- [x] siblings in the volume: the seven other cipher letters of the catalogue entry looked at by the contributor; none seems to use this key (Open avenues)
- [x] clear-pages: f. 601 used
- [x] known-keys: not needed
- [x] print: not in Pacini; other editions not checked
- [x] key-rebuild: all syllables have values
- [x] retry: words tried in their places in the alphabet

## Provenance and licence

Transcriptions, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #3978, CC BY 4.0 (https://github.com/coforfe/carta-paris-1575).
