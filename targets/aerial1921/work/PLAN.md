# Frozen test plan: two 2nd Southern Division intercepts, 28 Oct and Dec 1921 (IE-MA-CP-05-02-01 pp. 70 and 94)

Lead agent (Claude Opus 5.5), 14 Dec 2026, before any decoding of S1 or M1.
Why: both are letter ciphers copied from police traffic in the 2nd Southern Division area; the R.I.C. letter cipher of 1921 is a reciprocal keyword alphabet in one of two set-ups with three dummies at each end (nenagh1921). M1 is from a Head Constable to a Sergeant (police).
Bodies: S1 letters 4-60 (57), M1 letters 4-31 (28).
Tests (run_s.py target): T1 the six known keywords (PORTSAID, PERSIANGULF, CUMBERLAND, SICAMORE, PASTURE, INTERVAL) in both set-ups; T2 /usr/share/dict/words in both set-ups; T3 (S1 only) reciprocal annealing, 40 restarts. M1 (28 letters) gets T1 and T2 only: annealing at that length cannot pass a control.
Qualification (after freeze, before target): run_s.py plants: T2 must recover the exact plaintext in >= 4/5 plants at 57 letters; at 28 letters the recall is reported and sets how far an M1 result can be trusted (below 4/5, an M1 result can be at most a lead).
Controls: 20 shuffles through the passing test (run_s.py controls ID TEST).
Pass mark (all): best above the best control by >= 0.25 per scored quadgram; decode English over >= 80% (lead) and >= 70% (independent reader); for T3, >= 3/40 restarts on the top key. A miss is reported as a miss.
