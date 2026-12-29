# Berlin to Moscow, VIOLET radiogram 937, 6 January 1921: Belenky to the Comintern for Tomsky (catalogue 6707)

Status: in progress. Key recovered (VIOLET key 16, width 23); 6707: decoded, not read, 20 of 87 words as received (23.0%), 64 corrected, 3 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4809; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [6707](ciphertext.txt) · [key](key.json) · [script](decode.py) · output of the key [6707](decryption.txt) · words [6707](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6707. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, [PDF pp. 3-4](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=3) (ff. 843-844): Toruń 074 (the catalogue has 174), received 7 January 1921 by Olejniczak, copied by Zynarski; *nr 49 berlin w145 - tschitscherin moskau - funkspruch nummer 937 vom 6 januar 1921 violet odin schest tri piat stop* (16635). It is in the Berlin mission's numbered series, but it is addressed to the Comintern for Tomsky and signed Belenky.

## Key

`key.json`. Single columnar transposition, width 23; 635 = 23 × 27 + 14, the first 14 columns are long. Sending slot of each column, from 0: `16 1 5 7 18 9 10 11 20 12 17 2 0 3 13 21 4 14 15 22 19 8 6`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. The order is in no key file of the repository, the VIOLET folders included (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 14-30 on the copy made without the key gave width 23 (+0.42 a letter, against -0.33 and -0.29 at the neighbouring widths), all 23 columns; 0 of 10,000 random keys and 0 of 10,000 shuffles with the same mask as high. Review: our own script gives the posted output letter for letter. The raw output has whole phrases (*obrazovana*, *partiino*, *sredstv net*, *nemedlenno avansom*, *kurqerom*, *v ojidanii*, *aktivno*, *kongresse*, *belenqkii*).

## Reading

To the Comintern, for Tomsky: the Bureau is formed (Rusak?, Brandler, Heckert); a party commission for trade-union work is set up under the Central Committee; an official bulletin and a party trade-union paper are to appear; a campaign for a congress is opened; the budget is sent, there are no funds, money is asked at once by courier; the writer stays in Berlin; Trofimov leaves for Russia; D'Aragona took part in the London congress for the Italian organisation; please send the press, the trade-union press above all. Signed Belenky.

Counting rule as in kopp1920no745: 20 of 87 words as received (23.0%), 64 corrected, 3 unread.

## Transcription doubts

- The copy is in a hard hand (r and v look alike). The re-check with the key known changed 11 letters (listed in transcription.md).
- Review, rows 1-4 of the body against the scan: the fourth group of row 2 is `vaeim` on the sheet, `vaein` in the copy. With m the key gives *moskonskom* where the copy gives *noskonskom* (perhaps *Moskovskom kongresse*; the contributor reads *mejdunarodnyi kongress*). Not changed in ciphertext.txt; a person should look.

## Remaining gaps

- Corrected words - blocker: workable; most are this hand's r/v and n/u; a blind re-reading on the scan.
- The congress clause - blocker: workable; the sheet's vaeim (copy: vaein) would make the key give moskonskom for noskonskom: perhaps 'Moskovskii kongress' where the contributor reads 'mejdunarodnyi'; not settled.
- Rusak, Trofimov, Belenky - blocker: workable; identifications not checked in the Profintern literature.

## Escalation

- [x] known-keys: compared with the repository's key files (VIOLET folders included); no match.
- [x] key-rebuild: ciphertext-only fit at width 23 (contributor).
- [ ] siblings: other Berlin messages for Tomsky or signed Belenky in parts 6-7 not searched.
- [ ] retry: blind re-reading of the corrected words on the scan; the vaeim/vaein group.
- [ ] print: Profintern history of the Berlin bureau (January 1921) not searched.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, VIOLET key 16, width 23, reading and translation (issue #4809, CC BY 4.0). Daniel Bourdeau: catalogue 6707.
