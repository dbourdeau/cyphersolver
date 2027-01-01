# Diego de Zúñiga to Don John of Austria, Paris, 2 October 1575 (BNE Mss/783, f. 597)

Status: **read**, with open avenues. Two letters, 670 of 781 cipher words (85.8%): Zúñiga, 2 October 1575, 410 of 456 (89.9%), most holes being line ends lost in the inner margin; Juan de Idiáquez, 20 September 1575, 260 of 325 (80.0%; `idiaquez1575/`, added on 1 January 2027).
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

## Juan de Idiáquez to Diego de Zúñiga, Genoa, 20 September 1575 (`idiaquez1575/`, issue #5959, 1 Jan 2027)

Simancas, Archivo General, EST,LEG,1405,119 ([PARES 3661947](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3661947)), a copy; in catalogue 754. Work of Carlos Ortega (coforfe) with Claude, CC BY 4.0.

- **What it says.** While a compromise was being talked of, the nobles outside Genoa took La Spezia and Portovenere. Envoys are named to ask for help everywhere; whether also in France is not said in public. A courier goes to Lyon only to carry this letter.
- **How.** The key of this folder, unchanged, with its own rule for signs not in the table. The copy is not blind.
- **Count** (`idiaquez1575/count.py`): 260 of 325. The contributor has 265 of 324; six of those words are *V.m.* (`1x`), which rests on the sense, and one row of the table holds two words.
- **The control margin is small.** By the contributor's test the key scores -2.843 for Spanish and the best of 200 shuffled keys -2.875. What speaks for the key is the running text: *han tomado la Especie y Portovenere*. We did not repeat the test.
- **Possible gains**, not counted: `v` alone as *o*; `o-'` after `8+`; `pb` as *los*.
- Not checked: the images; print (Pacini was not seen for this letter).

## Prior work

No reading found by the contributor. The letter is not in Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*. Other editions and archives were not checked.

## Transcription doubts

- *concerta[r]on* - read: concertaton; checked: image, decode (by the contributor); r by the sense
- *v[e]ras* - read: vreras; checked: image, decode (by the contributor); by the sense
- the last signs of about 30 lines - read: not read; checked: image, decode; lost in the inner margin, open

## Remaining gaps

- line ends lost in the inner margin - blocker: needs-physical-access (a photograph with the volume opened wider)
- words from the sense (*hay, agora, despues, pero, Venecia* and others) - blocker: no-key-material

- idiaquez1575: 27 words not read, most of them numbers with a bar that have no value - blocker: open-codes
- idiaquez1575: *V.m.* and about 30 words with a doubtful sign or another letter - blocker: workable; `v`, `o-'` and `pb` need a passage that supports them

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
