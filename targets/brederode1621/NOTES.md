# brederode1621: Pieter van Brederode to the States General, 13 August and 17 September 1621, in his second cipher

Status: **read in part**
Key state: recovered
Method: key recovered from ciphertext-only.

Not in the catalogue. Two letters, mostly in clear. Scans: [inv. 6021](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/6021), [inv. 6022](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/6022). A third letter, Strasbourg, 12 August 1623 (inv. 6022, scans 0166 and 0171), was deciphered by a clerk at the time; it is in `letter_1623.txt` and is not counted. The key is not that of [brederode1605](../brederode1605/NOTES.md) or [brederode1620](../brederode1620/NOTES.md).

- 1. Heidelberg, 13 August 1621, Nationaal Archief, The Hague, 1.01.02 inv. 6021, scan 0375 left; duplicate 0379 left: 11 of 14 cipher words, read in part
- 2. Heidelberg, 17 September 1621, Nationaal Archief, The Hague, 1.01.02 inv. 6021, scan 0423 left: 2 of 4 cipher words, decoded, not read

13 of 18 cipher words (72.2%), 68 signs. Letter 2 has 2 of 4 words, which is under 60%, so it counts as decoded, not read; the warning itself is plain.

## The key

`key.tsv`. Each letter is written twice, by a number and by a sign. 38 is *haere*: recovered here from the order of the word list and three places.

## How it was found

From the ciphertext: the same sign always follows the same neighbouring numbers. The table was written down and then tested on the letter of 1623.

## Checked in the review (31 December 2026)

Every group of letters 1 and 2 was put through the table: numbers and sign give the same letter but for the two slips named by the contributor. The three signs for parties in letter 1 come from the context, and in *Isele* number and sign differ, so these four words are holes: 13 of 18 and not 17. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: letter 3 with the clerk's note, the duplicates and the clear letters of 20 August and 17 September. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- 20 for 30 and 24 for 34 (letter 1) - read: by the sign beside them; checked: image, decode; evidence: slips of the writer

## Remaining gaps

- the three signs for parties (letter 1) - blocker: no-key-material; the envoys, the princes of the Union, the States: from his clear letters, not from a key
- 119 (letter 2) - blocker: no-key-material; the end of a name
- *Isele* (letter 2) - blocker: illegible; number and sign of the first letter differ

## Escalation

- [x] siblings: the letter of 1623
- [x] clear-pages: his letters of 20 August and 17 September 1621
- [x] known-keys: his two other ciphers, no match
- [x] print: nothing found
- [x] key-rebuild: done
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key, readings and translations. Issue [#5712](https://github.com/dbourdeau/cyphersolver/issues/5712), CC BY 4.0.
