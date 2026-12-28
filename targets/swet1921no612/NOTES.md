# SWET radiogram no. 612, Zarkh (Berlin) to Andrei Lezhava, through Georgy Chicherin (Moscow), 7 July 1921 (catalogue 9161)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 41 of 69 words (59.4%) stand exactly in the output of the key; the sense is clear.

Transcription, column order, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #4564](https://github.com/dbourdeau/cyphersolver/issues/4564), MIT licence. These notes, `decode.py` and `profile.json` were written by the review with Claude. No person has checked the reading.

[Transcription](transcription.txt) · [letter table](key.tsv) · [order and frame](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [Russian](reading.md) · [English](translation_en.md)

## The document

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 2, [PDF p. 133](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=133) and [p. 134](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=134). Berlin no. 73, count 131/130; handwritten, taken down by Sergeant Wierzcholski. The scan is linked, not copied.

## What it says

Zarkh answers two telegrams of 2 and 5 July (no. 2430/4017 and 4018). From August 1920 to 1 June 1921, 380 million marks' worth was bought; 298 are paid and 82 remain. Stomonyakov took a detailed statement on 6 July, to hand over to Lezhava. The number is 192a; no. 613 is passed on to Mogilevsky.

Several number words are damaged (*два* twice, *девять*, *нуль*), but the sum agrees: 298 + 82 = 380. The clear heading names only Chicherin; the sender and the addressee come from the text. The contributor points out that no. 604 of 5 July (`targets/swet1921/texts/604`) is signed by Zarkh with nos. 185a and 187a, and no. 618 of 8 July (`targets/zarkh1921no618`) with no. 194. The contributor takes Mogilevsky for Solomon Mogilevsky of the Cheka's foreign department; the telegram gives only the surname.

## Key

Letter table of `targets/swet1921` (Craig Vander Galien), unchanged. Column order 002, 29 columns, found by the contributor on this message alone:

    13 24 0 21 5 2 1 7 10 15 25 20 28 18 26 14 6 12 23 16 19 27 8 11 4 9 3 22 17

It is in none of the order lists of this repository, and not in the order files on David Oranchak's page.

One group was lost before the counter 00025, which stands one group early. The contributor puts it fourth in the body: there both pairs of indicators agree (order 002, 492 figures). The figures of that group are unknown and left open.

## Tests

- The review decoded the message with its own script: the same text, letter for letter.
- Review, letter trigrams counted on the other SWET texts of `targets/swet1921/texts`, score per letter: this order -2.47; mean of 2,000 random orders -3.52, the best of them -3.25; the best single exchange or move of columns -2.58.
- Review: the separate transcription on David Oranchak's page, decoded with the same order, gives the same text with a few other letters (it has *второго* whole, where the contributor's first copy gave *втоинго*; the sheet has 86368, see below). So the order does not hang on one copy of the sheet.
- Contributor, not repeated: a search over widths of 17 to 36 columns gives one clear peak at 29.

## Prior work

[David Oranchak](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen), 21 December 2026: a transcription, listed as not read; the search files there try 29 columns without finding this order.

## Transcription doubts

- 16 of the 107 groups - read: as in the contributor's copy, except line 7 group 2; David Oranchak's copy has another or an open figure in 88904, 19923, 56452, 47242, 22181, 64241, 86368, 48381, 37870, 59301, 63372, 39054, 96975, 65606, 30382 or 19393; checked: all 16 compared with the sheet by Vincent Johansson with Google Gemini ([issue #4607](https://github.com/dbourdeau/cyphersolver/issues/4607), 28 Dec 2026): 10 as in the contributor's copy, 5 overwritten or blotted and left as they are, and one changed.
- 86368 (line 7, group 2; first copied 26368) - read: the first figure is an 8, as in David Oranchak's copy; it gives *второго* for *втоинго*; checked: on the sheet by the contributor (#4607) and by the review (28 Dec 2026).
- 1511. and ..... - read: one figure and five figures lost, as on the sheet; checked: decode.

## Remaining gaps

- 28 of 69 words with a wrong, missing or supplied letter - blocker: illegible (figures lost or wrongly received; one copy known, and the two transcriptions of it do not settle them)

## Escalation

- [x] siblings: nos. 604, 611, 614, 615 and 618 of the same days
- [x] known-keys: the letter table; no held order reads it
- [x] key-rebuild: order 002 found on the message
- [ ] print: *Dokumenty vneshnei politiki SSSR* IV was searched by the contributor without a result; not searched again in the review
- [ ] retry: a second copy of the message; none is known
