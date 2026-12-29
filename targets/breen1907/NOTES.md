# A cipher postcard to Kittie Breen, Monroe, New York, 1907 (HCPortal 1515)

Status: read. All 107 signs have a value and all 30 words are English.
Key state: recovered. 22 letters; J, Q, X and Z do not occur.

Catalogue 11653. Solved by OrjanLax345 (issue #3193).

## The message

> Cute kid you are, yes kid, but what good does it do me? If I was situated differently I would have said so long ago. Now don't laugh, you r pal.

The writer does not sign. The card was posted at Monroe on 1 October 1907 and has a photograph on the other side.

## How the cipher works
Each letter has its own sign. Many signs come in pairs, and a dot tells the two apart: a square open below is A, with a dot O; a square open above is E, with a dot N; a closed square is G, with a dot H; a triangle is R, with a dot Y; a cross like X is D, with dots S. `key.tsv` lists 27 drawings, because a few letters are drawn in two ways (O, S, W, F, I).

## How it was read
From the cipher alone. The writer marks the end of nearly every word with a comma, so the lengths and patterns of the words are visible. OrjanLax345 gives the key and the checks, but not the order of the steps.

The review by the maintainers' AI agent applied the key again and got the same text. It compared the first line and a sample of the other signs with the scan on HCPortal and found no difference.

## Count
`decode.py --check` gives 107 signs in 31 pieces between commas and spaces. *differ|ently* runs over two lines and is one word, so 30 words, all read. Bryce Adams compared all nine lines with the proposed reading on the HCPortal image and found no difference (issue #4930, 29 December 2026); this was done by eye, by a person and not by an AI model, with the proposed reading at hand; it was not a separate transcription.

**Statistical test** (`docs/_validate.py`, `validation.tsv`, model en-modern): pass. The key scores -2.114 a letter; 200 random keys average -6.958, and the best key fitted to shuffled signs reaches -3.115.

## Transcription doubts
- L6 "I" - read: I; checked: image, decode; the sign is faint under the watermark of the portal.
- L5 fourth letter of "differ" - read: F; checked: image, decode; a second way of drawing F, with the left curl closed (looked at again on the HCPortal scan, 22 December 2026, by an AI agent).

M, B, C, P and V occur once each. "me", "but", "cute", "pal" and "have" fix them.

## Who read it before
Not solved on HCPortal. Not in the AI Decipherment Register (all 2,184 rows read on 21 December 2026).

## Remaining gaps
None.

## Sources
- HCPortal, cryptogram 1515: https://crypto.hcportal.eu/dashboard/cryptograms/1515
- OrjanLax345, computational-philology-cryptanalysis, commit b41b9dc, folder `stream/cat11653`.

## Provenance and licence
Transcription, key and reading: OrjanLax345, MIT License (`LICENSE`; issue #3193, which also allows use in DECODE). The image belongs to the HCPortal collection and is not included; ask before showing it on the site.
