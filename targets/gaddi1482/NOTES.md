# Francesco Gaddi to Lorenzo de' Medici, 13 November 1482 (ASF, MAP XLIX, 8)

Status: read in part, open avenues. 39 of 46 cipher words (84.8%).
Key state: partial. 30 signs from a letter with the words written over them, 6 from the sense, 5 without a value.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 2561. Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), XLIX, doc. 8 ([scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=60434)): a copy made at the time, in clear with two passages in cipher, lines 5-7 and 11-13. The catalogue had November 1485; the leaf is signed by Gaddi and dated from the camp near San Lorenzo, 13 November 1482 (`research/catalogue_2026-12-06_florence_gaddi_michelozzi/`).

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Italian](reading.md) · [English](translation.md) · [the letter of 1483](letter_1483_glossed.txt)

## What it says

The Duke of Calabria did not like that somebody went to Rome, and condemned it, because he had been told from Rome that nobody should be sent. Two hundred foot soldiers have gone to take back Marino, with secret help from the Colonna. The Pope had taken Marino from the Colonna in September 1482 (contributor's note).

## Key

One sign is one letter; common letters have two or three signs. One sign is *rr*. Two of the five signs without a value have a small *b* or a dot added, and may stand for names.

## How it was found

Gaddi's letter from Rome of 22 April 1483 (MAP XLVIII, 5; the contributor reads *xxii aprilis 1483* on the leaf, and a note on the back says it came on 25 April; the 12 April of our earlier note was wrong) has the words written over the cipher. Our note of 6 December named it as the letter to compare. Vincent Johansson (OrjanLax345), with Google Gemini, took 30 signs from it. They give 203 of the 219 signs here; six more values come from the sense.

## What was checked

- The review applied the key by script: it gives the contributor's six lines. The same key gives the five passages of 1483, with two small slips in the first (*si* for *se*, *lisbna*). All 30 signs occur there.
- The leaf was looked at on the scan: the passages stand where he says, and the clear words around them agree. The signs were not compared one by one, and the letter of 1483 was not opened.
- Holes, seven words: *or*, *a[n]data*, the sign with a small b, *anriila*, *[c]erte*, *a* with a dotted sign, and six signs and two unread ones before *colomnesa*.
- The contributor's copy of the whole clear text has gaps and slips (one sentence is cut: "qualche pruova di questa sua dispositione, se in tutto la fortuna non sarà contraria"). Only the paragraphs with cipher are kept here.

No person has checked the signs or the reading.

## Prior work

None found by the contributor. *Lettere* of Lorenzo de' Medici VII (ed. Mallett, 1998), which covers the date, was not seen.

## Transcription doubts

- *a[n]data* - read: amdata; checked: image, decode (by the contributor); a slip of the copyist
- *[c]erte* - read: ierte; checked: image, decode (by the contributor); a slip of the copyist
- line 6, the third and fourth signs of *anriila* - read: v, sigma; checked: image, decode (by the contributor, a second look on 26 December 2026, with the first reading known). The contributor now sees one joined sign, not in the key, and proposes z: *anzi la l'ha damnata*, "on the contrary, he condemned it". One use only, so it is not in the key.
- line 13, the last sign - read: gt (a), *colomnesa*; checked: image, decode (the same second look). The contributor now sees open_i (i): *e Colomnesi*, "the Colonna", and proposes *[che] vi ha[nn]o e Colomnesi* for the whole place. The transcription is not changed until a second reader has looked at the sign.
- *stano* - read: stano; checked: image, decode (by the contributor); the sense is not clear

## Remaining gaps

- five signs without a value - blocker: no-key-material (once each)
- *anriila*, and the signs before *colomnesa* - blocker: workable (a second reader for the signs; the contributor's second look gives *anzi* and *Colomnesi*, see Transcription doubts)
- *a[n]data*, *[c]erte* - blocker: illegible (slips of the copyist)

## Open avenues

- A second, independent copy of the signs of this leaf and of the letter of 1483.
- Other letters by Gaddi of 1482-1483 with this cipher could give the signs for names.

## Escalation

- [x] siblings: the letter of April 1483 gave the key; two other letters by Gaddi in MAP XLVIII are in clear (contributor)
- [x] clear-pages: the clear text of the letter used for the sense
- [x] known-keys: the key of 1483
- [x] print: nothing found; *Lettere* VII not seen
- [x] key-rebuild: six values added from the sense
- [x] retry: circle signs told apart again by the contributor (*c*, *b*, *i*)

## Provenance and licence

Transcription, key, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, issue #4245, MIT licence.
