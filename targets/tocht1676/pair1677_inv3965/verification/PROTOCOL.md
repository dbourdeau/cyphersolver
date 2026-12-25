# Protocol, 25 Dec 2026: is the 2 April 1677 letter to Van der Tocht in the inv. 270 key (target tocht1676)?

Written before any value was applied by program. Disclosure: the agent writing this had seen the images, knew the published
key table, and saw by eye that several codes (424, 133, CC, 385, 336) fit; the expected result is "same key". The test is
therefore a confirmation, not a blind discovery. To limit this, cipher and clear text come from two separate copyists
(AI agents), who saw neither the key nor each other's sheet; where the protocol's author reads a word otherwise, the
blind copy is kept in the measure, even if that lowers the score.

- Key: only values already in the repository (origin/main): K1 `vandergalien/key.json`; `key7274.tsv` status K/P over it; Dudout
  table v4, status "sûr", for codes not containing the digit 0 (his 0 merges two signs). No value from the 1677 letter.
- Texts: `cipher_frozen.txt`, `clear_frozen.txt`. The four title codes (133, CC, BB, X) and the titles in the clear are left
  out (the clear has forms of address, the code has names); so are 336 and the word the copyist could not read.
- Score: 1 - Levenshtein distance / longer length, over the three passages, after y=ij, u=v, i=j, ck=k. No value = error.
- Controls: 1,000 keys with the values shuffled inside each class (letters; three-digit words), seed 20261225.
- Criterion: score >= 0.85 AND score >= best control + 0.30. One run, reported whatever it is.
- Source images 1,100 px wide only: a larger image could change single groups.
