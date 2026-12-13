# Plan, frozen before any decoding: German cipher message from Kain (Qaen), August 1915

Written 12 Dec 2026 by the AI agent (Claude Opus 5.5) before any decoding run. Hash this file and time-stamp the hash (RFC 3161, DigiCert, over http) before the first run.

## Text
- National Archives of India, Foreign and Political Department, Cypher Confidential 1915, File 101/134, PR_000004052138, page 68 (file folio 66): "figures of a German cypher message sent from Kain telegraph office", forwarded by HBM Consul Sistan, telegram 178-C of 13 Aug 1915 (page 67).
- Ciphertext: 68 five-figure groups, 340 digits, as settled in `work/transcription_settled.txt` (reader A and blind reader B, 384 of 384 groups compared across nine telegrams; the Kain page has one doubtful group, 13231, and two red-ink corrections, 83616 and 26143, which are counted as typed).
- Seen before decoding: digit counts 1:115 2:73 3:53 4:32 5:12 6:15 7:20 8:18 9:2; read in pairs from the first digit, 32 distinct pairs, index of coincidence 0.056 (0.047 from the second digit). Repeats: 26143 three times, 12271, 11171, 62231 twice.

## Hypotheses, in order (each tested once)
1. Simple substitution of plaintext letters by two-digit pairs, pairs read from the first digit (offset 0). Plaintext German, then French.
2. The same, pairs read from the second digit (offset 1).
No other hypothesis is run in this session. Anything else (straddling checkerboard, variable-length numbering, transposition, Persian plaintext) is listed as untried.

## Method
- Language model: letter 4-grams built from a public-domain German text (Project Gutenberg) and a French one, letters A-Z only, umlauts as AE/OE/UE, ss for sharp s.
- Solver: hill climbing on the assignment pair -> letter, 200 random restarts, swap and reassign moves, score = sum of log 4-gram probabilities.
- Null: the same solver on 20 shuffles of the 340 digits (digit order shuffled, so pair statistics are destroyed) and on 20 shuffles of the 170 pairs (pair frequencies kept, order destroyed).

## Pass mark (written before the run)
A hypothesis passes only if all three hold:
1. its best score beats the best of the 20 pair-order shuffles by at least 3 standard deviations of those shuffles;
2. the decrypt, read by me, contains at least 8 distinct real German (or French) words of 4 or more letters in sequence, not scattered fragments;
3. a stretch of at least 40 letters reads as connected language.
Anything less is reported as a miss. A miss does not rule out a two-digit substitution with homophones or nulls.
