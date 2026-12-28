# Criterion, written before the key was opened

Question: does the key of servin1923 (the "E" key) read the groups of CEHM DCXXI.15.1442.1?

Frozen inputs: transcription.txt (27 groups); the key file published in targets/servin1923 on main,
taken as it stands (no value added or changed for this page); the lexicon lang/lexicons/es.json.gz.

Measure (scripts/test.py): decode the two long runs, R4 (13 groups) and R6 (8 groups). Each run is cut into
words of the lexicon (accents removed) so as to maximise the number of letters inside words of three
letters or more. Score = that number of letters over the letters of both runs. An unknown group scores nothing.

Control: 10000 keys made by shuffling the values of the same key among its own codes (seed 1442).

Pass: every group of R4 and R6 has a value in the key, AND fewer than 1 in 1000 shuffled keys
reach the score of the real key, AND the words fit the typed sentence around them.

The one- and two-group runs (R1, R2, R3, R5, R7) are not evidence. They are reported only as what the
published key says, and a value absent from the key stays unread.
