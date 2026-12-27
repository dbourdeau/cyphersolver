# Tests, 27 December 2026

Nothing was hashed or published before these tests, so they are controls run after the discovery, not a pre-registered trial. `python decrypt.py figures.txt --control` repeats the first.

**1. Digit order and additive.** All 24 orders of the four figures and all 10,000 pairs of additives, without carrying, scored by how many of the 300 units fall on 34 common words of the book (*à, de, et, les, pour, que, être ...*). The list was written before the search, from places copied by Brice Dudout for Book J.

| | Common words |
|---|---|
| Figures swapped in pairs, additives 65 and 5 | **47** |
| Best of the other 239,999 | 16 |

With all 1,096 places copied for Book J in place of the 34 words: 148 for the key, 85 for the best other. Without the 34 words: 101 against 85. The best others there have the same digit order and the same 65, so they share the right table and only the line differs.

The weekday key was put back in all of them, each time in the place where the order puts the first and third figures.

**2. The key from two telegrams, tried on six.** The two Sunday telegrams alone (543 and 554, 83 units, no weekday key) give the same order and additives: 19 common words, the next best 8. One less in each pair for each day, with nothing else changed, the key gives on the others:

| Image | Weekday | Units | Common words | Best other additive |
|---|---|---|---|---|
| 528 | 1 | 24 | 3 | 3 |
| 538 | 4 | 44 | 6 | 4 |
| 540 | 4 | 23 | 2 | 3 |
| 546 | 1 | 34 | 5 | 4 |
| 548 | 4 | 64 | 8 | 6 |
| 550 | 4 | 28 | 4 | 3 |

On the two shortest, 528 and 540, this count alone proves nothing. Their evidence is that they read as connected French with the key of the others.

**3. Sense.** 284 of 300 units give an entry that fits a connected sentence; 10 are probable, 6 do not fit or stand on an unexplained blank line. This was judged by the reader, who knew the key.

| Image | Units | Sure | Probable | Unread | Sure share |
|---|---|---|---|---|---|
| 528 | 24 | 22 | 1 | 1 | 91.7% |
| 538 | 44 | 41 | 1 | 2 | 93.2% |
| 540 | 23 | 22 | 1 | 0 | 95.7% |
| 543 | 58 | 57 | 0 | 1 | 98.3% |
| 546 | 34 | 34 | 0 | 0 | 100.0% |
| 548 | 64 | 61 | 3 | 0 | 95.3% |
| 550 | 28 | 25 | 1 | 2 | 89.3% |
| 554 | 25 | 22 | 3 | 0 | 88.0% |

*Pékin* and *Tientsin*, on blank lines (twelve units), are counted as sure. Without them: 272 of 300 (90.7%); 543 falls to 93.1%, and 540, 546 and 548 stay past 95%.

**4. A mistake as a test.** The first version of the key carried from the second pair to the first. Six units came out as words that did not fit. The rule without carrying changes those six units and no others, and all six then fit (NOTES.md, Key).

**5. Two AI reviews of the first version.** They were separate agents run by the same person, not people.
- *Blind:* it had only the words of the first version, not our reading. It read all eight as connected sense when reversed. It proposed *nous* where the first version had *attaque de nerfs* (No. 41) and *représentants* where it had *s'être rendu à* (No. 40); the corrected rule gives both. For *enquête* (No. 38) it proposed *émeute*, where we have [?danger].
- *Adversarial:* it wrote its own decoder and got the same 300 entries. Its corrections to wording and counts are in this version.

The correction to the rule was made after both reviews, and they have not seen it.
