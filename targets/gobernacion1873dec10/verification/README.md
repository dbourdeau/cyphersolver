# Test

SHA-256, taken on 22 December 2026 and ours only. Before any attack: plan (`PROTOCOL.md`) b1dc43ed4a248333ce9ba47b0731d0a806226d0328206a48be887c8877de96ee, transcription as used de4c7b96f87745b7fff992a098517af558e0a7bece7cef66c5b226c2c8cf510c. Before the single run on the held-out part: solver's key 2234acb4516c8c63be9f88a4afbb19c5cd1d6d5cc0ee980a10d28cfd74bda933, corrected key cfb1cdeacbd2745d7186ce84092c46866c00bf59ec48e31da60b902eeb5ea2b8.

The published `transcription.txt` has the same groups in another layout.

Raw output on the held-out part: *eltreintadenoviem??e* (corrected key), *eltreinladenoviem??e* (solver's key). 22 and 83 do not occur in the first 127 groups. The score is the mean log-probability of Spanish five-letter sequences; windows with a missing letter are left out.

`hom.c` is the solver, `shuffled_refits.txt` the 40 runs on shuffled groups, `MEASURE.txt` the result. The language model (4.76 million letters of Spanish books, 1880-1926) is not included.
