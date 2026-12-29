# William Rawley's notebook: the lines in cipher, about 1626 to 1644

Status: read (29 Dec 2026). 86 of 89 cipher words (96.6%). Key state: recovered; it was already in print. Catalogue 1253.

William Rawley was Francis Bacon's chaplain and secretary. His notebook is Lambeth Palace Library, MS 2086 (formerly MS 1034), online at the [Cambridge Digital Library](https://cudl.lib.cam.ac.uk/view/MS-LAMBETH-02086/1). A few sayings in it are in cipher. James Spedding printed two of them, and the rule of the cipher, in 1859. Bryce Adams read the other two catalogue passages (issue #4931).

| Passage | Cipher words | Holes | Read | In print before |
|---|---|---|---|---|
| [f. 1r](https://cudl.lib.cam.ac.uk/view/MS-LAMBETH-02086/3), seven lines | 62 | 2 | 96.8% | Spedding, *Works* VII, p. 179, no. 1; the second saying is a shorter form of one on p. 168 |
| [f. 3v](https://cudl.lib.cam.ac.uk/view/MS-LAMBETH-02086/8), last line | 5 | 1 | 80.0% (floor for short texts) | none found |
| [f. 4v](https://cudl.lib.cam.ac.uk/view/MS-LAMBETH-02086/10), last two lines | 21 | 0 | 100% | Spedding, p. 181, no. 13 |
| [f. 9r](https://cudl.lib.cam.ac.uk/view/MS-LAMBETH-02086/19), one word | 1 | 0 | 100% | none found |

A faded sign is a hole even where the word is plain from the sense.

## The key

`key.tsv`. The figures 1 to 6 are a, e, i, o, u, y; the consonants are Greek letters (Spedding, p. 179, note 2). Bryce Adams fixed the remaining signs on f. 1r: one sign for *st*, one like an 8 for *w*, and a Greek rough breathing for *h*. No sign for q, x or z occurs.

## The two new readings

- **f. 3v**, "The friar never liked was". A proverb of the time. Bryce Adams compares Tilley F676, "What was good the friar never loved". The last sign is in a water stain; a flag and a tail are left, as in the final *s* of f. 1r.
- **f. 9r**, "K. of Silly". The word is certain, the sense is not: the Scilly isles, or the plain word. One word is no proof of a key; it rests on the other passages.

## Also seen

- f. 2r, foot: two very faint words after "Too high in the Instepp", which Bryce Adams reads "of a". They are hardly visible on the image and are not counted.
- f. 45r has a line in Greek letters (birth of Rawley's son William, 19 March 1641); it is quoted in the library's description and is not this cipher.
- Bryce Adams looked at all 100 images and found no other passage. That search was not repeated.

## Checks in the review

An AI agent compared the four passages with the library's images, sign by sign, and found no difference. `python -X utf8 decode.py --check` repeats the counts. Spedding's text was opened in a later printing of the same edition on the Internet Archive (`worksfrancisbac31rawlgoog`, pp. 407 and 410); it has the same two sayings and the same notes. No person has checked the reading.

## Transcription doubts

- f. 3v, last sign - read: s; checked: image, decode; the key gives *wa* and the sense asks for *s*; faded, counted as a hole
- f. 1r line 2, end of *yeares* and first sign of *but* - read: from Spedding; checked: image, decode; the key gives *yeare* and *ut*; washed out, counted as holes

## Remaining gaps

- f. 3v, last sign; f. 1r, three signs - blocker: `illegible`; a photograph in ultraviolet light could show them.
- f. 9r, who or what "K. of Silly" is - blocker: `too-short`.

## Escalation

- [x] siblings: all 100 images of the book (Bryce Adams)
- [x] clear-pages: the entries round the cipher lines are in clear and do not repeat them
- [x] known-keys: Spedding's key reads all passages
- [x] print: Spedding searched. Michael Kiernan's edition of the *Apophthegms* (Oxford Francis Bacon VIII, 2012) was not seen; it may print some of these lines
- [n/a] key-rebuild: the key is known
- [n/a] retry: only faded signs are open

## Credit

Bryce Adams, with Amp (Anthropic Claude): transcription, key table, readings of ff. 3v and 9r (text CC BY 4.0, code MIT). James Spedding: the key and the first readings (1859). Counts and this note: the project's review (an AI agent). The library's images are linked, not copied.
