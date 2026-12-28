# Chicherin to Litvinov, Moscow to Copenhagen, dispatch 378, 23 February 1920: the English text of Lenin's answers to Karl von Wiegand (catalogue 9490)

Status: in progress. Decoded, not read. Decoded with the known ROSSIA order of 6217; the English is clear, but only 40 of 118 words (33.9%) stand as the key gives them (510 of 639 cells; 29 lost, 100 differ). Submitted by minimumnz with Claude, issue #4604; no person has checked the reading.

[Transcription](transcription.txt) · [order](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [reading and count](reading.md) · [count script](count.py)

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.653, part 3, [PDF p. 19](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=19) (lower) and [p. 20](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=20) (upper): radio 1445, Chicherin to Litvinov, Moscow to Copenhagen, dispatch 378, 23 February 1920, 18:30, indicator 43639. 124 groups as received; five more are lost where the clerk wrote a question mark.

## Key

Single columnar transposition, 25 columns, 639 letters (the last three figures of 43639), filled by rows. Columns sent in this order, from 0: `5 7 9 17 4 1 3 23 15 8 12 13 10 19 11 14 18 22 0 2 20 6 21 24 16`. This is the order of 6217 in `targets/rossia1920` (`keys.json`) and of 43975 in `targets/chicherin1920no576`; the contributor predicted it from the indicator (43 as in 43975) before decrypting. `python decode.py --check` rebuilds `decryption.txt`.

The 25 lost letters must stand after group 24 (vokte), not after nitwt as the issue's text says: only there do they fall where the issue's own grid has them (column 1, rows 1-16, and column 4, rows 18-26). The review placed them there and got the issue's grid letter for letter. Three six-letter groups lose their sixth letter and four four-letter groups get one lost letter at the end; the last six letters (tvettw) do not fit.

## Tests

- Contributor: of the 48 orders in the project's files only this one gives English (word-coverage 123 to 128; every other order 45 or less; 40 random orders at most 48; 40 letter-shuffled copies with the right order at most 36); only the length 639 of 630 to 649 gives English. Not repeated by the review.
- Review: the order and the grid reproduced; `count.py` checks every unbracketed letter of `reading.md` against the key output: 510 of 639 cells, 40 of 118 words.
- Brice Dudout (issue #4604, 28 Dec 2026): the Boston American of 21 February 1920, p. 2 ("Soviet Offers Peace to Whole World", signed LENINE) prints answer 10 in the same English version; it settles 9 of the 100 differing cells, all in the direction of the reading. Answer 9 is not in that printing.

## Prior work

The interview is printed (Lenin, *Collected Works*, vol. 30, answers of 18 February 1920, translated from the Russian manuscript; New York Evening Journal and other Hearst papers of 21 February 1920). The cable's English differs from the *Collected Works* ("journeymen" for "handicraftsmen"). No decipherment of this telegram was found in the repository, its issues or the web. Dispatch 338 (9488 in `targets/rossia1920`) is the other English telegram of the series.

## Transcription doubts

- 100 cells where the copy has another letter than the English needs, mostly c/e, k/h, n/u, a/o - read: as received; checked: decode; the scan not looked at by the review. Many may be misreadings here rather than the clerk's: a reading of these places on the scan, blind to the English, may raise the count.
- toi[l]ers (`toi.er`), [under] (`lndcr`), [tenth] (`p.euth`) - read: guesses; checked: decode.
- tvettw, the last six letters - read: not used; checked: decode.

## Remaining gaps

- 78 of 118 words with a lost or differing letter - blocker: workable; read the differing cells on the scan blind to the English; answer 9 in another Hearst paper of 21 to 23 February 1920 would test every bracket of rows 1 to 15.
- 25 letters of the five lost groups - blocker: illegible; no second reception known.

## Escalation

- [x] siblings: 9489 (radio 1444) and 9474 (radio 1446), sent just before and after, do not read with any known order (contributor).
- [x] clear-pages: no gloss on the sheets.
- [x] known-keys: the order of 6217, predicted from the indicator.
- [x] print: answer 10 checked against the Boston American (Brice Dudout); answer 9 not found in print in the cable's English.
- [ ] retry: blind re-reading of the 100 differing cells on the scan.

## Credit

minimumnz with Claude: transcription, matching of the order, reading (issue #4604, CC BY 4.0; the page images are not covered). The order of 6217: targets/rossia1920 (Craig Vander Galien). Brice Dudout: the check against the Boston American. Daniel Bourdeau: catalogue 9490.
