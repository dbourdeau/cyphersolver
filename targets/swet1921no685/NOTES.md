# SWET radiogram no. 685, Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), 21 July 1921 (catalogue 9169)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read: 79 of 83 words (95.2%) stand exactly in the output of the key. Not the first reading: David Oranchak published the order and the Russian output on 21 December 2026.

Transcription, use of the key, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #4570](https://github.com/dbourdeau/cyphersolver/issues/4570), MIT licence. These notes, `decode.py` and `profile.json` were written by the review with Claude. No person has checked the reading.

[Transcription](transcription.txt) · [letter table](key.tsv) · [order and frame](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [Russian](reading.md) · [English](translation_en.md)

## The document

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 1, [PDF p. 120](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=120). Berlin no. 248, count 167; typed copy, received on 23 July at 20:00; signed Kopp. The scan is linked, not copied.

## What it says

"Mikhalsky" no. 120, from the bulletin of the Polish foreign ministry of 18 and 19 July. The French envoy in Warsaw, Panafieu, demanded of the foreign minister Skirmunt that he follow the French line on Vilna exactly. The delegate at the League of Nations, Askenazy, got full powers and may not let the talks fail. The reason is the Baltic union, to which France attaches great importance.

No. 686 of the same day (`targets/swet1921/texts/686`) opens "continuation of no. 685".

## Key

Letter table of `targets/swet1921` (Craig Vander Galien), unchanged. The indicators give order 005 and the length 730, twice. Order 005 as it stands does not read the message. With one column moved (column 0 from place 9 to place 19 of the read-out, counted from 0) it does:

    11 12 7 1 15 24 2 6 23 10 16 25 28 8 5 13 27 9 22 0 3 19 21 17 14 26 29 4 18 20

David Oranchak published this order as 005b on 21 December 2026. The contributor shows how it comes from 005, and takes the move for a slip of the cipher clerk in this one message, since no. 686 uses 005 unchanged. That is an explanation, not a proof.

## Tests

- The review decoded the message with its own script: the same text, letter for letter.
- The review compared all 156 groups with the sheet; they agree. Three faint figures were enlarged: 010[2]0, 1482[0] and [2]0320 stand as the contributor reads them.
- Review, letter trigrams counted on the other SWET texts of `targets/swet1921/texts`, score per letter: this order -2.20; mean of 2,000 random orders -3.52, the best of them -3.22; order 005 unchanged -3.33. Of the 870 ways to move one column of order 005 this one is the best; the next gives -2.45.

## Prior work

[David Oranchak](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen), 21 December 2026: listed as read. His files have the order (`swet_open/new_orders.tsv`), a transcription, the Russian output with two open letters (`swet_open/results/summary.json`) and an English summary.

## Transcription doubts

- 01020 (group 10) - read: 2 for the fourth figure, faint; checked: image, decode. David Oranchak's copy leaves it open.
- 41223 (group 45) - read: 3; checked: image, decode. David Oranchak's copy leaves it open.

## Remaining gaps

- 4 of 83 words with a wrong or missing letter (*От*, *восемь*, *дало*, *Продолжение*) - blocker: illegible (the figures are clear on the sheet: slips of the sender or in reception; one copy known)

## Escalation

- [x] siblings: no. 686, which goes on from it, and no. 676
- [x] known-keys: the letter table; order 005 with one column moved
- [x] key-rebuild: one column of order 005
- [ ] print: *Dokumenty vneshnei politiki SSSR* IV was searched by the contributor without a result; not searched again in the review
- [ ] retry: a second copy of the message; none is known
