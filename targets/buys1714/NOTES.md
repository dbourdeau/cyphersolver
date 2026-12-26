# Willem Buys to Anthonie Heinsius, Paris, 1714 and 1715

Status: read in part. 37 of 45 cipher words (82.2%): 4 of 5 (31 July 1714), 24 of 28 (12 November 1714), 7 of 9 (10 December 1714), 2 of 3 (16 December 1715).
Key state: partial. The table is rebuilt; no copy of it was found.

Catalogue 11835. Solved in part by Tarruck Wheeler with Claude Opus 5.6 (issue #3541, 24 Dec 2026, 13:30 UTC).

Nationaal Archief, The Hague, 3.01.19 (Heinsius), inv. 1837 and 1894, printed in Briefwisseling Heinsius 16 nos. 247, [557](https://resources.huygens.knaw.nl/retroboeken/heinsius/#source=16&page=308&view=imagePane) and 630 and 17 no. 719. The numbers come from the print; the letters are not scanned.

## What it says

July 1714: Buys sees no safe way to go with the Queen of England, and would like a settlement with the Emperor. November: it would make a stir if the States General took the matter up in earnest, but he doubts that it is in their interest. December: the Elector of Cologne had thought of offering the States General an alliance in secret, and did not dare. December 1715: the Regent says that some people, above all in Gelderland, would like to see a stadholder.

## The key, and what it rests on

Pairs column.row. Three column numbers share one column. `key.tsv` marks the values that Heinsius solved.

1. Heinsius solved seven codes on the letter of 14 January 1715 (vol. 16 no. 751, p. 418).
2. Buys says that the cipher is d'Alonne's. D'Alonne's key volume (Nationaal Archief, The Hague, 1.02.20 (Legation in Turkey), inv. 17, "Sleutels geheimschrift") has a French sister table with the same column heads, [scan 0068](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/17/file/NL-HaNA_1.02.20_17_0068). Its names come in the same order, and the shift only grows: 0, 7, 8, 12, 14, 19 rows. The maintainers' AI agent counted this again on the scan.
3. The small words have no such outside proof. They fit the sentences, and within a column they stand in the order of the alphabet, at the distances that rows of syllables need (t 59, te 72, tie 73; da 17, de 18; g 90, ge 92; al 72, an 74).

The table is made from the same words that it reads. So the count shows that it holds together, not that every value is right.

## Count

`python decode.py --check`: 45 words, 8 not counted as read.

Statistical test (`docs/_validate.py`, 24 Dec 2026): underdetermined. 59 read pairs over 42 types, 1.4 to a type. The reading scores -1.986 a letter, random keys at best -2.060, keys fitted to shuffled text at best -1.805. With so few repeats the test can neither confirm nor refute the table.

## Second copy (issue #4088, 25 Dec 2026)

The 42 numbers of 12 November 1714 were compared with the printed edition (vol. 16, pp. 299-300), the 40 on p. 299 copied before this folder was opened: 42 of 42 agree. The three doubtful numbers of this letter (68.6, 49.19, 70.9) are printed as we have them, so a wrong figure would be in the edition or in the letter.

On the sister table (scan 0068) the row numbers leave out every number that names a column: 1-19, 31-39, 51-60, 72-76, 78-86, 88-96, 98-105. All rows of `key.tsv` fit this (counted again by the maintainers' AI agent). So the two tables very probably had the same layout. No cell of the sister table has our value for a small word, so it cannot test them.

The seven codes that Heinsius solved (p. 418) were compared too and fill the five cells marked "Heinsius". The author also counted how far the order of the names fixes 20.4 and 20.86. Between the nearest names that Heinsius solved, twelve entries of the sister table are possible for each. The choice of the King or Queen of England, and of the States General, rests on the sense.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. The letters of 31 July and 10 December 1714 and of 16 December 1715 were not in this check.

## Transcription doubts

- 12 November, 68.6 in *opsien* - read: as printed; checked: image (the print, copied twice by the contributor's AI model), decode; 68.60 is e.
- 12 November, 49.19 - read: as printed; checked: image (the print, copied twice by the contributor's AI model), decode; the table gives o, the sense wants *of*.
- 12 November, 70.9 in *interest* - read: as printed; checked: image (the print, copied twice by the contributor's AI model), decode; a digit seems to be missing (70.92 would be re).
- 10 December, 26.73 (*een*) - read: as printed; checked: image (the print, copied twice by the contributor's AI model), decode; the table gives li; 27.73 would fit.
- 10 December, 46.18 46.82 (*defensive*) - read: as printed; checked: image (the print, copied twice by the contributor's AI model), decode; no value; 47.18 47.82 would fit.
- 20.4 and 40.4 - read: as printed; checked: image (the print, copied twice by the contributor's AI model), decode; King or Queen of England, the reign decides (Queen Anne died on 1 August 1714).

## Who read it before

Nobody, as far as found. The editor says that the codes are not solved. No Buys in the AI Decipherment Register (HCPortal copy).

## Remaining gaps

- 25.74, 22.73 and 29.91 are open, and five words need a corrected number (blocker: needs-physical-access; inv. 1837 and 1894).
- The figure codes of 10 May and 19 August 1715 are another cipher and have their own target, [`buys1715`](../buys1715/NOTES.md): the code book was found, and 10 May is read in part, 19 August decoded, not read (blocker: needs-physical-access; inv. 1894).

## Escalation

- [x] siblings: the letter of 15 November 1715 (inv. 1894, vol. 17 no. 626) has Heinsius's own solution in the edition, without the numbers. A scan would give both.
- [x] clear-pages: the edition gives no plain text for these four letters; the letters themselves are not scanned.
- [x] known-keys: the key volume has no table with Buys's name (contributor's search); a French sister table was used.
- [x] print: the edition and the AI Decipherment Register; no reading.
- [x] key-rebuild: this is how the table was made.
- [x] retry: the three open codes compared with the sister table by the contributor; only guesses, not used.

Maintainer review, 24 Dec 2026: the site of the printed edition did not answer, so the numbers were not compared with the print by us. Team CIARA compared those of 12 November 1714 on 25 December (issue #4088); the other three letters are still not compared.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3541. This does not cover the images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.
