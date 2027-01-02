# A friend to his "Brother", Paris, 5 November 1700 (Brienne Collection, DB-0797), first page

Status: read (2 Jan 2027). 87 of 90 cipher words (96.7%) in 22 pieces of cipher, on the one page that is shown. Key recovered from the cipher alone.

Contributed by Mikael Hammarlind (AI-assisted): [issue #6153](https://github.com/dbourdeau/cyphersolver/issues/6153), [DOI 10.5281/zenodo.25900326](https://zenodo.org/records/25900326), CC BY 4.0.

## The text

DB-0797, Brienne Collection, Sound and Vision, The Hague (the number is that of the contributor and of the image file, DB-0797.jpg; the caption of the exhibit prints "DB-XOXO"). The first page is shown in the [Letterlocking exhibit](https://letterlocking.org/exhibit-room-4-black-chamber), which asks its visitors to decipher it. The site is under CC BY-NC 4.0: the scan is linked, not copied. Writer and addressee are not named on the page; "mon cher Frere" is a friend, not a brother ("nous sommes Pylade et Oreste").

The folders `brienne5160` and `brienne1067` are not of this collection: they are letters of the secretary of state Loménie de Brienne in the BnF, with other ciphers.

## The key

A Vigenère cipher over 24 signs: a to z without j, v and w, then a sign like the figure 4. The contributor found four shifts, 12, 20, 5 and 19, that start anew at each piece of cipher. At the review they were seen to spell the keyword **MUET** (French: mute).

## Transcription doubts

The contributor's copy A was compared with the image for all 22 pieces. Pieces are numbered as in `decryption.txt`; the contributor counts 23, because he cuts piece 14 in two (his C14 and C15), so his C16 is piece 15 here and his C21 is piece 20. Places changed, and places that stay open:

- piece 2 - read: first letter p (cacher); checked: image, decode.
- piece 4 - read: liepahr and foop (fortune, si vous), not n for p and b for o; checked: image, decode.
- piece 9 - read: c under a blot, for e (ny de fouet); checked: image, decode.
- piece 15 - read: a semicolon, not i (venger enfin); checked: image, decode.
- piece 20 - read: baa at the end (Pologne); checked: image, decode.
- piece 2, [l]a - read: q as written, the key needs g; a slip of the writer; checked: image, decode; hole.
- piece 9, n[y] - read: blotted sign; checked: image, decode; hole.
- piece 13, querel[l]e - read: h as written, the key needs g; a slip of the writer; checked: image, decode; hole.

The corrections were made with the key in view. The clear text was copied once, at the review, by an AI agent; a second reader has not checked it.

## Verification

- `python decode.py --check`: 22 pieces, 430 cipher letters, 87 of 90 words. `docs/_replay.py brienne1700 --check` reproduces.
- Every piece joins the clear sentence around it.
- Not checked: the rest of the letter; who wrote it; earlier decipherments beyond one web search and this repository.

## Remaining gaps

- [l]a, n[y], querel[l]e - blocker: illegible; two slips and a blot, the sense is clear
- the rest of the letter - blocker: needs-physical-access; the exhibit shows one page

## Escalation

- [n/a] siblings: no other letter with this keyword is known here.
- [x] clear-pages: the clear sentences of the page were used to check every piece.
- [n/a] known-keys: no other cipher of this collection is held here.
- [x] print: one web search found no print or decipherment.
- [x] key-rebuild: the keyword is complete.
- [x] retry: every piece was read again on the image with the key.
