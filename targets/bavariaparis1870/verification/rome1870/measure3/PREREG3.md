# Criterion frozen before the measurement (22 Dec 2026, local hashes, no outside timestamp)
Pieces: BayHStA, Gesandtschaft Päpstlicher Stuhl 816, images 016 (lower part), 017, 019, 020. Figures over clear text.
Figures: one model reader that did not know the key (900-pixel images). '?' marks kept at the reader's best figure; '??', single or missing figures = unreadable.
Left out before any calculation: image 017, last word (clear text not legible) with its groups 18 12 57 and the mark '11';
image 019 line 4, the marks '27??' and '12?' and the words 'Instruktion über', which carry no figures. Clear texts are that reader's.
Key: cle-base.tsv, the 42-cell table of targets/bavariaparis1870 (PR #3090), unchanged. Convention: base = (code - 10 + k) mod 90 + 10.
Statistic: that of measure 2 of PR #3090 (dp.c): most groups that agree with the clear text, in order; share = agreements / covered groups.
Controls: 2000 keys with the values shuffled among the cells, seed 20261223.
PRIMARY criterion: k = +19 (found on image 018) for all four pieces, pooled. Met if share >= 0.70 AND agreements and share are both above every control at the same k.
SECONDARY criterion: k free for each piece, key and controls alike (each piece takes the k with most agreements). Same bar, pooled.
  Per piece (descriptive): share, and number of controls at least as good.
The overall verdict is that of the PRIMARY criterion. The secondary is reported apart and does not turn a failure into a success.
Known before the freeze: the notes of PR #3090 say the shift changes from one dispatch to the next, so +19 is not expected to hold everywhere;
the author of this protocol had seen reduced images, and had noticed that 'und' = 10 70 on image 019 would fit +22. No calculation was made.
One run only. Image 018 (28 of 28 pairs at +19) was exploratory, not preregistered, with pairs chosen by hand.
