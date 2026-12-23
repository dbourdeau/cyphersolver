# Checks

**No held-out test.** The key (DUH in `round1/keys.py`) was hashed on 23 Dec 2026 before page 2 of DCXXI.14.1412.2 was downloaded. That page turned out to have no cipher. The 1926 letter had been seen before the freeze, so it is not a test either.

**What supports the key.** It was found in the letter of 1927 and gives Spanish in the letter of 1926 with the same pairs. The frozen key exchanges M and X in both letters. The runs of 1927 have M and X as themselves (*armas*, *mexicano*, *Montero*); this was seen afterwards.

**From one letter to the other, after the fact** (`cross_letter/check.py`, `cross_letter/result.txt`). The maintainers proposed this check. The key of the letter of 1927, unchanged, on the 549 signs of the letter of 1926:

- -3.542 per letter triple; best of 1,000 shuffled keys -4.814 (-4.940 and -4.672 with two other seeds).
- 81 of 105 words clean (0.771), under the 0.80 bar of our other tests. The ten words lost all have M or X. With M-X exchanged, seen in this letter, 91 are clean (0.867).

Both letters had been seen, so this is support for the key, not a held-out test.

**Copies.** The transcription is by an agent without the key. The main agent did not write out a full copy of its own, so there is no agreement figure.
