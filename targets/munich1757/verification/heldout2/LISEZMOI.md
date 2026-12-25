# Second held-out test, 24 December 2026: order of the files

1. **Before any of the eight images was looked at** (`FREEZE.sha256`, `FREEZE-TIME.txt`, own commit): `PROTOCOL.md`, `tools/measure2.py`, `tools/mask.py`, the copying instructions, `IMAGES.sha256` (the images are not here), `../../key.tsv` unchanged.
2. **Before the measure** (`copies/COPIES-RAW.sha256`, `copies/COPIES-SETTLED.sha256`, own commit): two copies of the numbers, two of the clear text, the settled copies. The hashes in `COPIES-SETTLED.sha256` include the key, the program and the protocol again.
3. **The measure**, one run: `RESULT.txt`. To repeat it: `python3 tools/measure2.py ../../key.tsv copies/numbers-settled.txt copies/clear-settled.txt`.
4. **After the test**: `tools/values-after.txt`, `tools/build_after.py`, `BUILD-AFTER.txt`, and in the target folder `key-extended.tsv`, the three April letters, and all of `decryption/`.

Remarks on what differs from the protocol or was not foreseen:
- The images were hashed by program before the freeze; they were not displayed.
- The two copies of the numbers were the same, so nothing was settled there (`numbers-settled.txt` is copy 1). In the clear text the 25 places are spelling only; after the program's normalisation both copies and the settled one are the same text, so the run on the raw copies, allowed by the protocol, was not made: the sign `~` is the only other difference and is not used.
- Image 90 has no line of numbers, nor have 91 right, 94 right, 103 left, 104 right and 105 right.
- Struck words and struck numbers are left out, as the program says.
- After the result was committed, the same command was run once more on the same files to check that it repeats: same output. Nothing was changed for it.
