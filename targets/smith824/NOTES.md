# smith824: a page of Wollaston in cipher in Mary Smith's recipe book, Folger V.a.682, leaf [136] verso

Status: read in full. A simple cipher in which letters change places in pairs. The text is two notes from Wollaston's *Religion of Nature Delineated*.

## The document

The volume is a book of cookery and medical recipes that belonged to Mary Smith, about 1662. It was also written in from the other end. The entry in cipher stands on an otherwise empty page, upside down to the page numbers. It has seven short lines and ends "P. 13" in clear.

## What it says

1. The Jews pray with their hats on, or when they say any of their Berakoth (blessings).
2. Whoever acts as if things were so, or not so, declares by his acts that they are so, or not so, as plainly as he could by words. If things are otherwise, his acts contradict the true propositions about them.

Both come from section I of Wollaston. He argues that actions speak, and that a wrong act is a lie told by deed. The hats are one of his examples: a sign can mean one thing in one country and another in the next.

## Date

The entry cannot be older than 1722, when Wollaston's book was first printed. So it is at least sixty years later than the date given for the recipe book, and is probably not by Mary Smith. John Clarke's [reply to Wollaston](https://www.archive.org/download/examinationofnot00claruoft/examinationofnot00claruoft_bw.pdf) (1725) cites the same maxim from "p. 13", the page number on our leaf. Which edition the writer used was not established.

## The cipher

Ordinary letters are exchanged in pairs, so the same table writes and reads:

a-y, b-p, c-q, d-s, e-l, f-t, g-v, h-w, i-m, j-k, n-o, r-u

The words are divided. Capitals follow the same table. The first word begins with a plain j (Jews). The cipher letters c, k, x and z do not occur.

## How it was read

Three letters open it: *fw* is "th" and *fwla* is "they". The pairs then follow. The table was tested in two ways that do not depend on the guess: all pairs work in both directions, and the result is the printed sentence of Wollaston.

57 of the 63 cipher words come out of the table with no change (`decode.py`, `docs/_replay.py`). `docs/_validate.py` (en-1640s): pass. The other six are slips, marked [ ] in reading.md.

## Who and what made it

Google Gemini named Wollaston as the source, without a transcription or a key. Anthropic Claude (claude-opus-5-6), working for William L. L. Williams V, then made the transcription, the key and the reading, knowing that source. On 27 December 2026 Claude compared all six lines with the Folger image a second time, sign by sign, with the transcription known; nothing changed. That was a check, not a second independent copy.

## Six slips

- buyo (pran) - read: pray; checked: image, decode; the last letter is a round o, where a was needed
- wyfs (hatd) - read: hats; checked: image, decode; the last letter was left as a plain s
- hhnlglu (wwoever) - read: whoever; checked: image, decode; the second letter is h, where w was needed
- fwyt (thaf) - read: that; checked: image, decode; the last letter was left as a plain t
- qnred (couls) - read: could; checked: image, decode; the last letter is d, where s was needed
- ba (py) - read: by; checked: image, decode; the first letter looks like b, where p was needed

## Other differences from the print

- the leaf has "if things"; the printed text has "if the things"
- the leaf has "Berakoth"; the 1750 edition has "Barakoth"
- the first sentence is shortened by the writer

## Transcription doubts

- wl (he) in line 4 - read: he; checked: image, decode; the first letter runs into the flourish of the word before
- beymoea (plainly) in lines 3 and 4 - read: plainly; checked: image, decode; crowded at the edge, with the last three letters written above the line

## Remaining gaps

- One reader, not blind: the source had been named before the transcription was made. No person has compared it with the page.
- The writer after 1722 is not known.
