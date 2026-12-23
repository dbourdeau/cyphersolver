# Frozen plan (round 4): "From Brig. Tipp" Playfair message, Dec 1921 (IE-MA-CP-05-02-01 p. 104, para. 5(4)), 54 letters

Lead agent (Claude Opus 5.5), 14 Dec 2026. NOT blind: in round 3 the dictionary keyword PALSTER gave fragments (SEVENTYTWOHRS ... TOMOVETOENG..), 0.33 per quadgram above its best control, and HALCYON (the Oxfordshires' key of 11-14 Dec) gave nothing (-8.01). This test was designed after seeing that.
Why: a dictionary word scoring well with readable fragments may be a near neighbour of the real keyword (a name, a non-dictionary spelling, or a phrase), whose square shares many digraph relations.
Candidates (cands.py, fixed before the run): every string within two edits of PALSTER (substitution, insertion, deletion, neighbour swap), HALCYON and its one-edit neighbours, the 19 recorded police keywords, and 92 regimental, place and phrase strings of the area and period (listed in cands.py): 70,677 strings, 43,052 distinct squares. I=J (cipher J read as I).
Test (run_bt.py target): every candidate square on the 54 letters, scored per scored quadgram (pf.py, the round-3 module with the J fix).
Qualification (after freeze, before target): run_bt.py plants: 8 plants of 54 letters under random candidate squares; >= 6/8 exact.
Controls: 20 shuffles of the 54 letters through the same candidate set (seeds 9100-9119).
Pass mark (all): best above the best control by >= 0.25; decode English over >= 80% of letters (lead) and >= 70% (independent reader). Otherwise a miss. The round-3 fragments are not counted as evidence.
