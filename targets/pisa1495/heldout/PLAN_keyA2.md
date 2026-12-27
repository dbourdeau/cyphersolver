# Plan: rebuild key A (as A2) with a held-out test, then read P1 again (written 25 Dec 2026, evening, before any rebuild)

Asked by the orchestrator session. an AI agent. Hashed in glossA2/PLAN.sha256 before the rebuild script is written.

## Inputs
- Glossed transcriptions glossA/P2, P3L, P3R, P4, P9 (copied to glossA2/ and corrected there only where the image settlement below says so). P1 is not opened until the final key is frozen.
- Settlement first: a separate agent that does not open P1 files looks at the image for every glossed group that the old builder dropped (countcheck/lost_groups_out.txt), and for every occurrence of the signs ʒ, 3, ʃ and 5 in glossed groups. For each group where key and gloss disagree, it records the sign as seen and the clerk's letters as seen, and classes the case as one of: sign misread (fix the transcription), gloss misread (fix the gloss), clerk's slip (keep, mark), or real second value. Results go in glossA2/SETTLE.md before the key is rebuilt.

## Parser
New parser (glossA2/parse2.py) that keeps every glossed group whatever follows it ("/", ".", "·", another group, clear text). It is checked against countcheck/recount.py's unit totals per page before use.

## Hold-out test (fixed now)
- Held-back letter: **P9** (f. 250, Leoli, Rome, August 1495). It is a separate letter from P2-P4, and on its own sheet.
- Key A2-train: built from the glossed groups of P2, P3L, P3R and P4 only. The method is the old one (dynamic-programming alignment of signs to gloss letters, majority value per sign, minimum 2 alignments for a value), run with the new parser.
- Test units: every non-doubtful cipher sign of P9 that sits in a glossed group and aligns to a gloss letter, code words excluded.
- Score: share of test units where A2-train's value equals the aligned gloss letter (u=v, i=j; a double-letter sign matches a doubled letter).
- Control: the same score for 200 keys made by shuffling A2-train's values among its signs (seed 1225).
- **Pass mark: score ≥ 0.85 and score above the best of the 200 shuffled keys.** Report the score, the control mean and maximum, and the signs that fail.
- If it passes, P9 is added and the final key A2 is built from P2, P3L, P3R, P4 and P9, then frozen (sha256) before P1 is opened. If it fails, report the failure and still build A2 from all five, but say that the key did not pass.

## x, #, oo and other P1-only signs
They count in P1 only if a gloss in P2-P4 or P9 gives them a value (none was found before this plan: x, #, oo, Z, f, m and ꝗꝗ do not occur in any glossed group). Support from P1's own context is reported separately and not counted. Values from other keys (B1, B2) are not support.

## P1
- Decode P1 (glossA/P1_transcription.txt) with the frozen final A2.
- Report units, letter signs, code signs and whole groups (a group counts only if every unit in it is read). Code words count read only if a clerk's gloss somewhere in R1924 gives that same code word a value.
- An agent that did not build A2 recounts P1 from the files.
