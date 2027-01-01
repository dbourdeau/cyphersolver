# Two coded lines on the last page of Karlsruhe, BLB, Cod. Lichtenthal 77, f. 246v, 15th century (contributed)

Status: read in part (13 of 16 words, 81.2%; line 1 probable, three words of it open); key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Karlsruhe, Badische Landesbibliothek, Cod. Lichtenthal 77, f. 246v. BLB scan, https://digital.blb-karlsruhe.de/download/webcache/1000/1248267.

Under a proverb in clear stand two coded lines. The second asks God's mercy "from house to house"; the first, in invented signs, is probably *du liebest mir und dir ein ander*, "you are dear to me, and to you another".

## The key

Line 2: each vowel is replaced by the next letter (a > b, e > f, i > k, o > p, u > x). Line 1 is in about 13 invented signs, a different key; its signs are given as letters in order of first appearance. The table is `key.tsv`. The table of line 1 is `key_line1.tsv`. Line 2 is a German sentence with the plain vowel rule. For line 1 there is no evidence outside its 26 signs.

## How it was found

The vowel rule was tried directly on line 2 and fits every word. Line 1 was worked by hand from its word pattern by Luca Di Santo, who proposed
*du liebest mir und dir ein ander* and called it not fully solved.

## Line 1 tested, 28 December 2026

By the Voynich by-products sweep (Claude Opus 5.6; `research/voynich_byproducts_2026-12-27/`).

- **Signs.** All 26 were read again from the enlarged scan before the comparison and agree with the contributor's list. The first sign of *ein* is like the e
  sign but lies tilted; he had marked it as different, and it stays doubtful.
- **Search.** A program that fits whole lines of German to the pattern, with 58,540 word forms from prints of 1470-1610 and their word pairs, puts the proposal at the
  top without being told of it, with *wir* for *mir* in first place and *mir* in second (scores -40.9 and -42.2). *Mir* is the better grammar beside *dir*.
  The next verb, *giebest*, is 6 lower. *Liebest* occurs 12 times in that corpus, *liegest*, the other verb he named, never.
- **Control.** 150 real lines with the same word lengths, enciphered at random: 119 came out wholly right, 984 of 1,050 words. When the lead over the next answer was
  5 or more, 43 of 43 were right; at 0 to 1, 20 of 36. So the verb is well supported and *mir* against *wir* is not decided by the search. The control lines come
  from the same corpus as the word list, which makes the control easier than the case.
- **Shuffled signs.** 200 shuffles of the 26 signs: 95 gave some line of words, the best at -66.0, far below.
- **Sense.** *Lieben* with the dative, "to be dear to", is old usage. It reads as a lover's complaint: you are dear to me, and to you another is.

*Du*, *und*, *dir* and *ander* are counted as sure. *Liebest*, *mir* and *ein* stay holes: single signs, or a sign that does not match.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- line 1, first sign of the sixth word - read: ?, taken as e; checked: image (two readings), decode; like the e sign but tilted

## Remaining gaps

- **line 1, the words *liebest*, *mir* and *ein*** (blocker: too-short). The signs for l, b, s, t and m occur once each, and the first sign of *ein* is not the usual e.

## Escalation

- [n/a] siblings: two lines on the last page of a book; no other coded leaf is recorded, and whether the rest of the book was searched is not stated
- [x] clear-pages: the clear text recorded on the page is a proverb above the lines; it is not a decipherment
- [x] known-keys: the vowel rule of line 2 was tried; it does not apply to line 1, which has invented signs
- [x] print: Heinzer and Stamm 1987 (p. 191) say only that the page is partly in secret writing; web searches found no reading
- [x] key-rebuild: line 1 worked by hand from its word pattern and tested against 20,166 modern German words; 54 fits (contributor's test)
- [x] retry: the 54 fits agree only in "du", "und dir" and "ander"; tested again on 28 Dec 2026 with old German and controls (above)

## Prior art

No earlier reading found by the contributor in web searches and in this repository, nor in the AI Decipherment Register (HCPortal, our copy). Heinzer and Stamm 1987 (p. 191) say only that the page is partly in secret writing.

## Images checked

Line 2 was compared with the scan and agrees. The 26 signs of line 1 were compared one by one on an enlarged scan on 28 Dec 2026 and agree.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3486. Filed by the maintainers. No person is recorded as having compared the text with the image.
