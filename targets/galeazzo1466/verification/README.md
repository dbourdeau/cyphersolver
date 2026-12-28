# Checks for galeazzo1466 (27 Dec 2026)

- `frozen/`: the first transcriptions of nos. 149 and 186 and the protocol, hashed before any key trial (`SHA256SUMS`). They are not changed; the settled files are one folder up.
- `prep.py`: turns `no149_first_transcription.txt` into numbers for the solver.
- `solve.c`: the annealer. It reads `n4.bin`, the table `n4` of `targets/serristori1554/italian_model.npz` written as 26^4 little-endian float32 (not copied here), and the output of `prep.py`.
- `solver_scores.txt`: best score of each seed in the real order, and of ten shuffled controls.
- `align186.py`: alignment of the note of the time to the signs of no. 186, with 1,000 rotated or shuffled controls. Run it from this folder: `python3 -I -B align186.py`.
