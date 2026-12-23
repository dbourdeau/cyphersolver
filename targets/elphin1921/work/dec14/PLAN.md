# Frozen test plan: two R.I.C. telegrams, Elphin and Strokestown, 11 Aug 1921 (IE-MA-CP-04-36 p. 26)

Written before any decoding. Lead agent (Claude Opus 5.5), 14 Dec 2026.

Why: the brigade O/C could not read them (p. 27); the system of the same months is the reciprocal keyword alphabet with three dummies at each end (nenagh1921, this session: keyword PASTURE, 16 May 1921). Two messages of one day, between the same two stations, probably share the keyword.

Input: transcription.txt. Bodies: E1 letters 4-60 (57), E2 letters 4-36 (33).

Tests (stop at the first pass):
- T1: keyword-layout search (kwsearch.py) over /usr/share/dict/words, joint score of E1+E2 bodies.
- T2: if T1 fails: solver.py inv on E1+E2 bodies concatenated (40 restarts), then on E1 alone.

Qualification (run after this freeze, before the target; a failure stops the target run): plants_kw.py: 10 plant pairs of 57+33 letters made with random dictionary keywords in the layout; T1 must rank the true key first in at least 8/10.
Controls: 20 shuffles of the joint body letters (seeds 2000-2019) through T1; record the best.
Pass mark (all): (1) T1 top score above the best shuffled control by at least 0.25 per letter; (2) the decode reads as English over at least 80% of the 90 body letters (lead) and 70% (independent reader given only the decode); (3) a miss is reported as a miss.
