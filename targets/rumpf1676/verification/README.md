# Verification files

- `PROTOCOL.md`, `PROTOCOL-2.md`, `hashes.txt`: rules fixed in advance and SHA-256 of rules, copies and keys (images left out). When `settle.py` was hashed, the copies stood in a folder named `pass2/`; here it is `copies/`, so its hash differs by that one word. Copies are named `C_..`, `D_..` as in the list.
- `copies/`: blind copies C and D of scans 3, 10, 13, 17, 20, 24 and 33 from the 5,000 px images. L = numbers, G = words written above them, with their place.
- `pass1/`: blind copies A and B from the 900 px images, not used.
- `key_K0_rumpf1675.tsv`, `key_K1.tsv` (gaps inside blocks filled), `key_K2.tsv` (scan 20 added; the key tested). `../key.tsv` is the last key.
- `ref_v24.tsv`: the words over the numbers of scan 24 used for the test. Two words were left out because the copies differed.
- `measure_v24.py`, `measure_plain.py`, `v33.py`, `posthoc.py` and their `RESULT-*.txt`. `posthoc.py` was written after the score was seen.
- `measure_plain.py` and `v33.py` need the Dutch corpus named in NOTES.md, which is not here. Without it they still run but every score comes out the same and means nothing.
