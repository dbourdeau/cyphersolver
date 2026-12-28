# William Stephens Smith to his wife, Aranjuez, 18 June 1787: one sentence in cypher (`wssmith1787`)

Status: read (10 of 10 words, 32 letters).
Key state: partial (15 signs, all that occur; no signs known for b, d, f, j, p, q, s, u, w, x and z).

[Cipher](transcription.txt) · [key](key.tsv) · [script](decode.py) · [output](decryption.txt) · [reading](reading.md) · [search](search.py)

## Document

*Journal and Correspondence of Miss Adams, Daughter of John Adams* (New York and London, 1841), letters, p. 172 ([scan](https://archive.org/details/journalcorrespon01smit/page/172/mode/1up)). Colonel Smith, secretary to the American legation in London, writes on his way through Spain to Lisbon to his wife, Abigail Adams Smith. The manuscript was not seen; its place is not known.

He tells her that the sentence is not politics: she may keep it to herself "or laugh with mamma on the subject". In a later letter (p. 179) he supposes that she has "communicated" the sentence in cypher "from Aranjuez".

## Cipher and key

One sign, a figure or a small letter, for each letter; a stop after each word. No letter has two signs.

| 2 | 3 | 4 | 5 | 6 | 7 | 9 | b | i | m | n | o | p | r | u |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g | e | i | a | n | c | h | v | m | o | l | k | r | y | t |

## How sure is it

The text is short, so the pattern was tested. `search.py` (written by the review) tries all rows of the 12,000 most common words of the project's English list:

- the 21 best rows all read "in her letter I a. very civil to the .in.". Eight of ten words are fixed by the pattern;
- **am** and **king** are chosen by the sense. The pattern also allows "as", and "mind", "kind", "find", "wind" and others. "I" needs "am", and the letter speaks of the king;
- with the signs in random order 1 of 40 texts gave any row at all, with a score of -39 against -24.

The contributor made the same kind of search with 200 shuffled texts: three gave a row, all with far lower scores.

## What was checked

The review of 26 December 2026 (an AI agent) compared all 32 signs with the page: no difference. The scan text has "urn" where the page has "um". No person has checked the reading.

## Prior art

The edition of 1841 has no reading. The contributor found none in Katharine Metcalf Roof, *Colonel William Smith and Lady* (1929), p. 176, in volume 8 of the *Adams Family Correspondence* or on the web. The review found nothing in this project or in the HCPortal register.

## Transcription doubts

- none: clear print; all 32 signs compared with the page of 1841 (the scan text has "urn" where the page has "um")

## Second copy (issue #4472, 27 December 2026)

Claude agents for Brice Dudout copied the sentence from the image of p. 172 before they opened `key.tsv`. All 32 signs and the stops agree, and the key gives the same ten words. They had seen a few lines of `profile.json` before. That order is their own statement; the time-stamp is not from outside. One model, one pass. No person looked at the image. This checks the copy, not the choice of *am* and *king*.

## Remaining gaps

None in the text.

Not seen: the manuscript, and the letter to Abigail Adams of the same day (slip file of the Adams Papers, <https://masshist.org/adams-resources/slipfile/view_slip.php?id=052841>), which could test the reading. On p. 166 Smith thanks his wife for news that she sent in cypher; that text is not in print.

## Escalation

- [x] siblings: no other sentence in this cypher found in the book
- [x] clear-pages: the clear words around the sentence fit
- [x] known-keys: none known
- [x] print: 1841 and 1929
- [x] key-rebuild: search by word patterns
- [x] retry: search repeated by the review with another word list

## Provenance and licence

Reading, key and notes: Joshua Farrow, with Claude, issue #4254, CC BY 4.0. The book of 1841 is in the public domain.
