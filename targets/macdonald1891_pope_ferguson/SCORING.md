# One sensitivity check for −970

The proposed key, plaintext, earlier ranks and review are already known.
This fixes one additional score before computing its result. It is a local
commit, with no public time stamp before the run and no held-out evidence.

Run `python3 sensitivity.py` once for the reported result. Use the same
seven code numbers in file order as the original sweep. Omit both doubtful
groups, regardless of the image recheck. Keep the original index, printed
corrections, canonicalization and 20,000 count rows. The existing SHA256SUMS
identifies these inputs and sweep.py.

Replace the three frequency bands with the sum of natural log counts
relative to the smallest included count. A missing word or row contributes
zero. Round each weight to the nearest millionth before summing. Use no
word order, historical names, date prior or spelling variants. For all
25,000 sender offsets subtract the offset from each code number modulo
25,000. Report one plus the number strictly above −970, ties including
−970, its score and all maxima with their words. Also show the opposite
sign. Use the original 499 samples from Python Random(1891), each seven
different uniform numbers from 1 through 25,000. Count samples whose best
offset equals or exceeds the score at −970. Report the result whatever
the rank. These reuse the original controls and do not test the historical
interpretation.
