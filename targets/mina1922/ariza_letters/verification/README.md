# Checks

**Held-out test, 23 Dec 2026.** `round1/keys.py` (key ESP) and `round1/PROTOCOL.md` were hashed before page 2 of DCXXI.8.781.1 and DCXXI.10.951.1 was downloaded. The runs of the two pages were copied and hashed, then decoded once.

- 289 signs, -3.319 per letter triple; best of 1,000 shuffled keys -4.607.
- 50 of 51 cipher words clean (bar: 0.80). Pass.

Page 1 of each letter had been seen before the freeze. DCXXI.7.666.2 and 8.760.2 were not part of the test.

**Second copy.** A second agent of the same model copied all six letters without the key. On the two tested pages the copies agree on 289 of 289 signs. A third agent, also without the key, copied the other pages later on the same day (`second_copy/copy_B.tsv`): 720 of 722 signs agree. The two others are overtyped: in DCXXI.8.781.1 p1.09 it reads D where the first copy has B (*damas*, now a hole), and in 10.1026.2 p1.05 it leaves the sign open (*gobierno*; outline of D over another letter, and the period note has only "G de Sinaloa"). We count that word as read; if it is a hole, the letter has 3 holes in 24 words. It saw the pencil notes on DCXXI.10.1026.2 and says it did not use them.

**Period notes.** DCXXI.10.1026.2 has a pencil note beside each of its 13 runs. A second agent, who saw only the margin, copied them again on 23 Dec 2026 at about 02:15 UTC, the test score being known (`period_clear/notes_10.1026.2_B.txt`). They agree with the cipher, with these differences: the notes are shorter (no *candidato*, no *felicista* after Ramírez), the second agent reads *Felicita* where the first read *Felicista*, both read *Cerrillo* for *Cerrillos*, and *Gabay* is not sure to the second. The key does not come from these notes.

`round1/` also holds the keys of other letters tested on the same day (duhart1926, mariscal1922, perez1923, seavell1923).
