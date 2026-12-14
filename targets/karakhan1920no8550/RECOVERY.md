# Reproducing the proposed order

Run `python3 -IB replay.py` here. The [key](key.json) lists the zero-based block number for each plaintext column from left to right. Columns 0 through 2 take 14 cells each and the other 16 take 13. Fill each column downward in block order and read across. Both tapes keep every slot, including the masks. The script checks inversion of both projections and the ten uncertain positions.

The [ledger](evidence/token-ledger.tsv) divides the fitted output into 22 exact and 20 open editorial spans outside STOP and apparent separators. The mask before the proposed country is provisionally grouped with the separators. The other mask remains part of an open preposition. These divisions are editorial. Only the unchanged first projection supplies exact spans. The profile retains decoded, not read pending review.

## Refit

With a local repository containing the [hashed sources](recovery/source-hashes.txt), Python with NumPy and a C++17 Clang compiler, run the following from this directory. Use a fresh output directory. The binary model expects little-endian float32. Different standard libraries may produce different annealing sequences.

```sh
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new-work
```

The runner rebuilds the Russian transliteration four-gram score, checks its hash and repeats the searches. Each width from 12 through 35 gets 12 restarts of 45,000 iterations per trial. Trial zero uses the original [ciphertext](ciphertext.txt). Other trials shuffle letters with the masks fixed. The [pilot](recovery/pilot.tsv) has two shuffles per width. The [expanded run](recovery/expanded.tsv) includes the pilot and uses 39 shuffles per width.

The best observed score per slot was 0.831693 at width 19. Width 35 came second at 0.661059. The best shuffled fit at width 19 scored 0.170434. Across 936 shuffled fits the strongest reached 0.646678 at width 35, trial 6. Seeds vary by width. The width and order were fitted to the full message, and the second transcription is from the same sheet. The comparisons establish neither a significance probability nor a held-out reading.
