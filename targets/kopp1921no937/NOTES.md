# Berlin to Moscow, VIOLET radiogram 937, 6 January 1921: Belenky to the Comintern for Tomsky (catalogue 6707)

Status: in progress. Key recovered (VIOLET key 16, width 23); 6707: read in part, 58 of 91 words as received (63.7%), 33 corrected, 0 unread. Submitted by Bryce Adams with Antigravity (Gemini), issues #4809 and #4950; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [6707](ciphertext.txt) · [key](key.json) · [script](decode.py) · output of the key [6707](decryption.txt) · words [6707](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6707. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, [PDF pp. 3-4](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=3) (ff. 843-844): Toruń 074 (the catalogue has 174), received 7 January 1921 by Olejniczak, copied by Zynarski; *nr 49 berlin w145 - tschitscherin moskau - funkspruch nummer 937 vom 6 januar 1921 violet odin schest tri piat stop* (16635). It is in the Berlin mission's numbered series, but it is addressed to the Comintern for Tomsky and signed Belenky.

## Key

`key.json`. Single columnar transposition, width 23; 635 = 23 × 27 + 14, the first 14 columns are long. Sending slot of each column, from 0: `16 1 5 7 18 9 10 11 20 12 17 2 0 3 13 21 4 14 15 22 19 8 6`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. The order is in no key file of the repository, the VIOLET folders included (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 14-30 on the copy made without the key gave width 23 (+0.42 a letter, against -0.33 and -0.29 at the neighbouring widths), all 23 columns; 0 of 10,000 random keys and 0 of 10,000 shuffles with the same mask as high. Review: our own script gives the posted output letter for letter. The raw output has whole phrases (*obrazovana*, *partiino*, *sredstv net*, *nemedlenno avansom*, *kurqerom*, *v ojidanii*, *aktivno*, *kongresse*, *belenqkii*).

## Reading

To the Comintern, for Tomsky: the Bureau is formed (Rusch, Brandler, Heckert); a party commission for work in the unions is set up under the Central Committee; an official bulletin and a party trade-union paper are to appear; a campaign is opened among the unions for taking part in the Moscow congress; the budget is sent, there are no funds, money is asked at once by the NKI (NKID?) courier; the writer stays in Berlin and waits for orders; Grebelskaya and Trofimov leave for Russia; D'Aragona took part in the London congress for the Italian organisation; please send the Bureau the whole press, the trade-union press above all. Signed Belenky.

Counting rule as in kopp1920no745, with transmitted stops (`stp`) counted as received as in kopp1920no764: 58 of 91 words as received (63.7%), 33 corrected, 0 unread. Eight of the 33 are one-letter prepositions that are missing or stand as x.

## Transcription doubts

- The copy is in a hard hand. All re-readings were made with the key known. On 29 Dec 2026 the 49 groups of issue #4950 were compared with the scan: 47 stand on the sheet, two do not (vxmrn, mssep) and are not used. Seven more letters were read on the sheet by the review (transcription.md).
- The congress clause is settled: the sheet has `vaaim`, and the key gives *sredi sowzov za uchaotie moskovskom kongresse*.
- The count depends on how `stp` is counted: 54 of 91 (59.3%) if the four stops were taken as corrected words.

## Remaining gaps

- 33 corrected words - blocker: workable; most are one letter of the operator or the copyist; a blind re-reading on the scan by someone who does not know the text.
- Rusch, Grebelskaya, Trofimov, Belenky - blocker: workable; identifications not checked in the Profintern literature.

## Escalation

- [x] known-keys: compared with the repository's key files (VIOLET folders included); no match.
- [x] key-rebuild: ciphertext-only fit at width 23 (contributor).
- [ ] siblings: other Berlin messages for Tomsky or signed Belenky in parts 6-7 not searched.
- [ ] retry: blind re-reading of the corrected words on the scan (the re-reading of issue #4950 was made with the key known).
- [ ] print: Profintern history of the Berlin bureau (January 1921) not searched.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, VIOLET key 16, width 23, reading and translation (issue #4809, CC BY 4.0); re-reading on the scan (issue #4950, CC BY 4.0). Review of #4950 (AI agent, for the maintainers): seven letters. Daniel Bourdeau: catalogue 6707.
