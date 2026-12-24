# NAP-CMP-24 method addendum v1.2, 24 Dec 2026: BLIND_N4 (written and stamped BEFORE any N4 comparison or decode)

Adds BLIND_N4 to NAP-CMP-24 on the coordinator's instruction. Method v1.1 (this folder) applies, with the points below. N1 outputs already made are not re-run.

1. Input: out/BLIND_N4/blind_figures_v1.0.txt, SHA-256 41b3c703a93f476df40488f6c926011bf1047c70d07daa5d56d9d45affefb19b; equals its stamp manifest ed9f78e413ba4261bfb6d9e1e2aff1cafe8200c39399c0089efa326776443f4e (4 of 4 RFC 3161 verify). Records R8130, R8137, R8140.
2. Ours: the frozen S2_01 held-out transcription v1.0 (tokenised notation; figures rebuilt by the inverse of the notation as v1.0 s.2.1), key A v1.0, decoder S2_01/D1_decode/decode_v1.0.py (S2_01 merge rule). Figures of record: ledger (R8140 150/163, R8137 129/145, R8130 225/248). Caveat carried from S2_01: our reader already knew key v1.0, so ours is not key-blind.
3. N4 parsing: as N3 ("Lnn ... [n=..]", "--- Pn ---" page lines, NOTES / TOTAL / SUMMARY dropped); figures need not be space-separated. The reader's r-shaped sign (R8130, R8140) is treated exactly like N3's a-sign: one figure; against our 2 it is class A_SIGN (cost 0.5; neither agreement nor disagreement; "if r = 2" reported); decoded as 2. "[4|11]" (R8137) is one figure with first option 4 (the two-figure option cannot match one figure; noted). The flat-topped 3 of R8137 is kept as 3. A dot "." is not a figure.
4. Alignment unit: R8140 ours has one header naming P1 and P2 and no page split, so v1.0 s.4.1 applies: the whole record is one stream on each side (the v1.1 one-side-only page rule does not apply where our single page covers both images). R8130, R8137: one page each.
5. Decode once, read figures, disagreement verdicts, flags and 5,000-shuffle controls at seeds 20261112 and 7 as v1.1. Outputs carry the suffix _N4_v1.0 in the same step folders.
6. Combined table: N1 + N2 + N3 + N4, every record, then the total; records with no blind reader named.

AI-checked; no person has checked this by hand.
