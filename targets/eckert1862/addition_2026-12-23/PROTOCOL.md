# Protocol, Cipher Book No. 5 on the ledger mssEC 21 (22 Dec 2026)

Written before any page after p. 15 of mssEC 21, or after p. 2 of mssEC 20, was read. Only the dates and word counts
of the later pages, and counts of five-word runs shared by the two ledgers, had been printed.

**Already seen (development):** mssEC 21 pp. 1-15; mssEC 20 pp. 1-2; Book No. 5 (copy mssEC 51) pp. 1-5. On the
development pages I had noticed that the time words fit Book No. 5. Those pages do not count in the test.

**Held out:** mssEC 21 pp. 16-44 (July 1866 - July 1867). mssEC 20 pp. 3-34 is a second held-out set, if its
transcription is available (disk not mounted at the time of writing).

**Key:** Cipher Book No. 5 read from the page images of mssEC 51, every printed word with its handwritten meaning,
frozen (SHA-256) before the held-out pages are opened. No meaning is taken from the telegrams. Corrections after
the test are listed apart.

**Which telegrams.** The transcription is cut into telegrams at blank lines. A telegram belongs to Book No. 5 if, by
script, the share of its body words that are printed code words of Book No. 5 is higher than for Book No. 1 (mssEC 43)
and Book No. 2 (mssEC 47), and at least 3 of the words are punctuation words of p. 4 of the book or date, month or
hour words of pp. 1, 2, 4. The choice uses the printed words only, never the meanings.

**Test 1, dates (primary).** For each held-out Book No. 5 telegram with a clear date in the heading: the first
code word of the body, or of the first six, that is a day word of p. 2 is compared with the clear day; same for the
month words (p. 4). Hit = equal. Witnesses: 200 random reassignments of the meanings among the day words and among
the month words. Pass: hits >= 0.80 of the cases AND above every witness.

**Test 2, sense (secondary).** Decoded text against the same text with the meanings shuffled among the vocabulary
words of the book (200 shuffles). Score: mean log-probability per word pair at each border between a decoded meaning
and its neighbour, add-0.1 smoothed bigram model from the memoirs of Grant and Sherman (Project Gutenberg 4367, 4361;
SHA-256 in lm-dl/SHA256SUMS). Pass: above every shuffle.

**Read share.** Counted on code words only: sure = meaning written in the book; near = spelling variant of a printed
word; inferred = from context, counted as a hole. A telegram is called read only at >= 95 % and after a second blind
reader (model opus). Below that: read in part.

One run. Failures are reported.
