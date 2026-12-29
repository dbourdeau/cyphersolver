# Berlin to Moscow, VIOLET radiogram 928, 4 January 1921: Kopp on a police order and his note to the cabinet (catalogue 6715)

Status: in progress. Key recovered (VIOLET key 50, width 21); 6715: decoded, not read, 21 of 46 words as received (45.7%), 20 corrected, 5 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4808; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [6715](ciphertext.txt) · [key](key.json) · [script](decode.py) · output of the key [6715](decryption.txt) · words [6715](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6715. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, [PDF p. 11](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=11) (f. 851): Toruń 157, received 6 January 1921 by Grajkowski, copied by Zynarski; *berlin 38 w85 - tschitscherin moskau funkspruch nummer 928 vom 4 januar 1921 violet piat nul tri tri tschetyre stop* (50334), closing `50334 kopp ar`.

## Key

`key.json`. Single columnar transposition, width 21; 334 = 21 × 15 + 19, the first 19 columns are long. Sending slot of each column, from 0: `18 8 14 9 19 10 5 2 4 0 16 20 7 1 13 11 6 12 15 17 3`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. The order is in no key file of the repository, the VIOLET folders included (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 14-29 on the copy made without the key gave width 21 (+0.55 a letter, against +0.06 and -0.01 at the neighbouring widths), all 21 columns; 0 of 10,000 random keys and 0 of 10,000 shuffles with the same mask as high. Review: our own script gives the posted output letter for letter. The raw output has whole phrases (*deviatqsot piatnadcatq a takje*, *stop moe kategoricheskoe trebovanie ob*, *poslujit predmetom obsujdeniia*).

## Reading

In addition to his radiograms 914 and 915, Kopp reports a declaration about a police order on the one-sided use of arms; his categorical demand that the order be cancelled; his note will be discussed at the next cabinet meeting. Signed Kopp.

Counting rule as in kopp1920no745: 21 of 46 words as received (45.7%), 20 corrected, 5 unread.

## Transcription doubts

- The copy is in a hard hand (r and v, c and e look alike). The re-check with the key known changed 18 letters in 17 groups (listed in transcription.md).
- Review, rows 1-4 of the body against the scan: `altoe` and `rutl-` stand so on the sheet; they were changed to `altoa` and `rntlo` with the key known. `sresa`/`sxesa` and `pbbaz`/`pbbas` are ambiguous on the sheet.

## Remaining gaps

- Four unread stretches in the middle - blocker: workable; kleroo, ktoviheoaxmelgiaux, oueosootoiensbemsia, otalpzurv: a blind re-reading on the scan; radiograms 914 and 915 (if found) would give the subject.
- Letters changed with the key in view - blocker: workable; 18 letters; altoe and rutlo read so on the sheet.
- Radiograms 914 and 915 - blocker: workable; not searched in parts 6-7 of I.301.8.660.

## Escalation

- [x] known-keys: compared with the repository's key files (VIOLET folders included); no match.
- [x] key-rebuild: ciphertext-only fit at width 21 (contributor).
- [ ] siblings: radiograms 914 and 915, to which this one is an addition, not searched.
- [ ] retry: blind re-reading of the four unread stretches and the changed letters on the scan.
- [ ] print: German cabinet and police orders of early January 1921 not searched.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, VIOLET key 50, width 21, reading and translation (issue #4808, CC BY 4.0). Daniel Bourdeau: catalogue 6715.
