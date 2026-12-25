# A trick to make parsley grow at once, vowels as figures, Munich, BSB, Cgm 824, f. 66r, about 1400 (contributed)

Status: no write-up (read, 7 of 8 words, 87.5%, short-text floor; read with known key). The library's catalogue gives the key, so this is not a first solution of the key; eight words get a results record and no page.

Munich, Bayerische Staatsbibliothek, Cgm 824, f. 66r. BSB scan bsb00128092_00136.

Eight coded words in a short Latin recipe; the rest is in clear: "Recipe cor caprinum et sagwinem eius simul ad aliquam cultellam et semina ibi intus petrosilium et pone in fundo pigwedinem intus et crescit immediate etc."

## The key

The vowels are figures: a = 1, e = 2, i = 3, o = 4, u = 5. The other letters stand for themselves. The table is `key.tsv`. The key is in the catalogue, and the words complete the clear Latin around them.

## How it was found

The library's catalogue (Schneider) already explains the figures; the contributor applied them.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- et (line 3) - read: et, in clear; checked: image; the e is closed, unlike the open 2 of the coded *2t* in line 1. It was counted as the eighth coded word until issue #3777.
- cr2escit (end of line 3) - read: [crescit]; checked: image; a sign like the figure 2 stands before the e. The issue takes it for the figure written beside the letter; it may also be a round r, and then the word is in clear. A hole.

In the clear text, which is not cipher, "cultellam" (scutellam, a dish, would make sense), "pone" and the second "intus" are doubtful (issue #3777 finds that "pone" does not fit the letters). "sagwinem" stands without its first n on the page.

## Remaining gaps

- the last coded word, *cr2escit* - blocker: illegible. The sense is sure, the sign is not.

## Escalation

Not needed: read.

## Prior art

No earlier reading found by the contributor in web searches and in this repository, nor in the AI Decipherment Register (HCPortal, our copy). The catalogue gives no text. Sudhoff printed other pieces of this book in 1912; this one was not found there. Not checked: Ploss 1962 and Eis 1960, which both use this manuscript.

## Images checked

The coded words were read on the scan again on 25 Dec 2026: the "et" of line 3 is in clear.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3486. The correction of the last coded word: Jacob Houtrouw, with Claude (issue #3777, CC BY 4.0). Filed by the maintainers. No person is recorded as having compared the text with the image.
