# A secret alphabet headed "alphabetum i[n] arcamia", Kassel, 1450 to 1500

Status: read in part. 2 of 4 coded words; one is damaged and one lacks a letter.
Key state: recovered.

Not in the catalogue; sent as a new cipher with its solution by Jacob Houtrouw (issue #3706, 24 Dec 2026, 23:58 UTC).

Universitätsbibliothek Kassel, 8° Ms. chem. 20, [f. 243r](https://orka.bibliothek.uni-kassel.de/viewer/image/1673523789098/499/) and [f. 233v](https://orka.bibliothek.uni-kassel.de/viewer/image/1673523789098/480/), in a collection of recipes for inks, colours and mirrors.

## What it says

- F. 243r: *alphabetum i arcamia*, "the alphabet in alchemy", the heading of the alphabet under it. *Arcamia* is taken as a spelling of *archimia*.
- F. 233v, in a recipe for cinnabar: one word of five signs, *vi..i*. The recipe asks for *vini* (of wine); *vivi* would also fit the signs.

## The key

23 signs in two rows, with no letters beside them. In order they are the Latin alphabet of 23 letters. Twelve letters are confirmed by the heading; the rest rest on the order.

A second alphabet at the foot of f. 243r swaps the letters in pairs (a-h, b-p, c-q, d-t, e-i, f-s, g-x, k-l, m-n, o-v, r-z). The contributor found no text written in it.

## Checks

- `python decode.py --check`: 4 words, 23 sign places, two of them damaged.
- The library's image server (ORKA) shows scripts a bot check, so we did not compare the signs with the scan.

## Who read it before

Nobody found.

## Transcription doubts

- f. 243r, fifth sign - read: a; checked: image (contributor), decode; filled with darker ink
- f. 243r, eighth sign - read: t; checked: image (contributor), decode; three signs look like an 8
- f. 243r, second word - read: i alone; checked: image (contributor), decode; no stroke for an n
- f. 233v, third and fourth signs - read: open; checked: image (contributor), decode; one is blotted, one pale

## Remaining gaps

- f. 233v, the coded word - blocker: illegible; blotted on the page, *vini* or *vivi*
- f. 243r, the n of i[n] - blocker: too-short; not written

## Escalation

- [x] siblings: the 514 images were paged at small size, ff. 233r to 244v at a readable size (contributor)
- [x] clear-pages: the recipe around the word on f. 233v
- [n/a] known-keys: the alphabet stands on the page
- [x] print: the library's contents list gives no reading (as reported)
- [x] key-rebuild: the order of the rows gives all 23 values
- [x] retry: the damaged word was looked at twice by the contributor's model; it stays open

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3706. This does not cover the library's images; none are in this folder. No person has compared the signs with the images.
