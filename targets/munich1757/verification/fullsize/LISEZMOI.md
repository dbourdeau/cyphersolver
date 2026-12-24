# Full-size copy

- `copy-instructions.md`: what the two copyists were given (in French). `IMAGES.sha256`: the ten images, not copied here.
- `copies/g1.txt`, `copies/g2.txt`: numbers and clear text, line by line, frozen before they were compared (`GEL-copies.full.txt` as frozen, `COPIES.sha256` the same two hashes with their paths; local hashes only). They keep their errors. Copy 1 is by the agent who made the key; copy 2 by two others, blind to it (g2a and g2b in the hash list are its two halves).
- `tools/compare.py copies/g1.txt copies/g2.txt` gives `AGREEMENT.txt`.
- `tools/values.txt`: the values, cut by one agent from both copies' clear text. `tools/key.py`: figures settled after the freeze.
- `tools/build.py OUT` writes `key.tsv`, `transcription/` and `decryption/`; its output is `BUILD.txt`.
- `tools/compare_small.py` with the folder of commit fa7388cd80c gives `COMPARE-SMALL-IMAGES.txt`.
- `ERRATUM.md`: what the first, hashed files got wrong.
