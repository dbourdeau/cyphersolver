# "Iacomina de lue bela dona": a lady's name in vowel code in a law book, Munich, BSB, Clm 28178, 15th century (contributed)

Status: no write-up (read, 14 of 15 words, 93.3%, short-text floor; key recovered from ciphertext-only). A hand in the book already solved the name Jacomina and the catalogue says so; five copies of one phrase get a results record and no page.

Munich, Bayerische Staatsbibliothek, Clm 28178, ff. 48v, 51r, 103v, 126v, 148v. BSB scan bsb00105141 (f. 51r: image 105).

The same lady's name written again and again in a copy of Justinian's Codex. Whether "de lue" is a family or a place is not known.

## The key

Each vowel is replaced by the next letter: a > b, e > f, i > k, o > p, u > x. b also stands once for itself, in *bflb* (bela); the table gives a for b, so `decryption.txt` prints "aela". The table is `key.tsv`. One rule fits every copy; a hand on f. 229v of the book itself writes "Jacomina" as its solution.

## How it was found

The vowel rule, common in medieval books, was tried directly and fits every word.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- the r at the end of lxfr (f. 103v) - read: lue(r); checked: image (by the contributor's AI model), decode; not explained, a hole
- lxf (third word) - read: lue; checked: image (by the contributor's AI model), decode; the catalogue prints "Ixb", the page has lxf (compared with the scan of f. 51r in the review)

## Remaining gaps

Only the words in [ ] in `reading.md`: mended misprints or slips, and doubtful words. They are inside the limit for a read text.

## Escalation

Not needed: read.

## Prior art

The name Jacomina was already known: a hand on f. 229v partly solves the words, and the catalogue notes it. For "de lue, bela dona" the contributor found no earlier reading. Not checked: Manuscripta juridica.

## Images checked

The copy on f. 51r was compared with the scan and agrees. The other four were copied again from the scans by an AI model for issue #3777: 69 of 70 letters agree over the five copies, and the last, the r of *lxfr*, is there on a second look.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3486. Second copy: Jacob Houtrouw, with Claude (issue #3777). Filed by the maintainers. No person is recorded as having compared the text with the image.
