# Amendment 1 to PROTOCOL.md

Written 2026-12-23 18:48:55 +0100, after the copies, before any run of align.py. No score is known.

What the writer saw while comparing the copies (including M2, which is therefore NOT unseen by the writer):
the cipher of M is polyphonic (one digit has several letters, e.g. 2 = d or e), short groups look like word codes, and M2 seems to go
word by word with slip f. 118. So the score of the protocol, which needs one value per sign, cannot be used.

Changes, fixed now:
1. The key gives each sign a SET of letters: those aligned at least twice in M1 by align.py learn. Nothing is typed by hand.
2. Word codes are set apart by a rule of form: a group whose last sign is a dotted digit other than 2:, or one digit written twice. They are not scored.
3. Score on M2: longest common subsequence between the other signs of M2 and the letters of slip f. 118 (a sign matches a letter if the
   letter is in its set), divided by the number of those signs.
4. Controls: 200 keys with the letter sets shuffled among the signs; 200 shuffles of the order of the signs. Seed 2312.
5. Pass: score >= 0.90 and above the best of both controls. One run.
Limit: M2 was held out from the script, not from the writer who chose this score; the test says that the key learned on M1 carries over, not that
the design was blind. The share of all the clear letters that is recovered is printed too, since the 0.80 of the protocol was meant for it.
