# Opava telegram transcription and comparison

The 1904 transcription follows the seven manuscript lines. Pencil and red checking marks are omitted. [1904 ciphertext](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=51).

```text
003 586 027 909 897 586 401 493 522
904 504 626 904 607 562 871 642 003 401
366 586 und 056 836 607 679 109 420
032 060 475 384 186 morgens 899 390 556
193 013 586 266 178 178 627 nach 178
504 178 232 066 961 599 ersuche 016 546
475
```

The 1915 front carries 28 legible triplets and a clear sender line. The last group reads tentatively as `936`. The separate connected German reading on the back announces that the German emperor will arrive in Teschen that evening and immediately leave again. It orders surveillance of suspicious people and prevention of their travel. The analysis uses the following provisional 19-word segmentation of the reverse, excluding the heading, signature, docketing and a crossed-out word.

```text
331 346 449 366 266
178 357 433 918 952 451
488 193 855 607 559
765 073 957 679 836 607
779 488 522 193 765
936

heute abends trifft deutscher
Kaiser Teschen ein
und reist gleich [nachts?]
zurück
Verdächtige Personen
überwachen und
von Reise zurückhalten
```

[1915 ciphertext](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=53), [1915 contemporary reading](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=54).

Numbered positions count numeric groups only and start at 1. The two witnesses share the adjacent pairs `836 607` and `266 178`. A shared codebook is a plausible explanation to test.

| Group | 1915 positions | 1904 positions |
| --- | --- | --- |
| 522 | 25 | 9 |
| 607 | 15, 22 | 14, 24 |
| 366 | 4 | 20 |
| 836 | 21 | 23 |
| 679 | 20 | 25 |
| 193 | 13, 26 | 36 |
| 266 | 5 | 39 |
| 178 | 6 | 40, 41, 43, 45 |

No key table survives in the fonds. The 1915 cipher and reverse have 28 numeric groups and approximately 19 written words, so the order alone cannot establish a one-group-per-word dictionary. The two instances of `und` in the reverse, at word positions 8 and 16, give a more constrained alignment test. Assuming every written word consumes at least one group and both instances of `und` use the same single group, the pair of positions must leave at least seven groups before, seven strictly between, and three after. Of the repeated groups in the 1915 front, only `488` at positions 12 and 24 meets those constraints. The other repeated groups are `193` at 13 and 26, `607` at 15 and 22, and `765` at 17 and 27. `488` is absent from the 1904 front.

Under this conditional anchor, `193` could encode a common stem `reis-`. Its first occurrence is immediately after the first `488` and so begins the 1915 word transcribed as `reist`. Its second occurrence follows the second `488` by two positions and could begin `Reise` if the intervening group maps to `von`. The enclosure of `Reise` and `zurückhalten` allows other segmentations, and multiword codes, omitted words, nulls or homophones would alter the entire test. Applying the tentative stem at the only 1904 occurrence yields `[reis-?] 013 586` at the start of the fifth line. The comparison supports no connected reading. Even if all eight recurring values use one unchanged direct mapping, at least 40 of the 52 numeric positions in 1904 remain beyond the 1915 crib.
