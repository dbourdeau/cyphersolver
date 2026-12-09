# Addendum 1 (9 Dec 2026, written before any decoding of R5520 or R5541)

Same question, same key, same score, null and marks as `PROTOCOL.md` (frozen manifest stamped 11:13:27 GMT), now for
the two other family E letters whose full DECODE images are on disk:
- R5520 = ASMi Carteggio Sforzesco cart. 1598 no. 46; R5541 = cart. 1598 no. 67.
- Prabal Gupta decoded both (decoded, not read) with keys he fitted separately to each page; those keys are NOT used
  here. Only his R5523 key, as `shape_key_R5523.tsv` (sha256 bb0c0dfb...8478), is applied.

Transcriptions (settled before this addendum was written; no decoding of either letter has been done by us):
- Reader A: blind helper (never saw a key, decode or reading): `blindA/R5520_blindA.txt`, `blindA/R5541_blindA.txt`.
- Reader B: a second blind helper, who did not open reader A's folder: `blindB/R5520_blindB.txt`, `blindB/R5541_blindB.txt`.
- Agreement before settlement: R5520 859/966 (0.889), R5541 1137/1266 (0.898) (`cmp_*_AB.txt`).
- Settlement: a third blind reader decided all 236 differences on the image (`settleAB_*_decisions.tsv`,
  `settleAB/NOTES.md`); `build_settled_AB.py` gives `R5520_settled.txt` (950 positions) and `R5541_settled.txt` (1,257).

Rules:
- Rule A (primary, decides the pass): `shape_key_R5523.tsv` unchanged; shapes absent from it are unknown; "sl" removed.
- Rule C (secondary, reported only): rule A plus the values inferred after the first freeze on R5535/R5537 and listed in
  `../READING.md` (8 = e; 2 followed by o = v; 1 = g; gl = r; gam = t; f = q; + and r = g; dia = q; dot = point,
  dropped). Rule C is not a held-out test of those values for R5535/R5537, but it is one for R5520 and R5541.
- Score, null (1,000 value shuffles, seed 20261209), positive control (R5523) and the statistical pass mark
  (beat all 1,000 AND reach null mean + half the R5523 control gap) as in `PROTOCOL.md`.
- Reading mark as in `PROTOCOL.md`: continuous sense or names/dates straight off the rule-A decode; else
  "key family confirmed, not read", or a miss.
- Script: `transfer_test_addendum.py` (run once).
