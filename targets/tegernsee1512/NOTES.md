# The second secret script in a monk's notebook, 1511 to 1513

Status: read. 54 of 54 words; three have one wrong sign on the page.
Key state: recovered.

Not in the catalogue; sent as a new cipher with its solution by Jacob Houtrouw (issue #3686, 24 Dec 2026, 23:12 UTC).

Munich, Bayerische Staatsbibliothek, Clm 19822 (from Tegernsee), ff. [153v](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=318), [154v](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=320), [187r](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=385), [210r](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=431), [222r](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=459), [227r](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=469), [257r](https://www.digitale-sammlungen.de/en/view/bsb00079067?page=529).

## What it is

A pocket notebook of a wandering monk, with many short notes on where and when he copied something. Two secret scripts are used. In 1877 a librarian signing "W. M." wrote the key of the first one on the last leaf, and added: "Die andere seltenere Schrift entzifferte ich nicht e. g. p. 257. 227" (the other, rarer script I did not decipher). This is that script.

The nine notes name Bruck in Moravia (1511), Goldenkron, Saalfeld, Pirna and Grüssau (April to September 1512) and Kuens near Meran (18 April 1513).

## How it was read

"Die mensis" fits a word of three signs and one of six on ff. 227r and 257r. The other words of the two leaves followed. The key was fixed there and then read the other seven passages (time stamp and result as reported by the contributor).

## Checks

- `python decode.py --check`: 54 words, 284 signs. The issue counts 284 signs.
- We compared ff. 153v, 187r, 227r and 257r with the scans: the signs agree. W. M.'s note was read too.
- 6 April 1512 was the Tuesday after Palm Sunday, 19 August 1512 a Thursday.
- Statistical test (`docs/_validate.py`, model la-letters): pass. The key scores -2.789 a letter; 200 random keys average -6.44, and the best key fitted to shuffled signs reaches -3.482.

## Who read it before

Nobody found. Clm 20015, f. 122, has an "Alphabetum secretum" that may be one of the two keys; it is not online.

## Transcription doubts

- f. 153v, last sign of imperatoriu - read: u; checked: image, decode; s is needed
- f. 210r, laurenqii - read: q; checked: image (contributor), decode; c is needed
- f. 257r, provindie - read: d; checked: image, decode; c is needed
- f. 257r, blot in octava - read: struck out; checked: image, decode
- f. 257r, e in the margin - read: e, outside the text; checked: image, decode

Checked again on 25 Dec 2026 by AI agents for Brice Dudout (issue #3912). As reported there, a first blind copy agreed on 174 of 186 signs and no sign of the transcription was changed; d, l and x differ only in the left foot, and the s of *mensis* on f. 257r has a long-tailed form. We did not repeat this. No person looked at the images.

## Remaining gaps

- none

## Escalation

- [x] siblings: all 676 images were paged by the contributor; the passages in the first script are a separate cipher
- [x] clear-pages: the clear words beside ff. 154v and 222r
- [x] known-keys: the key of the first script does not fit
- [x] print: the catalogue of 1878; Bischoff 1954 not seen
- [x] key-rebuild: every sign has a value
- [x] retry: replayed in the review

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3686. This does not cover the pictures (Public Domain Mark); none are in this folder. No person has compared the signs with the images.
