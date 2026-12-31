# An alchemist's recipe book with the ingredients in cipher, Marburg, Ms. 25

Status: read. 258 of 270 cipher words (95.6%); 7 are doubtful and 5 are not read.
Key state: recovered; a key table is also in the book.

Not in the catalogue; it was a lead in `research/hunt_2026-12-21/mss_museums/held.json` ("manifest 404"; it opens). Sent as a new cipher with its solution by Jacob Houtrouw (issue #3657, 24 Dec 2026, 22:18 UTC).

Marburg, Universitätsbibliothek, Ms. 25, 119 leaves, about 1572 ([manifest](https://archiv.ub.uni-marburg.de/eb/2022/0015/manifest.json), 249 images, Public Domain Mark). A working recipe book in Latin with some German. Single words, mostly metals and ingredients, are in cipher on ff. 1r to 100r and 120v.

## The key in the cover

Inside the front cover an 18th-century hand wrote "Chiffre dieses Ms." and 19 signs over the letters A to V. The cipher could therefore be read then. The contributor says that the key was made from the pages and time-stamped at 21:26 GMT on 24 December 2026, and that the cover was opened at 21:39. We have not seen the time stamp.

## How it was read

On f. 19r a powder is taken "cum [six signs] tua ieiuno stomacho", with your ... on an empty stomach: *saliua*. *Terre tenacis*, *argentum vivum*, *vitrioli* and *nucis* followed.

## Count and checks

- `python decode.py --check`: 270 words. The issue says 269; the table in it holds 270 by our count, and we did not find the reason for the difference of one.
- Not read: *adebasi* (29r), *cegi* (30r), *otod* or *etod* (37v), *naticum* (61v), *slegl* (67r).
- Doubtful, counted as not read: *gemeni* (11r), *ac* (12r), *sang* (18v), *rat* (28r, 63r), *cernem* (29r), *lue* (36r).
- *Auram* (14v), given as "air(?)", is counted as read. Without it the share is 95.2%.
- We compared f. 19r and the table in the cover with the images: *terre tenacis*, *porcini*, *tegilar~*, *saliua* and *argent~ vivum* agree.
- Two transcriptions by the contributor's model agree on 1,634 of 1,696 signs (as reported).
- Statistical test (`docs/_validate.py`, model la-letters): underdetermined. The key scores -2.705 a letter; 200 random keys average -5.819, and the best key fitted to shuffled signs reaches -3.898. A solver started from a random key on the real signs scores -2.686, a little above our key, so the test alone does not fix each letter; the old table in the cover does.

The row of characters on f. 118v is a charm and not this cipher.

## Who read it before

The writer of the table had the key. No reading of the words has been found; the catalogue of 2002 leaves them out (as reported).

## Check by a second reader (30 December 2026)

An AI agent for Brice Dudout copied the 25 cipher words of ff. 19r, 19v and 21r without our files open (issue #5434). 152 of 155 letter signs agree, and the three others are settled for our copy by the shapes. The old table inside the front cover ("Chiffre dieses Ms.", in a later hand) gives the same letters for its 19 signs. It has no Q and no K. In `decryption.txt` the end stroke `~` is written `(m)`; no *m* stands on the page there. The words listed as open were not part of the check, and we did not compare the images again.

## Transcription doubts

- N and B, about ten words - read: by the word; checked: image (contributor), decode; the two signs look alike. On ff. 19v and 21r the link stroke tells them apart: in N it rises from the foot of the stem, in B it leaves the top (issue #5434; not tried on the other pages)
- f. 37v, otod - read: o or e at the start; checked: image (contributor), decode
- f. 19r, porcini, sign 2 - read: o; checked: image, decode; its upright is double
- f. 29r, sangbinem - read: b; checked: image (contributor), decode; n or u is needed (*sanguinem*)

## Remaining gaps

- adebasi, cegi, otod, naticum, slegl - blocker: open-codes; all letters given, no word found
- gemeni, ac, sang~, rat, cernem, lue~ - blocker: open-codes; a sense is likely, not sure

## Escalation

- [x] siblings: ff. 1r-100r and 120v, all leaves with cipher found by the contributor
- [x] clear-pages: the clear words of every sentence
- [x] known-keys: the table inside the cover, used only as a check
- [x] print: the catalogue of 2002 (as reported); no edition found
- [x] key-rebuild: every sign has a value
- [x] retry: the open words were read twice by the contributor's model

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3657. This does not cover the pictures (Public Domain Mark); none are in this folder. No person has compared the signs with the images.
