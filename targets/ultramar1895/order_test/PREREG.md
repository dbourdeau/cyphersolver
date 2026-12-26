# Protocol: is the 1895 Ultramar code an ordered book?

Written before any computation. Not blind: the groups and the clear texts had been read and aligned by eye, and an alphabetical order had been noticed, before this file was written. The test measures how unlikely that order is by chance; it does not predict unseen data.

## Data

`pairs.tsv`, frozen with this file. One row per code group whose value is taken from the 1895 papers.

- Class W (primary): the value is a whole word that Manila's own decipherment, or the ministry's clear draft, sets against the group, fixed by its place between words sent in clear, without using numerical order. Groups garbled on the cable count under the garbled number, with the word Manila found for that number in its own copy of the book.
- Class F (secondary): word parts (syllables, endings) or words whose place in the run needed a choice. Order may have influenced the choice, so this class is reported and never decides.
- Class X: no value proposed, or full stop. Not used.

## Measure

Values are sorted by the plain Spanish alphabet, accents removed. Codes lie on a circle of 10,000, since the book does not have to start at 0000. For each starting point (each code in turn is taken as first), count the pairs of rows in which code order and alphabetical order agree; the score is the best share over all starting points.

Controls: 100,000 random shuffles of the values over the same codes, seed 18950610, each with its own best starting point.

Decision, class W only: ordered book if the real score is at least 0.95 and at most 10 of the 100,000 controls reach it.

Cross-check between telegrams, class W: starting point chosen on telegram 14266 alone, score of telegram 14267 with that starting point, no refit, against all orders of its values.

One run. The result is reported whatever it is.
