# Protocol for the May 1730 page (scan 8), fixed before any run (24 Dec 2026)

Material: `../heldout_fontainebleau1730_transcription.txt`, one pass, 16 written lines. No image is opened.
Low groups = 1 to 160 without a caret. Runs = unbroken sequences of low groups on one written line, or continued from
the end of one line to the start of the next when no clear word or high group stands between them.
Model: character 4-gram, Dutch, no spaces, u/v and i/j folded, trained on a local Dutch corpus.

- G0. Feasibility. 40 passages of Dutch cut to the run lengths of the May page and enciphered with a random homophonic
  table that has the same number of distinct groups with the same token counts. The solver (simulated annealing, one
  letter per group, 20 restarts) is run on each. Measure: share of tokens given the right letter.
  Rule: if the median is under 0.50, a ciphertext-only result on the May page cannot be told from noise and NO letter
  value is proposed, whatever the solver prints.
- G0b. The same solver on the July letter's low groups, whose values are known from the slip.
- G1. Is the May table a simple rearrangement of the July table? Families: value(g) = July(g+k) and July(k-g) for all
  k; July(digits of g reversed). Statistic: the best mean score over the family among members that give a value to at least
  40 of the tokens. Controls: 500 July tables with their letters permuted among the groups, each given the same
  search. Pass: above 99 per cent of the controls.
- G2. Word list. If the high groups are shared, the groups of July and May without a caret must fall in one
  alphabetical order. Reported: the July neighbours of each May group (a bracket, not a reading). No test is possible
  without values, and none is claimed.
A failure is recorded in NOTES.md. Nothing is presented as a reading.
