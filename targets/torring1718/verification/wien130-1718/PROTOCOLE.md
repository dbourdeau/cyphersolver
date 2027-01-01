# Protocol, Gesandtschaft Wien 130 (autumn 1718), 31 December 2026, written before any image was opened by us

Known before: Daniel Bourdeau's repository notes say that the key opens view 107 (81 of 87 groups). **View 107 is not fresh and is left out of the test.** Views 111 and 126 were fetched, not read, by the same check.

1. **Key tested**: `cle-1718-AB.tsv`, the lines of grade A and B of `../../key.tsv` as deposited (31 December 2026), nothing changed.
2. **Kept apart, not in the main test**: (a) the table in The Hague, `../../../dalonne1712keys/tables/scan094.tsv`, number + 27 (Andrew Beling); (b) grade A of `../../../torring1721/key.tsv`, number + 27; (c) grade C of `../../key.tsv`; (d) persons, `../../contributor_beling/names.tsv`. A figure with (a) added is given without a bar.
3. **Copies**: every view with numbers among 104-132 is copied number by number from enlarged crops, then a second time from new crops, without opening the first copy or decoding anything in between. Both copies are by the same agent, so they are not blind to each other in the strict sense. They are hashed before the test. An open two-stroke sign is copied as 8 (rule of 23 December, `../AMENDEMENT-1.md`).
4. **Test**, once: `outils/jonctions.py`, unchanged (letter triples across two neighbouring numbers on which both copies agree), corpus `../copies/t1-gloses.txt` and `../copies/k-clair-seul.txt`, all views with numbers except 107. Passed when there are at least 60 junctions and the score is above each of 5,000 permuted keys (5 seeds). Fewer junctions: inconclusive. Otherwise failed. Figures for single letters are given without a bar.
5. **Words over the numbers**: if a view has them, they are copied apart, before decoding, and compared with the key afterwards.
6. **Count**, one word = the numbers written for one word; a number for a person counts as a word:
   - *sure*: all numbers equal in both copies without a doubtful figure, every value from (1), (a) or (b), and together they give the French word, spelling and accents of the time allowed (u/v, i/j/y, s/x at the end not allowed; the endings that the table itself offers are allowed);
   - *probable*: the number was settled on the image after the copies differed, or a value has only grade C or the sense behind it;
   - *restored*: a slip of the writer or a missing letter, the word plain from the sense;
   - *not read*: the rest. A person counts as sure only when a gloss or a clear document names the number; a name from the context is a hole.
   Only the sure words are the share of `profile.json`. The count without the persons and the count with the glossed key alone are given beside it.
