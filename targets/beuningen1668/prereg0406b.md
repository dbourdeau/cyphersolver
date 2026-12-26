# PREREG 2 - Van Beuningen, 6 April 1668, view 546, larger images (written after the new copies, before any decoding of them)

## What was known before this file
- The first plan failed (prereg0406.md). After that failure a lead was found: keep setting 24 from line 2 to the end. H1 below is that lead. It comes from the same page, so this is a repeat on better copies, not a test on new text.
- The first run printed some letters under several settings, for line 1 too (setting 22 in copy A). The coordinator has seen them.
- The coordinator opened the new images, saw the numbers 22, 24 and 23 on them and the note in the margin, and worked out by eye the first two letters of line 1 at setting 22 before writing this. Nothing else of the new copies was decoded.
- The two new copies have been compared by eye: no number differs.

## Copies
Two AI readers without key, rule, earlier copies or each other, on enlarged crops of four larger screen views. They copied the numbers first, then the margin. Both used the same four views. Consensus: a number counts only if both have it (a "?" is ignored if the value is the same). No number is changed because of the sense.

## Rule (from the letter of 9 March, nothing added)
Alphabet abcdefghiklmnopqrstvwxyz. Setting k: the k-th letter has 28-30, the next 31-33, round to 97-99. Numbers of three or four figures are word codes.

## Two hypotheses
- H1 (the lead): setting 24 from line 2 to the end. Everything before it, and any later number under 28, is a hole.
- H2 (the first plan's reading of the rule): every number 1-24 sets the alphabet until the next one. On the new copies: 22 (passage 1), 24 (passage 2), 23 (passage 3).

## Measurement (one run, measure0406b.py)
Score as before: mean log-probability of Dutch letter pairs inside a cipher word (bigrams_nl.tsv).
Controls: 1000 shuffled alphabets (seed 16680407) and the 23 other settings, all moved together.
- H1 is confirmed if it is above all 1000 and all 23. H2 the same, on its own.
- If both pass, passage 3 decides: H2 is kept if passage 3 scores higher at 23 than at 24; if not, H1.
- Each passage alone: rank of its stated setting among the 24. Words of a passage are counted only if that rank is 1.
- If neither passes: failure, nothing is counted.

## Margin (second check)
The note in the margin is in plain Dutch in another hand. Content words agreed by both copies, four letters or more: trevor, seer, inclineert, koning, tegemoet, gaen, resolutelijck, niet, twijfelt, ordres, auctoriseeren, haer, gelijcke, last, geven, resident, keijser, spanjen, sluijten.
Spelling folded on both sides: u and w to v, ij and j to y or i as the alphabet has them (ij to y, j to i), aa to a, ee to e.
Count: margin words of which a run of four letters or more stands inside one decoded cipher word. The same count for the 1000 shuffled alphabets. Confirmed if above all of them. "verwacht", "behoort" and "heer" are left out: one reader doubts them, or the readers differ.

## Rate
Unit: cipher word (numbers between ; , or clear words; each word code is one word; a word broken by the line end is one word).
Sure: every number is consensus and the letters give a Dutch word that fits its place, or the word of the margin at that place. A slip of one number is not repaired: the word is a hole.
Word codes: a code is a hole, unless the margin gives its word between two words that are themselves matched; such codes are counted apart ("given by the margin").
Rates cut down to the whole per cent, over all cipher words, codes included. "Read" only at 95 % or more, without the codes given by the margin being hidden in the figure. Never "first" or "unpublished".
