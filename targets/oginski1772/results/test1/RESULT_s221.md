# RESULT s221R (held-out draw 12), first pass = figure of record
- Groups scored: first 120 of the frozen transcription (lines 1-7 = 109, + 11 of line 8).
- Ledger (LEDGER_s221.tsv): S 69 + P 38 + N 4 + NULL-by-rule 9 = 120.
- Strict = S / all = 69/120 = 57.5%. S / non-null = 69/111 = 62.2%. S+P / non-null = 107/111 = 96.4%.
- PASS BAR (>= 65% strict): NOT MET (57.5%; 62.2% on non-null).
- Controls, stat A (pre-set: mean letter-trigram log P, 18th-c Polish corpus 397,217 chars from Wolne Lektury: Krasicki, Niemcewicz, Staszic):
  seed 20261112: key-shuffle rank 202/5001, ct-shuffle rank 29/5001; seed 7: key-shuffle 210/5001, ct-shuffle 36/5001. NOT rank 1.
- Controls, stat B (POST-HOC, defined after A: mean trigram log P across value junctions): seed 20261112 key 10/5001, ct 52/5001; seed 7 key 15/5001, ct 74/5001. NOT rank 1.
- Verdict for this page: decoded with the 454 Ogiński card into Polish diplomatic prose (Kaunitz, Austrian army, despatch to the King), but the brief's pass test is not met: strict below 65%, controls not rank 1. The control statistic is weak (every key value is itself a Polish word or syllable, so shuffled keys also score well on trigrams; small verse-heavy corpus).
