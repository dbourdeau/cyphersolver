# SWET radiogram no. 301, Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), 27 April 1921 (catalogue 9085)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 65 of 98 words (66.3%) stand exactly in the output of the key; the sense is clear.

Transcription, use of the key, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #4565](https://github.com/dbourdeau/cyphersolver/issues/4565), MIT licence. These notes, `decode.py` and `profile.json` were written by the review with Claude. No person has checked the reading.

[Transcription](transcription.txt) · [letter table](key.tsv) · [order and frame](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [Russian](reading.md) · [English](translation_en.md)

## The document

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 4, [PDF p. 57](https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=57) and [p. 58](https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=58). Berlin no. 406; handwritten, station of Toruń; signed Kopp. The scan is linked, not copied.

## What it says

It goes on from no. 300 of the same day. Riga has given Warsaw only a bare assurance that it was always neutral between Poland and Lithuania. The Polish government will take no serious step over Vilna before Upper Silesia is settled, because a move against Kovno would turn the League of Nations and England against it. Afterwards it will have its hands free, whatever London, Geneva or Rome say. The Belvedere (Piłsudski) and Witos agree.

The name at the end stands as *раеласкии* and is read Raevsky, two figures being exchanged; the contributor finds the same source under no. 316 of 29 April.

## Key

Letter table and column order 045 (26 columns) of `targets/swet1921`, both by Craig Vander Galien and both unchanged. The indicators give 045's number 046 and the length 788 twice.

The frame needed two repairs by the contributor. The counter 00025 is missing and only five dots stand there: four groups too few before 00050, so the dots stand for five lost groups. Between 00075 and 00100 there is one group too many: 35067 is taken out, as a mixture of its neighbours 30367 and 35853. Then the length is exactly 788.

## Tests

- The review decoded the message with its own script: the same text, letter for letter.
- Review, letter trigrams counted on the other SWET texts of `targets/swet1921/texts`, score per letter: this order -2.32; mean of 2,000 random orders -3.50, the best of them -3.25.
- All 26 figures lost at the dots fall into one column (counted from 0, column 2). Of the 72 words this column and two blots do not touch, 65 are whole, by the contributor's count.

## Prior work

[David Oranchak](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen), 21 December 2026: a transcription; the same order 045 tried with another repair of the frame; listed as not read.

## Transcription doubts

- 68691, 40343, 10381, 97800 - read: 8, 0, 1 and 8 for the figure where David Oranchak's copy has ?, 8, 7 and 5; checked: decode, and by the contributor on an enlarged image. All other groups are the same in both copies.
- 6755? and 31?19 - read: open, overwritten or blotted; checked: decode.
- 35067 - read: taken out, see Key; checked: decode.

## Remaining gaps

- 33 of 98 words with a wrong, missing or supplied letter - blocker: illegible (26 figures were lost on the air, others wrongly received; one copy known)

## Escalation

- [x] siblings: nos. 299 (`targets/kopp1921no299`), 300 and 316
- [x] known-keys: letter table and order 045, both held
- [x] key-rebuild: not needed
- [ ] print: *Dokumenty vneshnei politiki SSSR* IV was searched by the contributor without a result; not searched again in the review
- [ ] retry: a second copy of the message; none is known
