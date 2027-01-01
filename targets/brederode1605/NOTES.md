# brederode1605: Pieter van Brederode, agent of the States General in Germany: six letters in his first cipher, 1604 to 1620

Status: **read in part**
Key state: recovered
Method: key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Not in the catalogue. Letters of Pieter van Brederode from Germany to The Hague, mostly in clear; names, sums and single phrases are in cipher. Letter 2 was printed in 1962 with its numbers and without a reading (Veenendaal, RGP 108, no. 92). The archive's list gives it to Duke Johann Wilhelm of Jülich; it is Brederode's. Dates are as he wrote them. Scans: [inv. 6016](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/6016), [inv. 1490](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.14/invnr/1490). [brederode1621](../brederode1621/NOTES.md) and [brederode1620](../brederode1620/NOTES.md) have other keys.

- 1. Stettin, 17 October 1604, to the griffier, Nationaal Archief, The Hague, 1.01.02 inv. 6016, scan 0187 right: 14 of 15 cipher words, read (rule for short texts)
- 2. Heidelberg, 21 February 1605, to Oldenbarnevelt, Nationaal Archief, The Hague, 3.01.14 inv. 1490, scans 0001 to 0003: 41 of 48 cipher words, read in part
- 3. Frankfurt, 2 April 1605, to the States General, Nationaal Archief, The Hague, 1.01.02 inv. 6016, scans 0284 right and 0285; duplicate 0278 and 0279: 10 of 11 cipher words, read (rule for short texts)
- 4. Heidelberg, 4 June 1618, to the States General, Nationaal Archief, The Hague, 1.01.02 inv. 6018, scans 0251 right and 0267 right: 4 of 4 cipher words, read
- 5. Heidelberg, 22 January 1620, to the States General, Nationaal Archief, The Hague, 1.01.02 inv. 6020, scan 0003 left; duplicate 0131 left: 5 of 6 cipher words, read (rule for short texts)
- 6. Heidelberg, 4 February 1620, to the States General, Nationaal Archief, The Hague, 1.01.02 inv. 6020, scans 0026 right and 0034 right: 5 of 6 cipher words, read (rule for short texts)

79 of 90 cipher words (87.8%), 230 signs. With the names of the clerk and the States' minute alone it is 54 of 90.

## The key

`key.tsv`. 24 numbers stand for each letter in the order of the alphabet. After 577 every number means the letter before; 578 goes back to the table. Names from about 587 up are single numbers: 605 Elector Palatine, 587 and 588 King of France, 617 Ansbach, 628 Hesse-Kassel, 635 Zweibrücken and others. The source of each stands in the key file. Kind *context* = weak, not used.

## How it was found

The contributor set out the 85 letter numbers of letter 2 in rows. At a width of 24 they crowd at the head of the rows, and the rows taken as the alphabet give *Plessen*. The table was written down before the page with the clerk's decipherment of 1619 was opened; 66 of its 68 letters agree. 21 of the 51 name words rest on the clerk or on the States' minute, the others on papers that tell the same story.

## Checked in the review (31 December 2026)

All 174 letter numbers and the 56 single numbers for names were put through the key: the contributor's words come out. 607, 630, 655 and 751 (five words) are marked weak by the contributor and count as holes here, so 79 of 90 and not 84. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the other scans, the clerk's page of 1619, the memoir (3.01.14 inv. 1491), the account of the fair, the minute of 1620 and the print of 1962. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- 169 (letter 2, tail on the last figure) - read: 169; checked: image (contributor), decode; evidence: the print of 1962 has 160
- 704 (letter 2, last figure blotted) - read: 704; checked: image (contributor), decode; evidence: 709 is possible
- 628 or 620 (letter 6) - read: 628; checked: image (contributor), decode; evidence: the two originals differ, 620 stands nowhere else

## Remaining gaps

- names 613, 631, 657, 703 and 704 (letter 2) - blocker: no-key-material; Brederode's list of names is not known; inv. 12578.1, 6035 and 12569.38 are not scanned
- names 607, 630, 655 and 751 (five words) - blocker: no-key-material; the values come from the sense alone
- *particuire* (letter 5) - blocker: illegible; the writer left out two letters

## Escalation

- [x] siblings: his other letters in inv. 6016 to 6022 and the two other ciphers
- [x] clear-pages: his clear letters of 1605 and 1620 were used for the names
- [x] known-keys: the Nassau key sheets at Wiesbaden, no match
- [x] print: RGP 108, Ritter, Rommel
- [x] key-rebuild: the letter table is complete
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key, names, readings and translations. Issue [#5709](https://github.com/dbourdeau/cyphersolver/issues/5709), CC BY 4.0.
