# Protocol Paris -> Iberville (English summary of PROTOCOLE-PARIS.md)

The French file is the one that was hashed (SHA-256 f6568847a738a4bdecf664e8b5f03778e0bdf760110b2162dec59f135de67917,
2026-12-21T23:36:14Z, local clock) and it governs. This summary was written after the measurement.

1. Data: R8071, R8072 and R8073, taken together as one channel; transcriptions of numbers and, separately, of the
   plaintext written over each line. The 12 null numbers of R8072 P18 are excluded.
2. Words are lower-cased, stripped of accents and punctuation. A line is kept if it has at least 3 clean numbers and
   some plaintext. 20% of the kept lines, drawn with random.Random(22122026), are held out before the table is built.
3. Window of a line: the words of its plaintext and of the previous and next line of the same page.
4. Table, training lines only: a number on at least 3 lines takes the word present in the window of at least 80% of
   them with binomial probability at most 0.001 against the word's base rate. "Sure": at least 5 lines and 0.90.
5. One measurement on the held-out lines: a prediction is right if the word is in the window. 2,000 shuffled tables;
   the first 200 set the criterion: at least 30 predictions, accuracy >= 0.85 and >= best shuffled table + 0.30
   (with fewer than 30 predictions, only a shuffled-key check and the label "decoded, not read").
6. Limits stated in advance: "word in the window" is lax; a high score does not show that each number is a whole word
   or that the table reads a despatch; one chancery hand, no test on another date; model transcription.
