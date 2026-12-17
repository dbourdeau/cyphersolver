# Frozen test plan: RIC cipher, C.I. Nenagh to D.I. Newport, c. 16 May 1921 (IE-MA-CP-05-02-18 p. 33)

Written before any decoding of the target. Lead agent (Claude Opus 5.5), 14 Dec 2026.

## Why
GHQ Intelligence could not read it (23 May 1921, same file p. 37: "Sorry I could do nothing with the message contained in para. 2 of yours of the 17th"). Period sources say RIC letter ciphers of 1920-21 were reciprocal keyword alphabets with the first three and last three letters dummies (GHQ to Tipperary No. 1, 22 Jan 1921, p. 6; Mulcahy BMH WS 1468 p. 8; Archer WS 819 p. 18; Sharkey WS 1100 p. 9), later a "double" form with two keywords (Archer). GHQ's failure is most likely a missing keyword (decentralised keys: GHQ, 1 July 1921, p. 41), which a ciphertext-only search does not need.

## Input
transcription.txt (T1 = T2, 108 letters). Body = letters 4-105 (102 letters), dropping three dummies each end as the period sources say.

## Tests, in order (stop at the first that passes)
- H1: reciprocal substitution, solver.py mode inv, 40 restarts, seed 1.
- H2: general substitution, solver.py mode gen, 40 restarts, seed 2 (covers two keywords).
- H3 (only if H1 and H2 fail): same two modes on the full 108 letters (no stripping) and on 9-shaped G read as S.

## Tool qualification (done before freeze)
plants.py: 10 police-style English messages of 96-105 letters, three random dummies each end; recall 10/10 (inv) and 10/10 (gen) at >= 90% letters right. True plaintext scores -3.92 to -4.34 per letter.

## Controls
20 shuffles of the same 102 body letters (seeds 1000-1019), each solved like the target in the passing mode, 40 restarts.

## Pass mark (all four)
1. Target best score per letter is above the best of the 20 shuffled controls by at least 0.25 per letter.
2. The best key's decode reads as English: at least 80% of the 102 body letters fall in English words or place/person names when the lead segments it, and at least 70% for an independent reader given only the decode.
3. Key stability: at least 3 of the 40 restarts reach the same top key (allowing differences only in letters that do not occur in the body).
4. H1 keys: report whether the key fits a keyword construction (Collins's PORTSAID layout, Archer's SWITZERLAND layout, Sharkey's CUMBERLAND layout); this is descriptive, not part of the pass.
A miss is reported as a miss.
