# Test plan, pinckney-deas1793 line 2 (written before the run)
AI agent (Claude, model Opus 5.5), 25 Nov 2026; no person has checked it. I had already seen all 26 Caesar shifts of
both printed lines (a single listing) before writing this plan; shift 4 of line 2 looked like English.
Test: for each line and each of the 26 shifts, score (a) the English letter-frequency log-likelihood and (b) the number
of cipher words whose decryption is within one letter (substitution, insertion or deletion) of a word in
/usr/share/dict/words (words of 2+ letters). Pass mark: the chosen shift ranks first on both scores for its line,
and its (b) score is at least 2 words above the next shift. Control: the same scores for 1,000 random
monoalphabetic keys (seed 1793), giving how often a random key reaches the chosen shift's (b) score.
