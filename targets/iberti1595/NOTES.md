# iberti1595: the cipher of Annibale Iberti, Madrid to Mantua, 6 April 1595

Status: **decoded, not read** here; **already known in clear** (glossed between the lines at Mantua). New here: a small part of the key, taken from the gloss.
**Key proposed, not validated**: there is one passage of 39 numbers and nothing to hold out.

Archivio di Stato di Mantova, Archivio Gonzaga, b. 604, 1595.04.06 a and b (Vestigia 6227 and 6228). Photographs: vestigia.hu, used for reading only, none
reproduced here. The record 6228 is a second copy of the same letter, with the same digits and no gloss.

## The cipher
Two-digit numbers, one per letter, with homophones: a 15, 18, 43; i 10, 31, 38; o 22, 33, 41. Marked numbers are words: a small v for small words (con, Don), two
strokes for persons (Savoia, Signor). The same number changes value with the mark: 12 is h, 12 with a v is *con*. 18 letter numbers are known; b, f, g, p, q, s, u and z are not met.

## Check (`check.py`, made after the key, not a held-out test)
33 letter numbers, 18 distinct. All 15 repeats fall on the same letter as before; best of 10,000 shuffles of the letters 7, mean 1.6. The protocol, hashed before
the transcription (`../malaspina1571/test/PROTOCOL.md`), said that no test would be claimed for this letter.

## Open
- 12v the second time: the gloss has "del", written over something else; the first time the same number is "con". Either the clerk changed the sentence or the code covers both.
- The name: gloss *Micheli* or *Michele*; numbers m-i-c-h-e-l-[10]. Who is meant was not established.

## Transcription doubts
- marks above 12, 56, 69 and 16 - read: small v on 12 and 16, two strokes on 56 and 69; checked: image; the same on both copies
- last word of the gloss - read: Micheli; checked: image, decode; retouched, the numbers settle m, i, c, h, e, l
- dark mark above 12 near the end (6227 only) - read: blot; checked: image; absent on 6228

## Prior work and what was not checked
- 23 December 2026: repository, its issues and pull requests ("Iberti", Vestigia numbers): only `gatico1582`, which names this gloss as a key tried and rejected. DECODE public search "Iberti": no record. Two web searches: nothing on this letter.
- **Not opened**: the editions of the Mantua-Madrid correspondence (*Le collezioni Gonzaga* series) and *Cheiron* 17-18 (1992), on a memorial by Iberti; the key sheets of b. 423 on DECODE were not compared. The HCPortal AI register was searched at the PR review: no record of Iberti.
- Three other letters of Iberti, 1595 (Vestigia 6225, 6230, 6232): no cipher seen on reduced photographs. 6226 and the other pages of 6231 not looked at.
- No person has checked the transcription, the key or the reading.
