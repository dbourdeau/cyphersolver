# Rule: the sixteen published despatches against their Warsaw clear copies (ZbPop 423)

Written 24 December 2026 before any figure below was computed. Whatever comes out is published. The key (v8, Malcolm McBratney), the cipher of record
and the readings were published earlier and are not changed. The hash of this rule was made locally, not posted first.

Already known: the first and last scan of each clear copy had been set against the decryptions (`BODIES.txt`; best scan of each 0.69-0.94 of the letters).
So a high figure is expected. The new things measured are the hit rate per group and how many words the readers left unmarked are right.

1. Clear copies: all scans, two AI copyists who saw neither cipher nor each other (`M_C/M_D`, `N_C/N_D`). Words on which they differ, or that one doubts, become `[...]` by script. No word settled by hand.
2. Groups: `tools/scorer_A.py`, key v8, S+P strict, headline line, on the frozen `lot*/cipher_No*.txt`, one run per despatch. Line: R >= 65 % and rank 1 of 5,001 in all four control runs.
   The clear copies hold whole despatches. Parts written in ordinary script in the original, and the untranscribed start of No 48, have no cipher groups: they lengthen the clear text and do not enter R.
3. Words: for both readers, a word without brackets is right when all its letters stand at their place in the clear copy (longest-match alignment, as in `lot3/tools/shares.py`). Floor: the same count
   against the clear copy of the next despatch in the list. Counted with all words, then without capitalised words (proper names and titles).
4. Guesses: tokens that are one whole `[?word]` are counted the same way, apart. They stay holes in the published shares.
5. No published share, state or reading is changed by this. Errors found are listed as unmarked words of the reading of record that do not stand in the clear copy.
