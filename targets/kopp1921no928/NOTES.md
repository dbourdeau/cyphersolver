# Berlin to Moscow, VIOLET radiogram 928, 4 January 1921: Kopp on an order about the use of arms and his note to the cabinet (catalogue 6715)

Status: in progress. Key recovered (VIOLET key 50, width 21); 6715: decoded, not read, 31 of 52 words as received (59.6%), 20 corrected, 1 unread. Submitted by Bryce Adams with Antigravity (Gemini), issues #4808 and #4935; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [6715](ciphertext.txt) · [key](key.json) · [script](decode.py) · output of the key [6715](decryption.txt) · words [6715](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6715. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, [PDF p. 11](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=11) (f. 851): Toruń 157, received 6 January 1921 by Grajkowski, copied by Zynarski; *berlin 38 w85 - tschitscherin moskau funkspruch nummer 928 vom 4 januar 1921 violet piat nul tri tri tschetyre stop* (50334), closing `50334 kopp ar`.

## Key

`key.json`. Single columnar transposition, width 21; 334 = 21 × 15 + 19, the first 19 columns are long. Sending slot of each column, from 0: `18 8 14 9 19 10 5 2 4 0 16 20 7 1 13 11 6 12 15 17 3`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. The order is in no key file of the repository, the VIOLET folders included (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 14-29 on the copy made without the key gave width 21 (+0.55 a letter, against +0.06 and -0.01 at the neighbouring widths), all 21 columns; 0 of 10,000 random keys and 0 of 10,000 shuffles with the same mask as high. Review: our own script gives the posted output letter for letter. The raw output has whole phrases (*deviatqsot piatnadcatq a takje*, *stop moe kategoricheskoe trebovanie ob*, *poslujit predmetom obsujdeniia*).

## Reading

In addition to his radio messages 914 and 915, Kopp reports that yesterday Maltzan (the name comes out as *malqcau* and is not checked) announced an order already given to the camps on a more careful use of arms; Kopp's categorical demand that the order be cancelled remains in force; his note will be discussed at the next cabinet meeting. Signed Kopp.

Counting rule as in kopp1920no745: 31 of 52 words as received (59.6%), 20 corrected, 1 unread. This is under 60%, so the text is "decoded, not read".

## Transcription doubts

- The copy is in a hard hand (r and v, c and e look alike). All re-readings were made with the key known: 18 letters in #4808 and 21 groups on 29 Dec 2026 (issue #4935 and its review). The changes of 29 Dec were compared with the scan; two of them take away words that stood before (transcription.md).
- The middle was first read as a police order on the one-sided use of arms. The letters on the sheet give *po lageriam* and *ostoropuom* (*ostorojnom*), so the order goes to the camps and asks for care. This reading is the review's; no person has checked it.
- The first letter of `liedo` (l or e) decides *kabineta* and with it whether the count is 31 or 32 of 52.

## Remaining gaps

- One unread stretch and 20 corrected words - blocker: workable; kleroo, after *takje odnogo*; a blind re-reading on the scan by someone who does not know the text.
- Radiograms 914 and 915 - blocker: workable; not searched in parts 6-7 of I.301.8.660; they would give the subject.
- Maltzan and the order to the camps - blocker: workable; not checked in German files or in print.

## Escalation

- [x] known-keys: compared with the repository's key files (VIOLET folders included); no match.
- [x] key-rebuild: ciphertext-only fit at width 21 (contributor).
- [ ] siblings: radiograms 914 and 915, to which this one is an addition, not searched.
- [ ] retry: blind re-reading of the unread stretch and the changed letters on the scan (the re-readings so far were made with the key known).
- [ ] print: German cabinet and police orders of early January 1921 not searched.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, VIOLET key 50, width 21, reading and translation (issue #4808, CC BY 4.0); re-reading on the scan (issue #4935, CC BY 4.0). Review of #4935 (AI agent, for the maintainers): fourteen more groups and the reading of the middle. Daniel Bourdeau: catalogue 6715.
