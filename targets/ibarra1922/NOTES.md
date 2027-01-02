# ibarra1922: [Jesús D.] Ibarra to "Javier", Pénjamo, 23 December 1922: decoded, not read

Status: read by the rule for short texts (30 December 2026): 4 of 6 cipher words exact, two holes. [Page](../../docs/ibarra1922.html). The sections before "30 December 2026" are those of 22 December, when the text was decoded, not read.

CEHM-Carso, DCXXI.7.703.2 (catalogue 11450). [Scan](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/703/2/DCXXI.7.703.2.0001.jpg); it is linked, not copied.

**Decoded, not read; no held-out test.** 3 of 6 cipher words are sure under the proposed key.

[Reading](texts/t1_reading.md) · [English](texts/t1_translation.md) · [transcription](transcription.txt) · [key](key.tsv)

## Key (proposed, not validated)
Tens 2, 4, 5 stand for the row a to i or j, tens 1, 3, 9 for the row l to q, tens 6, 7, 8 for the row r to z. The units give the column, in the order 6, 8, 3, 9, 5, 7, 2; 0, 1 and 4 do not occur.

Every triple of Spanish words of 7, 8 and 7 letters (4,027 and 240 words from period books, with Obregón added by hand) was tried on the first, third and fourth runs. 320 triples agree with the repeated numbers; one also fits a three-row alphabetical table: *levantó*, *acabaron*, *Obregón*. With the numbers shuffled, 20 times, none fits. The key from these three words then gave *mur* and *dolres* in the other runs. Annealing on the same table model did not find the key: shuffled texts score as well.

## Limits
- The table is not exact: 79 as *u* (from *mur*) and 77 as *v* (from *levantó*) leave the column between them, units 5, with no letter. 75 falls there and has no value.
- No test on held-out text was possible: 37 numbers. The plan asked for 60.
- *Obregón* was not in the word list; it was added by hand.
- *Mur* may be short for Murguía. That is a guess and is not counted.
- 59 17 38 86 25 88 gives *dolres*, one letter short of Dolores. The last run gives *a san·a*; 75 has no value, and it is not read.
- No person has checked the transcription or the reading. Both readers are the same model.

## Prior work
None found on 22 Dec 2026: catalogue 11450, targets/, open pull requests with their files and issues, searched for the shelfmark, the entry number and the names. targets/felicista1922 (Craig Vander Galien) holds letters of the same network in a table of the same design with other digits; its key does not fit here. Not checked: DECODE, Cryptiana and HCPortal live, and Roberto Narváez's book of 2019. No claim of priority.

## 30 December 2026: the names (issue #5410, Tarruck Wheeler)

[Reading](wheeler_2026-12/reading.md) · [English](wheeler_2026-12/translation.md) · [key with 75 = z](wheeler_2026-12/key.tsv) · [word by word](wheeler_2026-12/words.tsv) · [output](wheeler_2026-12/decryption.txt)

The key is Brice Dudout's, unchanged but for one value. 75 = z was proposed in this project's hunt of 23 December 2026
(`research/hunt_2026-12-23/mexico5/attach.json`), from a letter of E. Torres, León, 3 February 1922
([DCXXI.4.357.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/357/2/DCXXI.4.357.2.0001.jpg)). Tarruck Wheeler, with Claude, shows that the same letter supports all three open names. In the cipher of
[felicista1922](../felicista1922/) it says that D. Manuel Azanza, of Dolores Hidalgo, asks for leave to admit Generals Murguía and Montes. At the foot
of the sheet the names stand in clear: "D. Manuel Azanza", "Murguía y Montes". And Ibarra's own letter says in clear "D. Manuel el de Dolores".

So *mur* is Mur, short for Murguía, and counts as written. *dolres* is Dolores with an o left out. *asanza* is Azanza, spelled with s. The last two are holes.
Count by script: 4 of 6 cipher words, two holes; for a text of fewer than 40 cipher words that is read.

Checked in the review by an AI agent on the scans: all 37 numbers of Ibarra's letter, and the names at the foot of the Torres letter. The numbers of the
Torres letter were not checked one by one. No person has checked anything. The Torres letter is not in the folder felicista1922.

## Transcription doubts

- fourth run, 48 - read: 48; checked: image, decode; written over an earlier number.

## Remaining gaps

- Dol[o]res: a letter left out by the writer - blocker: too-short
- Azan[z]a: written with 88 (s), and 75 = z occurs only here - blocker: too-short

## Escalation

- [x] siblings: the Torres letter of the same network names the same people; no other letter in this table is known.
- [x] clear-pages: page 1 of the letter has "D. Manuel el de Dolores" in clear.
- [x] known-keys: the key of felicista1922 does not fit (22 December 2026).
- [x] print: nothing found on 22 December 2026; Narváez 2019 not seen.
- [x] key-rebuild: no more numbers to use.
- [x] retry: the open runs were read again with the names.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Jesús D. Ibarra to Javier, 23 December 1922](https://www.ww1ciphers.com/m/4065). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 67% letter for letter. State kept: no higher state by our count.
