# brederode1620: Pieter van Brederode to the States General, 9 July 1620: one passage in a third cipher, decoded, not read

Status: **decoded, not read**
Key state: partial
Method: key recovered from ciphertext-only.

Not in the catalogue. One passage in cipher in a clear letter. Scan: [inv. 6020](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/6020). The key is not that of [brederode1605](../brederode1605/NOTES.md) or [brederode1621](../brederode1621/NOTES.md).

- Heidelberg, 9 July 1620, Nationaal Archief, The Hague, 1.01.02 inv. 6020, scan 0362 left; a duplicate: 8 of 10 cipher words, decoded, not read

8 of 10 cipher words (80.0%), 49 signs. The 8 words have a value for every sign; the key itself is probable, not proved.

## The key

`key.tsv`. 48 signs, 28 different; the 20 repeats all fit.

## Why it is not counted as read

- The key was built from three guessed words.
- The sealed test on the envoy's report was a miss.
- A program finds strings that score better, though none makes a sentence.
- *te stryde* is rough grammar.

## Checked in the review (31 December 2026)

The 48 signs were put through the key: the contributor's words come out. The sign for the Margrave comes from the first page of the letter, so it is a hole: 8 of 10 words. The maintainers decided to enter the passage as decoded, not read, because nothing outside the letter confirms the key. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the duplicate, Rantwijck's report, the resolution of 22 June 1620 and the key books at Wiesbaden. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- last sign of the open word (0 or o) - read: 0; checked: image, decode; evidence: the word is open either way

## Remaining gaps

- the key as a whole - blocker: no-key-material; a second letter with these signs, or the key, is needed
- the word 70 12 51 36 9 0 - blocker: too-short; many words fit
- the sign for the Margrave of Ansbach - blocker: no-key-material; from the first page of the letter

## Escalation

- [x] siblings: the contributor searched Brederode's nine volumes 1602 to 1637, no second letter
- [x] clear-pages: the letter's own first page
- [x] known-keys: his two other ciphers and the Nassau key sheets, no match
- [x] print: nothing found
- [x] key-rebuild: probable key
- [x] retry: the open word tried again by the contributor

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key, reading and translation. Issue [#5715](https://github.com/dbourdeau/cyphersolver/issues/5715), CC BY 4.0.
