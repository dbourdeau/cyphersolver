# State of beling/ on 12 Nov 2026 (kept 25 Dec 2026)

Andrew Beling's cipher transcription, keys, scripts and results as they were before the settled signs went into `../beling/` (see `../NOTES.md`, section of 25 Dec 2026). Nothing here is edited. Only the files that changed there, or that the scripts below read, are kept; his README, readings and round 1 are in `../beling/`.

Run from this folder with `python -I`:

- `scripts/full_decrypt.py`: the figures published before, 2,509 of 2,768 letters (f. 406), 4,526 of 4,983 (ff. 410-411, 0.9083), 7,035 of 7,751 together (0.908).
- `scripts/test_key_v2.py`: the held-out test of round 2, 0.8939. `../beling/scripts/test_key_v2.py` and `build_key_v2.py` run the copies here.
- `sha256sum -c results/frozen_inputs_round2.sha256`: the round-2 hash list (with LF line ends).

`../verification_kubafracek/settle_and_test.py` and `update_main.py` read this folder.
