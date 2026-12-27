# follett1928: the coded end-papers of Barbara Newhall Follett's *The Voyage of the Norman D.*

Status: read. 62 words: 61 are exactly what the key gives and one place (two bracketed signs) is unread (`docs/_replay.py`).
Catalogue: none. Submitted by Andrew Sabo (issue #3838, 25 December 2026).

## The document

Barbara Newhall Follett (born 1914) wrote *The Voyage of the Norman D., as told by the cabin-boy* (New York and London: Alfred A.
Knopf, 1928) at thirteen, about her voyage on a schooner from New Haven to Nova Scotia. The front and back end-papers carry the
same drawing: 22 lines of small pictures, with no key. The publisher's note says she amused herself with it while writing.

- Text and image: Project Gutenberg ebook 77795, https://www.gutenberg.org/ebooks/77795 (the drawing is `images/letter.svg`).
- **Rights.** Project Gutenberg gives the book as public domain in the USA (published 1928). Its position in other countries was
  not established, so the drawing is linked and not copied here, and only the short coded text is quoted.

## What it says

The ghost of "J. F.", pirate and once captain of the *Walrus*, greets "Jas. Hook" from his bed of coral, salutes him as comrade
and brother, and hands over a chart of treasure known only to himself and his mate Bones. The cast is from two children's books:
Captain Flint, his ship *Walrus* and Billy Bones are in Stevenson's *Treasure Island*, where the map is signed J. F.; Captain
James Hook is from Barrie's *Peter Pan*.

## The code

One small picture for each letter: 23 pictures, for every letter but q, x and z (`key.tsv`). Words are divided, though the
spacing is irregular. A small dot or cross ends a sentence, a ribbon-like mark serves as a comma, and a small ring at the end of
line 14 joins *sal-* to *ute*. The picture names in `transcription.txt` are labels chosen for this work.

## How it was read

1. The submitter's agents labelled the pictures from the Gutenberg image and wrote them out line by line.
2. The key came from the coded text: the repeated *ship skull anchor . / cutlass dagger dagger knife* is *Jas. Hook*; then *ye*,
   *of*, *and* and the rest.
3. A second agent, working from the image alone with a hill-climbing search, found the same 23 values and the same letters on
   21 of 22 lines (submitter's account).
4. Review, 25 December 2026: an AI agent compared all 22 lines with the image and found the transcription and the reading in
   agreement; the submitter's script was run and gives the recorded text. No person has checked it.

## Transcription doubts

- line 12 - read: two solid fish in round brackets, left without a value; checked: image, decode; as letters they would give *ee*, which
  makes no sense there. Perhaps an ornament or a word left out.

## Remaining gaps

- line 12, the two bracketed fish - blocker: too-short; they occur once, and the sentence does not show what is meant.

## Escalation

- [x] siblings: a coded letter of 1928 to Norman Donaldson exists; the submitter reports that it uses a larger set of signs. It is not read here.
- [x] clear-pages: the text of the book has no solution (submitter's search of the Gutenberg text)
- [ ] print: the 2024 Farksolia edition and *A Life in Letters* (2015) were not seen
- [x] key-rebuild: all 23 values are fixed; the two fish are not explained by them
- [x] retry: line 12 looked at again on the enlarged image in the review; no change

## Statistical validation

`docs/_validate.py` (25 December 2026) on `validation.tsv` (239 signs, the key's own output), model en-modern: **pass**. The key scores
-2.541 per letter; 200 random keys average -7.537 (z = 9.2); keys fitted to shuffled text reach -4.303 at best (z = 14.0).
