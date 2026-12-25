# Two coded lines on the last page of Karlsruhe, BLB, Cod. Lichtenthal 77, f. 246v, 15th century (contributed)

Status: read in part (9 of 16 words, 56.2%); key recovered from ciphertext-only.

Karlsruhe, Badische Landesbibliothek, Cod. Lichtenthal 77, f. 246v. BLB scan, https://digital.blb-karlsruhe.de/download/webcache/1000/1248267.

Under a proverb in clear stand two coded lines. The second asks God's mercy "from house to house"; the first is addressed to someone as "du" and is not read.

## The key

Line 2: each vowel is replaced by the next letter (a > b, e > f, i > k, o > p, u > x). Line 1 is in about 13 invented signs, a different key; its signs are given as letters in order of first appearance. The table is `key.tsv`. Line 2 is a German sentence with the plain vowel rule. For line 1 there is no evidence outside its 26 signs.

## How it was found

The vowel rule was tried directly on line 2 and fits every word. Line 1 was worked by hand from its word pattern and stays open.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- line 1, all signs - read: 26 signs of about 13 kinds, given as letters in order of first appearance; checked: image (by the contributor's AI model), decode; which signs are the same is a judgement on the scan, and the review did not settle it sign by sign

## Remaining gaps

- **line 1, seven words in invented signs** (blocker: too-short). 26 signs of about 13 kinds, each word pattern allowing several German words; the contributor found 54 fits, which agree only in "du", "und dir" and "ander".

## Escalation

- [n/a] siblings: two lines on the last page of a book; no other coded leaf is recorded, and whether the rest of the book was searched is not stated
- [x] clear-pages: the clear text recorded on the page is a proverb above the lines; it is not a decipherment
- [x] known-keys: the vowel rule of line 2 was tried; it does not apply to line 1, which has invented signs
- [x] print: Heinzer and Stamm 1987 (p. 191) say only that the page is partly in secret writing; web searches found no reading
- [x] key-rebuild: line 1 worked by hand from its word pattern and tested against 20,166 modern German words; 54 fits (contributor's test)
- [x] retry: the 54 fits agree only in "du", "und dir" and "ander", so no key is accepted

## Prior art

No earlier reading found by the contributor in web searches and in this repository, nor in the AI Decipherment Register (HCPortal, our copy). Heinzer and Stamm 1987 (p. 191) say only that the page is partly in secret writing.

## Images checked

Line 2 was compared with the scan and agrees. The sign list of line 1 is plausible at the scale of the scan but was not settled sign by sign.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3486. Filed by the maintainers. No person is recorded as having compared the text with the image.
