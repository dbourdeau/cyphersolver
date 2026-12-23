# Measure 4: protocol, written and hashed before any calculation (23 Dec 2026)

**Question.** Do the four sheets of BayHStA, Gesandtschaft Päpstlicher Stuhl 816 (images 016 lower part, 017, 019, 020) use the table of the Paris legation of July 1870, with one shift per sheet?

**Table.** `key-81.tsv`, a byte copy of `targets/bavariaparis1870/key.tsv` (81 of 90 cells, the null included; the last change to it is older than this test). None of its values comes from these sheets. Its hash is in `GEL4.sha256`.

**Figures and clear text.** `sheets.txt`, read again on scans about 4700 pixels wide. The transcription of measure 3 came from scans of 900 pixels and is not used.

**Not a blind test.** What was known when this was written:
- the result of measure 3, with its best shifts per sheet on the old transcription: 016 k = 27, 017 k = 30, 019 k = 22, 020 k = 30;
- the maintainer's trial of the 81-cell table with one shift per sheet on these same sheets (pull request #3168): 020 agrees in 52 of 82 groups against 25 for the best of 40 shuffled tables, 016 and 019 also beat theirs, 017 does not;
- the reader of the new transcription is the author of this protocol. It knew the table, and while reading it worked out in passing a few groups of 016 at k = 27 and saw that the same pair stands for the same letter in several words of 017, 019 and 020.

A success therefore confirms a lead on better figures. It is not an independent discovery. Two things limit the risk: the shift is chosen on one half and measured on the other, and the figures are clear on the large scans, so that anyone can check them.

**Shift.** base = (code - 10 + k) mod 90 + 10, k = 0 to 89, one k per sheet.

**Halves.** The first half of a sheet is made of its first words, up to the word with which at least half of the sheet's groups are reached. The second half is the rest. The first half chooses k: most agreements, then the higher share, then the smaller k. The second half is measured at that k only.

**Statistic.** That of measures 2 and 3 (`dp.c`): the largest number of groups that agree with the clear text, in order. Covered groups are groups whose cell has a value, the null left out. Share = agreements / covered groups. In the clear text ß = ss, j = i, no capitals; ä, ö and ü are kept apart; spelling as on the sheet ("Ostreichischer").

**Doubtful figures.** A pair marked "?" is a free place: never covered, never in agreement. There are two: the second pair of 016 (overwritten) and the mark over "Unterthanen" in 017 (11 or a ditto sign). Corrected figures that can be read are used as read.

**Controls.** 200 tables with the 81 values shuffled among the 81 cells (seed 20261223). Each one chooses its own shift on the first half of each sheet by the same rule and is measured on the second half.

**Criterion.** The four second halves taken together: share of at least 0.70, and both agreements and share above every one of the 200 shuffled tables. The same bar is printed for each sheet as a description; it does not change the verdict.

**One run.** The result is reported as it comes out. No other split, table or statistic will be tried in its place.
