# A cipher postcard to Guinevere Laubenstein, Appleton, Wisconsin, 1908 (HCPortal 1499)

Status: read. All 138 signs have a value and all 37 words are English.
Key state: recovered. 22 letters; J, Q, X and Z do not occur.

Catalogue 11654. Solved by OrjanLax345 (issue #3296).

## The message

> Dear Guin, I soppose that you were rather surprised to have me call you up. Was awfully sorry I didn't see you, but never mind, I will some time. I hope you will ans this. "Kiddo" Ged

The card was posted at Marion, Wisconsin, on 14 November 1908 at 8 p.m. *Guin* is the addressee, Guinevere. The writer signs *"Kiddo" Ged*; who that is, is not known. *Kiddo* may also belong to the sentence before it.

The picture side shows Garfield Avenue in Marion and has a message in clear, about a dance and a vacation. It does not repeat the cipher.

## How the cipher works
Each letter has one sign. A to I are the figures 1 to 9. The other letters are punctuation marks and small signs: ? is R, = is W, a semicolon is O, a dash is N and a dash with a dot under it is S. T has one cross stroke and U has two. Full list in `key.tsv`.

## How it was read
From the cipher alone. OrjanLax345 used the name on the card only to check *Guin*. The order of the steps is not stated.

In the review by the maintainers' AI agent every sign was compared with the scan on HCPortal. Two notes differ from the issue:
- E is the figure 5, with its top stroke set apart at the right. So A to I are 1 to 9 without a gap.
- L6, third sign: a dark dot stands under the dash, on the printed R of "CORRESPONDENCE". It is S, and the word is *was*. The issue read a dash (*wan*) and proposed *was*.

## Count
`decode.py --check` gives 138 signs in 40 pieces between spaces. *aw|fully* and *m|ind* have a gap inside, and *did|nt* runs over two lines, so 37 words, all read.

**Statistical test** (`docs/_validate.py`, `validation.tsv`, model en-modern): pass. The key scores -1.904 a letter; 200 random keys average -7.285, and the best key fitted to shuffled signs reaches -3.880.

## Transcription doubts
- L6 third sign of "was" - read: S; checked: image, decode; the dot lies on a printed letter.
- L2 "soppose" - read: O, as the writer put it; checked: image, decode.
- L10 "this" - read: THIS; checked: image, decode; the postmark lies over H and I.

B, C, F and K occur once each. *but*, *call*, *awfully* and *kiddo* fix them.

## Who read it before
Not solved on HCPortal. Not in the AI Decipherment Register. JOPPA5/hcsolve (hcp-1499) has a tentative transcription and no reading.

## Remaining gaps
None.

## Sources
- HCPortal, cryptogram 1499: https://crypto.hcportal.eu/dashboard/cryptograms/1499
- OrjanLax345, computational-philology-cryptanalysis, commit 025ef94, folder `stream/cat11654`.

## Provenance and licence
Transcription, key and reading: OrjanLax345, MIT License (`LICENSE`; issue #3296, which also allows use in DECODE). The image belongs to the HCPortal collection and is not included; ask before showing it on the site.
