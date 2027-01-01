# elliberal1910fb: F. B. to M. G., private notice in El Liberal, Madrid, 16 August 1910

Status: **decoded, not read**
Key state: partial
Method: key recovered from ciphertext-only.

Not in the catalogue. A private notice of 14 cipher words that opens "M. G." and is signed "F. B.". It is another key than the notices of [elliberal1908](../elliberal1908/NOTES.md) and [elliberal1909](../elliberal1909/NOTES.md) in the same paper. The initials are not resolved.

- 16 August 1910, El Liberal (Madrid), 16 August 1910, p. 4, first column; Biblioteca Nacional de España, Hemeroteca Digital: 5 of 14 cipher words, decoded, not read

5 of 14 cipher words (35.7%), 84 signs. Five more words have a misprinted sign, *importante* two (*noticia, importante, dime, noticias, darte*), two are guesses (*detalles, besos*) and two are not read. All of these are holes.

## The key

`key.tsv`. 2 = m fits *importante* and *dime* but was not tested, so it is not used. 3 and 4 have no value; 3 = l would give *detalles*: the contributor's guess for the word, the maintainers' for the sign. *Besos* is a guess of the maintainers.

## Checked in the review (31 December 2026)

The key was applied to the corrected copy: five of the 14 words come out exactly (*paradero, enseguida, triste, sin, de*). `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the page at the library; only the contributor's clipping was seen. No person has checked the signs or the reading.

## Transcription doubts

- x617c79 (line 1) - read: noticia; checked: image (contributor), decode; evidence: a 1 stands where t is wanted
- 8 or 9 in 28 and (80) - read: 8; checked: image (contributor), decode; evidence: two holes of the same size, not certain

## Remaining gaps

- nine words with a misprint, a guess or no reading - blocker: illegible; the scan is coarse; the paper itself or a better image could settle some

## Escalation

- [x] siblings: p. 4 of 14 to 20 August 1910 has no other notice by F. B. (contributor)
- [n/a] clear-pages: none
- [x] known-keys: not the keys of the other notices in the paper
- [n/a] print: a newspaper notice
- [x] key-rebuild: seven signs
- [x] retry: every sign was put through the key again in the review

## Credit

Carlos Ortega (coforfe), with an AI agent: find, transcription, key and reading. Issue [#5651](https://github.com/dbourdeau/cyphersolver/issues/5651), CC BY 4.0.
