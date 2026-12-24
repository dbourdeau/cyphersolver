# Score Note — Matignon Cipher-1 (`cat#2840`)

## Repository Model Verification (`fr-1530-despatches`)
Using the repository's own French language model (`lang.lm.load('fr-1530-despatches')`) order 4, without spaces, printed by `audit_matignon_key.py`:
- **Matignon decode (`cat#2840`):** **`−3.05` per letter**
- **Best of 1,000 shuffled alphabets:** **`−4.57` per letter**

`audit_matignon_key.py` has been updated to read `transcription_70lines.txt` and `key.tsv` directly from this folder and call `from lang import lm; lm.load('fr-1530-despatches')` instead of referencing a local `fr_4gram.bin` or `decode_matignon_full.py`.

## Note on Earlier Scores
- The earlier **`−6.5025` / `0.05 sigma`** header came from a byte-offset bug in an early local script (`fr_4gram.bin` read from offset `0` instead of `sz - 456976 * 4`).
- The earlier **`−5.2519` / `+19.51 sigma`** figure came from that local `fr_4gram.bin` file (not distributed in this repo), so we use the maintainers' reproducible **`−3.04` vs `−4.58`** result as the canonical figure here (now `−3.05` vs `−4.57` from the script itself). The model's source text is only in the maintainers' checkout, so others cannot rebuild it yet.

## Note on Sign `6` (`p` vs `m`)
In `transcription_70lines.txt`, `6` and `6bar` were pooled under `p` (with `m` assigned separately to `I`, `8`, and `lam2`). I did not separate a `p` form from an `m` form of sign `6` reliably on the scans I used, so `pin` (V17) and `axces` (V22) remain open.
