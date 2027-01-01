# janssens1811: Governor-General Janssens to the Minister of the Navy and Colonies, Batavia, 22 June 1811, letter no. 1 in number code

Status: **read in part**
Key state: partial
Method: key recovered based on adjacent plaintext.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Not in the catalogue. The letter is wholly in numbers. The ministry deciphered nos. 2 to 5 of the same code; for no. 1 no decipherment is in the volume. Scans: [inv. 12](https://www.nationaalarchief.nl/onderzoeken/archief/2.01.27.05/invnr/12), [inv. 26](https://www.nationaalarchief.nl/onderzoeken/archief/2.01.27.05/invnr/26). Copy B has the date in cipher, which copy A leaves out; the finding aid gives 20 June, the date of another letter. Catalogue 2784 (Kew, ADM 1/1808/193) lists three cipher letters of the same governor, probably copies of nos. 1 to 3; nobody here has seen them, so that entry stays open. [batavia1800](../batavia1800/NOTES.md) names the same file.

- No. 1, Batavia, 22 June 1811, Nationaal Archief, The Hague, 2.01.27.05 (Dutch division of the Ministry of the Navy and Colonies), copy B: inv. 26, scans 10 right and 11 left; copy A: inv. 12, scan 188 right: 88 of 116 cipher words, read in part

88 of 116 cipher words (75.9%), 138 signs. 70 words come from the clerks' key alone (60.3%), 18 more need a value worked out by the contributor. A word that rests on one place only is a hole.

## The key

`key.tsv`: kind *clerk* = the ministry's decipherments of nos. 2 to 5, *here* = worked out by the contributor with a second witness, *context* = one place only (a hole), *open* = no value. The clerks' sheets are copied in `clerks_nos2-5.txt`. A number has several forms (102 = *peu* / *peut*); `replay.py` takes the form that the reading uses.

## Nos. 2 to 5

Deciphered by the ministry in 1811 or later. They are the source of the key and are not counted here.

## Checked in the review (31 December 2026)

The clerks' values were applied to copy B: 113 of 168 numbers covered, 20 open, none of the open ones twice, and the output is the contributor's. Of 116 words 20 are open and 8 rest on one place, so 88 are read. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the scans, the clerks' sheets, Janssens's clear letters, De Jonge, Van Deventer, Colenbrander and Collet. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- 948 or 448 (after 1137 899) - read: 948; checked: image (contributor), decode; evidence: copy B has 948, copy A 448; the number is open either way

## Remaining gaps

- 20 numbers (573, 1027, 899, 948, 50, 708, 550, 333, 628, 306, 453, 901, 1160, 442, 645, 335, 476, 457, 344, 305) - blocker: no-key-material; each stands once and in no other letter of the code
- 8 words that rest on one place (*détestent*, *l'affront*, *regarde*, *Anglais*, *j'espère*, *attachant*, *trésors*, *malédiction*) - blocker: no-key-material; no second place
- Janssens's own copies - blocker: needs-physical-access; Nationaal Archief 2.21.092, inv. 75, not digitised; may have the clear text

## Escalation

- [x] siblings: nos. 2 to 5 of the same code
- [x] clear-pages: his letters of 16 and 21 June and 20 December 1811
- [x] known-keys: the clerks' sheets
- [x] print: De Jonge, Van Deventer and Colenbrander searched by the contributor; Collet 1910 not seen
- [x] key-rebuild: 28 values added
- [x] retry: every number was looked up again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription of no. 1 and of the clerks' sheets, 28 further values, reading and translation. Issue [#5766](https://github.com/dbourdeau/cyphersolver/issues/5766), CC BY 4.0.
