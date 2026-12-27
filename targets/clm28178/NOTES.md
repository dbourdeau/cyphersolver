# "Iacomina de lue bela dona": a lady's name in vowel code in a law book, Munich, BSB, Clm 28178, 15th century (contributed)

Status: no write-up (read, 14 of 15 words, 93.3%, short-text floor; key recovered from ciphertext-only). A hand in the book already solved the name Jacomina and the catalogue says so; five copies of one phrase get a results record and no page.

Munich, Bayerische Staatsbibliothek, Clm 28178, ff. 48v, 51r, 103v, 126v, 148v. BSB scan bsb00105141 (f. 51r: image 105).

The same lady's name written again and again in a copy of Justinian's Codex. Whether "de lue" is a family or a place is not known.

## Seven more places (issue #4105, 26 Dec 2026)

Hauke's catalogue (1986, p. 105) lists twelve places. The seven below are rubbed or stained, so they are not in `transcription.txt` and not in the count. [ ] marks what is lost or guessed from traces, ? a doubtful letter. "Scan" is the image number of bsb00105141.

| leaf | scan | what can be seen |
|---|---|---|
| 37v | 78 | `. k b [c] p m k n b . d f . l [x] f`, then a pale stroke |
| 89v | 182 | `k? [.] c p m? k? [..]`, very rubbed; probably the name |
| 134r | 271 | `. k b [..] m k? n? b? [.] d f . l [x] f`, pale; the second model has k, n and b without doubt |
| 171r | 345 | above: `k? b? [..] m? k? n b .`; lower, in a pen frame: `[k .....] n b . d f .`; under that a line with only `p` and `. d f` clear |
| 192v | 388 | `. k [....] k n b . d f .`, second line `l [.] f` |
| 226v | 456 | `k [....] k? n b . d f l [...]` |
| 229v | 464 | in a stain: `[........] . d f [...] f .`; issue #3777 had seen it |

With the key the six from 37v to 226v give *iacomina*, whole or in part, and all but 89v go on with *de* or *de lue*. On 229v only *de* is sure. A second AI model (Gemini), which was not told the solution, copied six of the seven, all but 89v. It agrees, but it mostly writes *h* for the second letter of *df*, and once *t* for the first. The shape alone does not settle the *f*; the key needs it.

**Clear words beside the name.** On f. 171r the first line in the pen frame, directly over a coded copy, is *hebraych[a] quodammodo*, "Hebrew, in a manner of speaking". The last letter of the first word can be *a* or *e*; the contributor first gave *e* and prefers *a* after the second copy. It may be a remark on the coded letters; that is not shown. On f. 229v the line that Hauke cites for "Jacomina" ends in *de l* and a few strokes; "de lue" would fit but is not proved.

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

The name Jacomina was already known: a hand on f. 229v partly solves the words, and the catalogue notes it. For "de lue, bela dona" the contributor found no earlier reading. Manuscripta juridica (no. 5569, seen by the contributor of issue #4105 in a stored copy) lists among the owners "Jacobus Boni ma. de Luebeka", without a leaf, and "Jacobus de Fi.", f. 171r; the contributor takes both for attempts at these same lines, which is a guess.

## Images checked

The copy on f. 51r was compared with the scan and agrees. The other four were copied again from the scans by an AI model for issue #3777: 69 of 70 letters agree over the five copies, and the last, the r of *lxfr*, is there on a second look.

For issue #4105 the maintainers' AI agent looked at ff. 37v, 171r and 192v: a coded entry stands on each at the place described, and *quodammodo* and *df* are clear on f. 171r. The rubbed letters were not checked one by one, and the other four leaves were not opened.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3486. Second copy: Jacob Houtrouw, with Claude (issue #3777). Seven more places and the clear words on f. 171r: Joshua Farrow, with Claude and Gemini, CC BY 4.0 (issue #4105). Filed by the maintainers. No person is recorded as having compared the text with the image.
