# SWET radiogram no. 616, Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), 7 July 1921 (catalogue 9162)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 40 of 61 words (65.6%) stand exactly in the output of the key; the sense is clear. Not the first reading: David Oranchak published a more damaged one on 21 December 2026.

Transcription, use of the key, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #4572](https://github.com/dbourdeau/cyphersolver/issues/4572), MIT licence. These notes, `decode.py` and `profile.json` were written by the review with Claude. No person has checked the reading.

[Transcription](transcription.txt) · [letter table](key.tsv) · [order and frame](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [Russian](reading.md) · [English](translation_en.md)

## The document

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 2, [PDF p. 134](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=134) and [p. 135](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=135). Berlin no. 74, count 158; handwritten, taken down by Sergeant Wierzcholski. The scan is linked, not copied.

## What it says

For Litvinov, with copies to Kursky, Tsentroevak, Unshlikht and the people's commissariat of the interior. The Reichstag ratifies the supplementary agreement on prisoners today. The amnestied are to be handed over at once; lists of about a thousand people are ready. Is the steamer Transbalt fit to carry them, with serious criminals among them, and can a Soviet destroyer escort her? No. 614 of the same day (`targets/swet1921no614`) is about the same ship.

The signature Kopp stands in the cipher text; the clear heading has no sender.

## Key

Letter table of `targets/swet1921` (Craig Vander Galien) and column order 028 (29 columns) of `targets/brodowski1921no582`, both unchanged. The early indicator gives 028; the late one gives the length 690. The other two are damaged.

Order 028 is known in two forms, which differ in the last two columns. This message needs ... 11 5 2, like nos. 582 and 586. Nos. 593 and 725 need ... 11 2 5.

## Tests

- The review decoded the message with its own script: the same text, letter for letter.
- Review, letter trigrams counted on the other SWET texts of `targets/swet1921/texts`, score per letter: this order -2.50; mean of 2,000 random orders -3.49, the best of them -3.22.
- The issue counts 41 words; the review counts 40, because *миноносцем* is followed by two letters too many.

## Prior work

[David Oranchak](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen), 21 December 2026: read in part, with the other form of order 028; a transcription, the damaged Russian output and an English summary.

## Transcription doubts

- 18 of the 148 groups - read: as in the contributor's copy; David Oranchak's copy has another or an open figure in 73875, 20439, 31011, 18200, 18401, 56045, 09665, 61210, 01401, 37353, 20161, 55220, 48275, 85128, 07251, 33881, 24241 or 51588; checked: decode; all 18 compared with the sheet by Vincent Johansson with Google Gemini ([issue #4607](https://github.com/dbourdeau/cyphersolver/issues/4607), 28 Dec 2026): 12 as in the contributor's copy, 6 overwritten and left as they are, none changed. 51588 stands as written (the sense wants 57588, *также*): a slip of the period, not a misreading here. Not checked on the sheet by the review.
- 0007 and 00110 - read: counters for 00075 and 00100, by their place; checked: decode.

## Remaining gaps

- 21 of 61 words with a wrong, missing or supplied letter - blocker: illegible (figures wrongly received; one copy known, and the two transcriptions of it do not settle them)

## Escalation

- [x] siblings: nos. 582 and 586 (same order), no. 614 (same ship)
- [x] known-keys: letter table and order 028, both held
- [x] key-rebuild: not needed
- [ ] print: *Dokumenty vneshnei politiki SSSR* IV was searched by the contributor without a result; not searched again in the review
- [ ] retry: a second copy of the message; none is known
