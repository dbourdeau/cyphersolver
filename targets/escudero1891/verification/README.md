# Verification files for the Clave Nº 1 measurement

These are the files hashed on 18 Dec 2026 before the measurement, with the results they produced. They are copied unchanged from the author's working folder; their SHA-256 are in [`../SHA256SUMS.txt`](../SHA256SUMS.txt) and in [`MANIFESTE-HACHAGE.txt`](MANIFESTE-HACHAGE.txt). The protocol, the manifest and the script comments are in French, as written. The manifest was kept locally and was not posted or timestamped outside the author's machine before the measurement.

| File | Role |
|---|---|
| `PROTOCOLE-CLAIR-CONNU-1.md` | the protocol, not included (internal working rules; sha256 0e18f314... in `MANIFESTE-HACHAGE.txt`, file available on request) |
| `scripts/couverture.py`, `scripts/mesure.py`, `scripts/commun.py` | coverage, the one measurement (W1 and W2), shared code |
| `scripts/escudero-1-2_mesure.py` | only its language-model function is used (Witten-Bell 4-grams) |
| `data/table.tsv`, `data/table.sha256` | the frozen table (identical to `../key_frozen.tsv`) |
| `data/couverture.json`, `data/mesure.json` | results of the two scripts |
| `inputs/TRANSCRIPTION-DLI.31.604[37].1.md` | the reconciled transcription of 6043 and 6047 read by the scripts (the same groups as `../transcription_6043.txt` and `../transcription_6047.txt`) |
| `lm-es1900/` | description of the Spanish corpus (13 public-domain books, Project Gutenberg): manifest of the books, build script, sha256 of the corpus. The corpus itself (4.76 million letters) is not stored here. |
| `replay_measure.py` | new, not hashed before the measurement: runs the hashed scripts again |

## What is fixed in the measurement

- W1: 2,000 tables of the same shape. The values of the 30 groups that have a value in the frozen table (10, 19, 20, 21, 22, 23, 25, 28, 29, 32, 33, 35, 36, 37, 38, 39, 42, 43, 49, 59, 62, 63, 65, 78, 80, 87, 88, 89, 90, 97) are shuffled among those groups; 27 and 85 stay open. Seed 6053 (`random.Random(6053)`, one shuffle per table). The list is the one `mesure.py` builds from the table (`gk`); the earlier text said 31 groups by mistake (the table has 32 groups, 30 with a value).
- W2: the frozen table on 2,000 texts whose group positions are shuffled inside each telegram (clear words in place); seeds 1892000 + i.

## Replay

Python 3, standard library only (no numpy). From the repository root:

    python3 -I targets/escudero1891/verification/replay_measure.py /path/to/corpus-es1900-letters.txt /path/to/empty_dir

The script checks every hash it reads (including the corpus, sha256 c2c3b3ec...), lays the files out in the empty directory, replaces the author's absolute paths in memory (the hashed scripts are not edited) and runs `couverture.py` then `mesure.py`. It takes a few seconds. On the author's machine it gave coverage 58 of 71 and S −1.5793, W1 best −2.9168, W2 best −2.7922, and a `mesure.json` identical byte for byte to `data/mesure.json`.

Not reproducible from the repository alone: the corpus itself. It can be rebuilt with `lm-es1900/build_corpus.py` from the 13 books listed in `lm-es1900/MANIFEST.json` (it reads them from a local folder; edit the path in line 3 for your copy), or taken from the author on request. Without it the language model, hence the three figures, cannot be recomputed.
