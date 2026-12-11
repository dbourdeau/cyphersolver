# key_h17 NOTES: ZbPop 454 hash 17 (scan 16), Ogiński/Burzyński Polish tables 1772

Transcribed 4 Dec 2026 from /home/claude/bb_oginski/dl454/h17.jpg (3500x2936, two-page spread, 10 columns).
I read the page at full size and in zoomed crops at 2x to 4x. The crops were deleted after use. The table is built by `build_h17.py` (same folder).

## Second copy: none for this page
Hashes 20, 21 and 22 do NOT contain this page's range. I checked all three:
- h21: persons 5120-5330 (duplicates h18 col 4 and the h19 persons section).
- h20 and h22: persons 5331-5400 and the extra list 540-576 (h20 and h22 duplicate each other).
- The contact sheet of hashes 14-31 shows no other copy of 1351-2631. h23 is a separate cipher with its own "Obserwacye".

So no entry could be checked against a second copy. Status therefore means **one copy only**:
S = clear on h17, P = doubtful on h17 (the reason is given in evidence), N = illegible or not identified.
Every evidence field says "copy2 none". This departs from the brief's S definition ("clear in both copies") and must be kept in mind when these codes are merged with h15.

## Counts (full enumeration by script over key_h17.tsv)
- Entries: 581 = S 468 + P 103 + N 10 (468 + 103 = 571; 571 + 10 = 581).
- Integer codes: 577 = 481 (1351-2044) + 65 (2400-2471) + 24 (2511-2537) + 7 (2624-2631). Half codes: 4. Total 577 + 4 = 581.

## Code range covered
- Words 1351-2044 (col 1-8). Every code from 1351 to 2044 that has no digit 8 is present (481 expected, 481 present).
- Ordinals and numbers 2400-2462 (col 9). 2400-2405 are 1wszy to 6ty. 2406-2412 are written 1o to 6o (read as primo to sexto). 2413-2446 are 1 to 31. 2447-2456 are 40 to 1000 and million. 2457-2462 are 0 to 00000.
- Punctuation 2463-2471 (col 9, all P: the symbols sit half a line off their codes and 2467-2471 are not certain).
- Months 2511-2537, Latin and Polish genitive pairs (col 10).
- Days 2624-2631 (col 10).

## Gaps, duplicates, oddities
- **Digit-8 rule**: no code containing the digit 8 appears (1358, 1380-1389, 1800-1899, 2408, 2418, 2428, 2438, 2448, 2458, 2468, 2518, 2528, 2628 ...). This matches h15 (48, 58, 68 absent). These are probably nulls.
- **2522 absent** in the months block (Maja 2521, then Junij 2523), with no 8 in it. This is a real gap.
- **Half codes** are written with ½ and stored as .5: 1426.5 który (before Kujawski 1426), 1794.5 (word lost), 1959.5 us (before ut 1959), 2006.5 względem (before wszystko 2006).
- **One word with two codes**: łem 1467 and 1469 (written "łem - 1467. 1469.").
- **Same value twice**: W.Kr.Mci at 1967 and 1969 (the case endings may differ, so both are P). 2469 and 2471 are both read as "!" (both P).
- **Ordering**: ol/oł 1621/1622 and ul/uł 1952/1953. In each pair the first has a crossed stroke, but which is ł is not certain (P).
- **Physical damage**: the spread's centre fold is torn away. Col 5 lost the right edge of codes 1671-1723. Those codes are assigned by sequence and marked P. Col 6 lost the first letters of words 1745-1794.5. Reconstructed letters are in [brackets] and marked P, or N where the stem is unknown. Ink blots affect 1635, 1707 and 1711-1715.
- **Scribal habits**: ą and ę are often written like g ("miesigc", "łgczyć", "poigty"). Spelling is kept as the scribe used it (y for j: Nayiaśnieyszy, woyna, Woiewoda).
- **N entries (10)**: 1492, 1643, 1747, 1765, 1775, 1777, 1779, 1792, 1794.5, 2026.

## Recommended next step
Because no second copy exists, the 103 P and 10 N entries can only be firmed up from decrypt context in the 317 letters (letter-level fit) or from another holding of this key.
