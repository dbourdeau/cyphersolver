# cotta1453d: Pietro Cotta to the Duke of Milan: a slip in cipher, no date (DECODE R5418)

Status: **read**
Key state: recovered
Method: read after matching with key from external sources.

Part of catalogue 2401, which held four letters in four keys. The other letters of Cotta in this key are in [cotta1453](../cotta1453/NOTES.md), [cotta1453b](../cotta1453b/NOTES.md) and [cotta1453c](../cotta1453c/NOTES.md). "This Doge" is taken as the Doge of Genoa and "Zohane Filipo" perhaps as Gian Filippo Fieschi: inferences, not checked.

- R5418, Archivio di Stato di Milano, Carteggio Sforzesco, cart. 1597 no. 118 (DECODE R5418): 100 of 101 cipher words, read

100 of 101 cipher words (99.0%), 324 signs. A word with a supplied, corrected or doubtful letter is a hole.

## The key

`key.tsv` has the signs of this slip with the values of the sheet (`../cotta1453/key_albertoni97_f48r.tsv`). 24 of the 70 signs stand once here, so they rest on the sheet alone.

## Checked in the review (31 December 2026)

The 101 words were counted again. 99 come straight from the key. *obserua* needs the second value of the sign 7, which has z and ob on the sheet; without it the count is 99 of 101. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the DECODE image; the contributor's table against ours sign by sign. No person has checked the signs or the reading.

## Transcription doubts

- the sign X: (reversed c with one dot) - read: er; checked: image (contributor), decode; evidence: the sheet gives er two dots and el one, but the words want er (per, letere, uolere); the same doubt stands in cotta1453
- the stroke above *suplicho* and the last sign of line 3 - read: no value; checked: image (contributor), decode
- *stato* (line 5), a blot on t - read: stato; checked: image (contributor), decode

## Remaining gaps

- the word after *zohane filipo* (3 X:, read det) - blocker: illegible; no sense found

## Escalation

- [x] siblings: the Cotta letters of cart. 1597 and 1598 in this key
- [x] clear-pages: none with the slip
- [x] known-keys: ms. Albertoni 97 f. 48r
- [n/a] print: none searched
- [n/a] key-rebuild: the sheet survives
- [x] retry: every sign was put through the key again in the review

## Credit

Mikael Hammarlind, with an AI agent: transcription, reading and translation. Issue [#5760](https://github.com/dbourdeau/cyphersolver/issues/5760).
