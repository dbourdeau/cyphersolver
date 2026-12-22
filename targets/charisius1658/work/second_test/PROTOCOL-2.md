# Protocol 2, 22 Dec 2026, written before the third transcription is read and before either measure is run
Found today, after the exploratory solve: our own key of Peder Charisius's despatches of 1659-60 (unit 261383), built only from the chancery's
interlinear glosses, frozen and time-stamped on 3 Dec 2026 and filed in cyphersolver at research/dudout_leads_2026-12-04_charisius1659/key/
CLE-CHARISIUS-v3.tsv (PR #1253), has the same construction (indices 1-3 / 35-38 / 30-33, 39; 34 = a of the third row; alphabets from 5, 4, 3).
Declared: the author has seen the letter decoded by the exploratory key, has compared the two keys by eye, and expects a pass. What the
test adds is that key v3 was made and frozen without this letter.

M1, key v3, letters. Key v3 exactly as filed (sha256 below), no cell added; 4 in row A is a miss. Text: letter_r3.txt, a third transcription by
a fresh agent that gets neutral crops and knows neither key nor subject. 34 = a and moves to row C, as v3 says. Row A at the start.
Statistic: mean trigram log-probability inside runs of numbers < 100 (measure.py: corpus, folding, LP, miss = -6).
Control: 5000 draws, the 24 letters of the alphabet shuffled (indices and shifts kept). Pass: true score above all 5000, misses <= 5 %.
M2, key v3, codes. Statistic: sum over the codes of the letter that are in v3 (word code) of Spearman-free sense is NOT measurable without a reader;
no pass is claimed for codes. Only the count of occurrences covered is reported, and each code in its context.
M3, search on one half. explore_shifts.py's search (11 indices free, 24 shifts x 2 directions, 4 starts), run on the first half of letter_r3 (runs up to
half of the numbers) and scored on the second, and the reverse. An index not present in the searched half keeps the value of none: its letters
are misses. Control: 200 texts in which the numbers 4-27 are shuffled over the whole letter, same search, same scoring. Pass, each way: the
true held score above all 200 control held scores.
One run each. No repair of the transcription after the measures.
