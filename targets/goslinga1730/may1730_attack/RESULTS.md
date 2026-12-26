# May 1730 page (scan 8): the attack on the ciphertext is not possible with this much text (24 Dec 2026)

Brice Dudout, with Claude agents (Claude Opus 5.6), on WAINUT's transcription and July key. No image was opened and no
archive site was queried. `PROTOCOL.md` was hashed before any run (SHA-256
ef47fd46e5ee252683a1f479de9b2dc4f2a2e34f83c543f0a42eb99331e9d97e).

**Result: no letter value is proposed for the May letters.** The transcribed lines hold 81 low groups, 49 of them
distinct, in 11 runs.

| test | result |
|---|---|
| G0, 40 Dutch passages enciphered to the same shape, then attacked | median 12% of the letters right (0 to 36%); the protocol asked for 50% |
| G0b, July letter, whose values are known (204 groups, 65 distinct) | 7% right |
| G1, May table = July table shifted, reversed (k - g) or with digits reversed | best -2.95; 394 of 500 shuffled July tables do as well or better: no sign of it |
| G2, high groups placed between their July neighbours | brackets only, in `run_output.txt`; 5 groups are in both lists (418 dat, 492 en, 582 het, 814 over, 888 soo) plus 958 veel |

The solver prints a string for the May page too. It has no value: in G0 such strings score as well and are wrong.

How much text is needed (`length_needed.py`, not in the protocol): with a table of about 65 letter groups the solver
fails at 400 letters (27%) and reads 800 letters without error (12 passages of 12). The page gives 81 for 16 lines.
So the next step is to transcribe the low groups of the other May scans (5, 7, 9, 11-13) and to join them, if they
share one table. The 800 is the need of this solver, not a limit of the cipher: homophonic ciphers of about 400 signs have been solved
(Zodiac 408: 408 signs, 54 kinds), so a stronger solver may do with fewer.

**Departure from the protocol.** The first version of the solver had no cost for giving many groups to one letter. A check
added after the first run showed that it could not solve even a simple substitution of 300 letters, so its figures were
thrown away. The corrected version solves that case (median 100%) and gave the figures above. The threshold and the
tests were not changed. The verdict was the same with both.

**Limits.** The Dutch model is made of words drawn at random by frequency from the repository's list
(`lang/lexicons/nl.json.gz`), not of running text of 1730, and the test passages come from the same material, which
favours the solver. Real text would need more than the 800 letters found here.

Run: `cc -O3 -o anneal anneal.c -lm`, then `python3 run.py NL_CORPUS.txt ./anneal`.
