# Rule fixed before the images were opened and before any count (30 December 2026)

Question: do the interlinear glosses of the time on fr. 15568 f. 151r and fr. 15567 f. 54r give any word that is a hole in
`johansson/words_f151.tsv` and `johansson/words_f54.tsv` (origin/main 42efac12a96)?

1. Unit: one row of `words_*.tsv`. The denominators are the rows of the files. No row is added, split or removed.
2. Strict count (key alone): rows with an empty `hole`. Nothing found here changes it.
3. Count with the gloss: strict rows, plus a hole row if ALL of these hold on the scan:
   a. the gloss is written directly above the signs of that word, on the same page;
   b. it gives the whole word, not some of its letters. i/y/j and u/v are equal. A usual abbreviation of the time
      (barred or superscript q, l, tilde) counts if the mark is seen and only one word fits;
   c. it does not repeat the slip. A gloss with the slip, or one cut short, changes nothing;
   d. the gloss can be read letter by letter without help from the expected word. A doubtful letter that decides = hole stays.
4. A doubled word (`article_overlap`, `doubled_word`) stays a hole: a gloss that leaves it out does not give it.
5. A word on one letter is never settled by another letter (PR #4889).
6. Signs, key and readings are not changed. If the scan shows another error, it is only reported.
7. One look at every hole of the two pages, one count, by page and by letter. No word is won back afterwards.
8. 95 % is not presented as reached by the key alone if it is reached only with the gloss.

Known before this rule was written, so not blind: NOTES.md says that the gloss has `fesoi` over *fesoin* (f. 151r l. 1),
`po` (l. 19), `a mr` (l. 3), `leql` over *lequil* (f. 54r l. 1) and `infail` (f. 54r l. 17). The filed counts are 738 of 777 and 236 of 256,
so one word more on ff. 151r-152r would pass 95 %.
