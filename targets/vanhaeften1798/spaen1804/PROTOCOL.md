# PREREG-SP04 (26 December 2026), written before any full transcription and before any decoding

Question: is the marked code of G. C. van Spaen's Dutch dispatches from Vienna in 1804 (Nationaal Archief 2.01.08 inv. 245)
the code of R. van Haeften, Vienna 1796-1798 (`targets/vanhaeften1798`), already known to be still in use at Vienna in 1808-1809?

Seen before writing: whole views 0096, 0236, 0292, 0432 at 900 px; the first three lines of 0432 left enlarged; the opening of the
clear copy on 0432 right. The table was printed in part (first ten lines). No group was looked up.

## Material
- Pages: 0432 left (16 lines and a catchword), 0096 right (5 lines), 0236 right (9 lines), 0292 right (9 lines). Images 900 px wide.
- Two readers copy the cipher alone, from enlarged crops, without table or clear text. Where they differ, the operator looks at the
  image again before any decoding and writes one value or a hole (`?`). The merged file is hashed before the first run.
- Clear copy on 0432 right (first page only): two copies made apart, differences settled on the image, hashed before the first run.

## Table and marks, fixed now
- Table: `TABLE-v5.tsv` of vanhaeften1798, status `sure` only, unchanged.
- Marks, from the comparison of 25 December 2026 (1808 against 1798): v = none; + = `-`; ring = `"`; # (double cross) = `+`; two dots = `°`.

## Test 1 (page 0432 against the clear copy)
Clear text normalised: lower case, letters only, accents dropped, ij = y, spaces removed. Values the same way.
S1 = number of maximal runs of consecutive groups with a sure value, of two groups or more and five letters or more, cut into adjacent
pairs; each pair whose two joined values make five letters or more and stand letter for letter in the clear text counts one.
Controls: (a) 1,000 tables with the sure values permuted among the codes; (b) the 119 other ways to match the five marks.
Passed if S1 >= 5, above all 1,000 of (a), and above all 119 of (b).
Limit known now: the cipher page is a second or later page and the clear page is a first page, so they overlap only in part.
If S1 fails for want of overlap, that is said and nothing else replaces it.

## Test 2 (pages 0096, 0236, 0292 together, no clear copy at hand)
Letter model: trigrams, add-0.1, trained on the clear copies in `targets/vanhaeften1798`, not on anything of 1804.
S2 = mean log probability of the trigrams that cross the join between two consecutive groups both with a sure value.
Same controls (a) and (b). Passed if S2 is above all of (a) and all of (b) that have 20 joins or more.

## Words
Classes: sure = value `sure` in table v5 on an undisputed group; probable = `probable` in table v5, or a value read off the clear copy
between two placed neighbours; open = the rest. No result here is called a reading unless the folder's rules allow it (80 % of words sure).
New values found from 0432 are given as candidates: no page is left to test them on, unless one recurs.
One run for each test. Failures are reported.
