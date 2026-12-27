# Piero Capponi to Lorenzo de' Medici, 25 June and 5 July 1486 (MAP XLIII docs. 14 and 4; catalogue 2557)

Status: in progress. Decoded, not read: the key is right in good part, but long stretches of the output give no words.
Key state: partial.

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza XLIII: doc. 14 (cc. 32r-33v, [viewer](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56237)), 25 June 1486, catalogue 2557, with no decipherment; doc. 4 (c. 12r-v), 5 July 1486, with a decipherment above the first line and a part of the second. The images are linked, not copied.

Doc. 14: [transcription](transcription-doc14.txt) · [output](decryption-doc14.txt). Doc. 4: [transcription](transcription-doc4.txt) · [output](decryption-doc4.txt). Both: [key](key.tsv) · [script](decode.py) · [passages](reading.md) · [English of the passages](translation.md)

## What can be said

Doc. 14 speaks of hunger and thirst, of poor people who come weeping, of sums of money (4,500; 30,000) and of a promise. In doc. 4 Capponi writes about cipher letters that were caught and read by others (this part has the old decipherment), about a secretary who does not understand them, and about Pontano. A connected reading is not reached.

## Key

Both letters say at the end that they are written in the cipher "of Cappone". It is a relative of key 24 of P. D. Gabbrielli's first volume (an. 1486, Capponius Petrus; Yale, Ilardi microfilm 58, frame 58-28, [doi:10.60600/YU/XKVOWE](https://doi.org/10.60600/YU/XKVOWE), CC0), but not the same key: the vowels and some other signs have new values. Of the 86 signs in key.tsv, 60 keep the value of key 24, 17 come from the old decipherment on doc. 4, and 9 from the sense (5 in doc. 4, 4 in doc. 14).

`targets/capponi1486august` (docs. 10 and 12 of the same filza, July and August) has key 24 itself. `targets/capponi1486` (docs. 6, 8, 13) has key 21, another cipher.

## What was checked

- The review ran the key again on all 91 lines: the output is the contributor's. 2,445 of 2,507 signs of doc. 14, 621 of 625 of doc. 4 and all 92 of the deciphered lines have a value. That a sign has a value does not make its word right.
- Of the 60 values called "verbatim" key 24, 52 stand in our copy of key 24 under the same sign name. For the other eight (&, *, f, 8, 9, r, 1^a, =) the names differ; in our copy the sign 9 is i, and fa is written q.
- The seven signs h, x, q, 6, z, 4 and 9 have one value here and another in key 24. They are the first to look at on the image.
- The contributor's control with the values of key 24 and of doc. 4 alone, without a value from doc. 14, scores much better than shuffled keys. This and the passages show that the key is right in good part.
- No word count was made: the contributor gives selected passages, and the rest cannot be divided into words with confidence.
- The review did not compare the signs with the images (terms of use of the archive's site).

## Prior work

Brice Dudout (#610): list of Gabbrielli's key sheets. Malcolm McBratney (PR #1178): keys 22 and 24 as they are do not open doc. 14. fauxnatty: copy of key 24 (`targets/lorenzo1485`). Pontieri printed docs. 6 and 13 from their old decipherments. No printed text of docs. 4 and 14 is known; the notes of the edition of Lorenzo's letters were not seen.

## Transcription doubts

- signs 9 and q - read: as two signs (fa and q); checked: decode; the contributor says that they are often alike (*qme* for fame, *qrete* for farete).
- signs 4 and 4c - read: as two forms of one letter, a; checked: decode; the hand changes in the middle of c. 32r.

## Remaining gaps

- the stretches of doc. 14 and doc. 4 that give no words - blocker: workable (a second copy of the signs made without the key; then the seven signs with two values)
- 20 kinds of signs without a value (7, g, 3, revC and rarer ones; 66 places in the two letters) - blocker: workable (as above; some may be signs for names)

## Escalation

- [x] siblings: docs. 3, 6, 8, 10, 12, 13 have other keys
- [x] clear-pages: old decipherment on doc. 4 used
- [x] known-keys: Gabbrielli 21, 22 and 24
- [ ] print: Lettere di Lorenzo de' Medici, vol. IX, notes
- [ ] key-rebuild: signs with two values
- [ ] retry: second transcription

## Provenance and licence

Transcriptions, key and passages: Vincent Johansson (OrjanLax345) with Google Gemini, issue #4384, MIT licence. Edition: review with Claude. No person has checked the text.
