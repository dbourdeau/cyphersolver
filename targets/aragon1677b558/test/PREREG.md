# PREREG — BNE Mss/2043 f. 558r-v, second cipher (30 Dec 2026)
State of knowledge, said honestly: the reader (one AI agent) copied the signs first (transcription_v1.txt, frozen), but had been
given a few pairs and the subject beforehand, then read the clear copy and saw most of the alignment of BOTH pages before
writing this file. The held-out part is therefore not blind: this is a test of consistency (do the values forced by f. 558r give the
clear copy on f. 558v?), not a blind prediction. No score has been computed yet.
- Training: f. 558r, lines 6-23. Held out: f. 558v, lines 1-15. Fixed by the leaf, not chosen by the result.
- key_train.tsv holds only values that f. 558r gives beside its clear copy. The four signs beside "hijo" and `fep` give no value.
  `s` = o (three places on f. 558r); at "juan" it stands where j is wanted: left as o, counts as an error.
- Correction to transcription_v1 before the measure: r21 `tic ##` is `tuc ##` (enlarged image: no accent, u form, as in r18). Doubts settled for
  the measure: r09/v12 `20 c)` = one group 20c); r08, r10, v11, v12, v13 `10|lo` = one sign 10; r14 39 kept as 39.
- Score: 2*LCS/(length decoded + length clear), letters summed over passages of passages.tsv; u=v, i=y=j except the initial of
  Juan (j); unknown sign = "?"; sign lost in the fold = nothing. One run.
- M1: training values on all held-out passages. M2: only passages whose signs all have a training value and with no lost sign.
  M3: with seven values foreseen from the rows seen on f. 558r (f- = l, ch- = t, x- = v, -x = n, 29-32 = me..mu): fa la, cha ta, che te,
  cho to, xi vi, ex ne, 28 ma. Controls: 200 shuffles of the values among the signs, seed 2043.
- Criterion: M1 >= 0.85 and >= best control + 0.30 = pass; otherwise partial. Coverage always given beside the score.
