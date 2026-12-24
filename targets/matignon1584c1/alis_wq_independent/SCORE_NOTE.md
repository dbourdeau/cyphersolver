# Score Correction Note — Matignon Cipher-1 (`cat#2840`)

## Which score is right?
- **`-5.2519` (`+19.51 sigma` vs 1,000 random 26-letter permutations)** is the **correct** score, produced by `audit_matignon_key.py` (which seeks `fr_4gram.bin` to `sz - 456976 * 4`).
- **`-6.5025` (`0.05 sigma`)** in the old header of `raw_decode_70lines.txt` was a bug in an earlier script (`decode_matignon_full.py`), which read `fr_4gram.bin` from byte offset `0` instead of `sz - 456976 * 4` (misaligning the 4-gram float table over the file header).

## Note on sign `6` (`p` vs `m`)
In my unedited transcription (`transcription_70lines.txt`), I pooled `6` and `6bar` together under `p`, while `m` was assigned separately to `I`, `8`, and `lam2`. I could not reliably distinguish a `p` form from an `m` form of sign `6` on the scans I used, so I leave `pin` (V17) and `axces` (V22) marked open rather than guessing.
