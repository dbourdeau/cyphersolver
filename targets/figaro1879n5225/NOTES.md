# figaro1879n5225: The notices 5225, 444, 38, 90 and 77 in Le Figaro, 1879 to 1886 (page-and-word dictionary code)

Status: **read in part, open avenues** (299 of 355 code words = 84.2%, over 33 of 36 notices; 3 notices are decoded, not read, and left out).
Key state: partial (193 sure words, 54 doubtful).

Catalogue 5694, 5695, 5698, 5700, 5702, 5703, 5838-5841, 5843, 5844, 5854, 5855, 5858, 5860, 5925-5938, 5940, 5942, 5943, 5945, 5946. 1 November 1886 is not in the catalogue.
Key, reading and translation by Tarruck Wheeler with Claude (issues #4799 and #4907, 28 December 2026, CC BY 4.0). Method: key recovered from ciphertext-only.
Another reading exists for the notices of 1879 and 1886: Didier Müller's list has a text for all 30 by Peter Nutter, with Claude (two of them, 27 July and 14 August 1886, by Nutter with Müller). It has no date, so it cannot be said who was first. The contributor found it on 29 December 2026, after the key was made, and reported it. The six notices of 1881 stand on that list without a text (29 December 2026).

[Print](transcription.txt) · [key](key.tsv) · [straight output of the key](decryption.txt) · [French](reading.md) · [English](translation.md) · [check](check.py)

## The notices

36 notices: ten from 3 July to 18 September 1879, signed 5225 and 444; six from 29 September to 24 October 1881, signed 38; twenty from 13 July to 1 November 1886, signed 90 and 77; in the personal notices of Le Figaro. Didier Müller cropped and indexed them. His [list](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) now has a text for the 30 of 1879 and 1886, by Peter Nutter. The scans are linked in the table, not copied.

## The code

Page (three figures) and word (two figures) in an alphabetical French dictionary of about 716 pages, not identified; in 1886 the zero at the front is left off. In 1881 the number is turned round: the last three figures are the page and the one or two before them the word, so 36427 is page 427, word 36 (*merci*, 42736 in the other years). Mixed with shortened clear French. The key gives the basic form of a word; the endings are supplied from the grammar.

## Evidence

- **Order.** All 247 words of the key stand in alphabetical order by page and word (check.py: no break). The order was used to choose the words, so this shows that the key is consistent, not that every word is right.
- **Found before.** Daniel Navarro Leiva read twelve words from the sense on 11 December 2026 ([Book A](https://github.com/Dani-Navarr0/Ciphers/tree/main/Le%20Figaro%20Unsolved/Book%20A%20family)); eleven stand in the key. The twelfth, 42802 *matin*, is *mercredi* here.
- **Calendar.** 18 September 1879 has 40528 (*lundi*) before a clear 22; 22 September 1879 was a Monday.
- **Blind test.** The contributor gave a second Claude, which had not seen the key, the notices with every number replaced by a label; it guessed the words from the sense alone. 29 of 236 first guesses fall within 400 entries of the place of their number in the word list of the Académie française dictionary; with the numbers shuffled 6.6 on average and 19 at most in 20,000 trials. For 69 of 178 sure words the same word is among the guesses. The review ran [the files](blind_test/) on 29 December 2026 and got these figures. The text of the notices in the test was made again afterwards from the table of labels; the one that the second Claude saw was not kept.
- **The numbers of 1881.** Of the 56 different numbers of 1881, 19, turned round, are sure words of the other years, placed before these notices were opened. With the pages moved by 1 to 715 it is 0.37 on average and 3 at most; with the words shuffled among the pages 1.34 on average and 7 at most in 20,000 trials; read straight, 0 (check.py).
- **Calendar, 1881.** On 23 October 1881 the night at the hotel is 1381 (*jeudi*, a word placed before from another year); the notice of 18 October has in clear "d. 27 a. 31", and 27 October 1881 was a Thursday.
- **A second text.** Of the 212 words for 1879 and 1886, 183 (as posted) have the same word or stem in Peter Nutter's text of the same day (compared by script, 29 December 2026). Both were made with Claude, so the agreement is not independent proof.

## How sure the words are

125 of the 193 sure words stand only once. Such a word was chosen by the sense from a short stretch of the alphabet, and a close neighbour could be right. A copy of the dictionary would settle them. Doubtful words count as holes.

Changed on 29 December 2026 after the comparison with Peter Nutter's text. Six words that were sure are doubtful, because the other text has another word there (number, word here / word there): 23215 douteux / douloureux; 18704 dangereux / déballer; 53926 prisonnier / prince; 65026 surveiller / surprendre; 62918 soigner / sœur; 28517 fatigue / fardeau. 63821 *souverain* is now *souvent*: it is the entry next to 63820 *souvenir*, the sense is better, and the notices of 1881 under 38 (issue #4907) use the same number for *souvent*. 23214 (doubtful here, *douter*) is *douloureusement* in the other text.

## Count

All 36 notices: 392 code words, 309 sure, 54 doubtful, 29 open. A notice is called read when at most 2 of its code words are holes and at least 80% are sure. All notices have fewer than 40 code words (short-text floor).

| notice | catalogue | code words | sure | doubtful | open | share | state |
|---|---|---|---|---|---|---|---|
| [3 July 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790703-5225.jpg) | 5838 | 16 | 14 | 2 | 0 | 87.5% | read |
| [10 July 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790710-5225.jpg) | 5839 | 11 | 7 | 4 | 0 | 63.6% | read in part |
| [17 July 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790717-5225.jpg) | 5840 | 12 | 11 | 1 | 0 | 91.7% | read |
| [24 July 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790724-5225.jpg) | 5841 | 11 | 11 | 0 | 0 | 100.0% | read |
| [31 July 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790731-5225.jpg) | 5843 | 19 | 19 | 0 | 0 | 100.0% | read |
| [7 August 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790807-5225.jpg) | 5844 | 9 | 7 | 2 | 0 | 77.8% | read in part |
| [4 September 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790904-444.jpg) | 5854 | 5 | 4 | 1 | 0 | 80.0% | read |
| [11 September 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790911-444.jpg) | 5855 | 14 | 12 | 2 | 0 | 85.7% | read |
| [16 September 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790916-444.jpg) | 5858 | 2 | 2 | 0 | 0 | 100.0% | read |
| [18 September 1879](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790918-444.jpg) | 5860 | 5 | 5 | 0 | 0 | 100.0% | read |
| [29 September 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810929-38.jpg) | 5694 | 7 | 6 | 0 | 1 | 85.7% | read |
| [30 September 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810930-38.jpg) | 5695 | 16 | 12 | 4 | 0 | 75.0% | read in part |
| [13 October 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811013-38.jpg) | 5698 | 10 | 7 | 3 | 0 | 70.0% | read in part |
| [18 October 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811018-38.jpg) | 5700 | 16 | 11 | 5 | 0 | 68.8% | read in part |
| [23 October 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811023-38.jpg) | 5702 | 12 | 11 | 1 | 0 | 91.7% | read |
| [24 October 1881](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811024-38.jpg) | 5703 | 4 | 3 | 0 | 1 | 75.0% | read in part |
| [13 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860713-90.jpg) | 5925 | 7 | 7 | 0 | 0 | 100.0% | read |
| [17 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860717-90.jpg) | 5926 | 28 | 23 | 4 | 1 | 82.1% | read in part |
| [18 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860718-90.jpg) | 5927 | 5 | 5 | 0 | 0 | 100.0% | read |
| [19 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860719-90.jpg) | 5928 | 10 | 9 | 0 | 1 | 90.0% | read |
| [21 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860721-90.jpg) | 5929 | 13 | 8 | 5 | 0 | 61.5% | read in part |
| [27 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860727-90.jpg) | 5930 | 14 | 8 | 5 | 1 | 57.1% | decoded, not read |
| [31 July 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860731-90.jpg) | 5931 | 17 | 14 | 2 | 1 | 82.4% | read in part |
| [4 August 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860804-90.jpg) | 5932 | 7 | 6 | 0 | 1 | 85.7% | read |
| [8 August 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860808-90.jpg) | 5933 | 20 | 16 | 2 | 2 | 80.0% | read in part |
| [14 August 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860814-77.jpg) | 5934 | 17 | 1 | 1 | 15 | 5.9% | decoded, not read |
| [15 August 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860815-77.jpg) | 5935 | 18 | 16 | 2 | 0 | 88.9% | read |
| [28 August 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860828-77.jpg) | 5936 | 19 | 16 | 3 | 0 | 84.2% | read in part |
| [1 September 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860901-77.jpg) | 5937 | 5 | 5 | 0 | 0 | 100.0% | read |
| [3 September 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860903-77.jpg) | 5938 | 8 | 6 | 2 | 0 | 75.0% | read in part |
| [7 September 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860907-77.jpg) | 5940 | 14 | 11 | 3 | 0 | 78.6% | read in part |
| [10 September 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860910-77.jpg) | 5942 | 4 | 4 | 0 | 0 | 100.0% | read |
| [17 September 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860917-77.jpg) | 5943 | 5 | 5 | 0 | 0 | 100.0% | read |
| [19 October 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861019-90.jpg) | 5945 | 4 | 4 | 0 | 0 | 100.0% | read |
| [24 October 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861024-90.jpg) | 5946 | 6 | 1 | 0 | 5 | 16.7% | decoded, not read |
| [1 November 1886](https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18861101-90.jpg) | none | 2 | 2 | 0 | 0 | 100.0% | read |

## What was checked in the review

- The key was run over the print by script; it gives the contributor's output for every notice.
- Every number was compared by script with the separate copy of Daniel Navarro Leiva: one difference, 65115 for 66115 on 13 July 1886, where the scan has 66115.
- Seven notices (31 July 1879, 13 July 1886, 17 July 1886, 31 July 1886, 14 August 1886, 28 August 1886, 1 November 1886; 109 code words) were compared with Müller's crops by an AI agent: no difference, except one figure that is damaged (below).
- The six notices of 1881 (65 code words) were all compared with Müller's crops by an AI agent on 29 December 2026: no difference.
- No person has checked the numbers or the reading.

## Transcription doubts

- 48309, 28 August 1886 - read: 3 as the third figure; checked: image, decode; the figure is damaged on the scan, and the 3 was chosen for the sense (pardonner), so the word counts as a hole.
- 66115, 13 July 1886 - read: 66115; checked: image, decode (tendresse), transcription; the second 6 is worn. The earlier copy has 65115. The same number stands clearly on 28 August 1886.
- 1342, 23 October 1881 - read: 1342; checked: image, decode; page 342, word 1. The other years have *hôtel* as word 2 on that page (34202), so one of the two numbers is a slip, or the word stands there twice; *hôtel* counts as doubtful in 1881.

## Remaining gaps

- 29 code words without a value - blocker: workable; most stand once, and the dictionary would give them
- 54 doubtful words - blocker: workable; same

## Escalation

- [x] siblings: the five signatures share one book (38 of 1881 added from issue #4907); the two notices signed 90 of 4 November and 31 December 1886 have no code numbers.
- [x] clear-pages: none known; the notices are the only source.
- [x] known-keys: no dictionary with this page count is among the keys here; excluded so far: Larousse 1856, 1874, 1883; Bescherelle 1864; Landais 1860; Petit dictionnaire de l’Académie 1855.
- [x] print: Müller's list has a text by Peter Nutter for all 30 notices, without a date; its link to the table gives no page (seen 29 December 2026; missed on 28 December). Navarro Leiva's repository has no reading.
- [ ] key-rebuild: find the dictionary.
- [ ] retry: the open words, with the dictionary.

## Open avenues

- The dictionary is not identified. In it cœur is word 20 on page 137, hôtel word 2 on page 342, pitié word 10 on page 511, vie word 19 on page 701, vous word 30 on page 708. Candidate that nobody has opened: A. Lesieur, Nouveau dictionnaire usuel de la langue française (Tours, Mame), 716 pages in the printings listed from 1881 (chikchikchak, issue #4426); the notices of 1879 need a printing of that year or earlier. Müller's [page of systems](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) (system 8212) names the same book, as a guess.
- A second reader of French for the words that stand once.

## Credit

Tarruck Wheeler with Claude (Anthropic): key, reading, translation, blind test. Peter Nutter with Claude (Anthropic), in part with Didier Müller: another reading of the 30 notices of 1879 and 1886, without a date, and the word *souvent*. Daniel Navarro Leiva: the system (one alphabetical dictionary) and the first words. Didier Müller: the crops and the index. chikchikchak: the candidate dictionary (issue #4426). Files and counts: the review (AI agent).
