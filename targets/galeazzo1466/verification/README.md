# Checks for galeazzo1466 (27 Dec 2026)

The protocol and the hashes were made for nos. 149 and 186 together. No. 186 has another key and stands in `targets/panigarola1466`, with its alignment script and a copy of these frozen files.

- `frozen/`: the first transcriptions of nos. 149 and 186 and the protocol, hashed before any key trial (`SHA256SUMS`). They are not changed; the settled files are one folder up.
- `prep.py`: turns `no149_first_transcription.txt` into numbers for the solver.
- `solve.c`: the annealer. It reads `n4.bin`, the table `n4` of `targets/serristori1554/italian_model.npz` written as 26^4 little-endian float32 (not copied here), and the output of `prep.py`.
- `solver_scores.txt`: best score of each seed in the real order, and of ten shuffled controls.
- Review of PR #4554 (28 Dec 2026): the annealer was written again in another language, with another random generator, and run on the frozen transcription. It reached the same best solution, -561.42, in 3 of 10 restarts; eight restarts on shuffled signs stayed at -755.71 or lower. Its text already has *zifra*, *qua* and *habia*, so the values of `8o`, `Ko` and `8` come from the solver too; only `op` (*ss*) comes from the word.
