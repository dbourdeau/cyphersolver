# Files of targets/iberville1717

No image is here. Files listed in `SHA256SUMS` with their hashes.

| Path | What |
|---|---|
| `transcription/R8071.txt`, `R8072.txt`, `R8073.txt` | Frozen transcriptions: numbers and the plaintext written over them |
| `key/table-paris.tsv` | The table: number, word, agreeing lines, lines, p, supporting lines |
| `ciphertext/*_numbers.txt` | Numbers only, derived by `derive.py` (the files the counts are measured on) |
| `decode/*_decode.txt` | The table applied mechanically. Decoded, not read |
| `derive.py` | Writes and checks the two derived folders (`python derive.py --check`) |
| `measure/` | Protocol (French, hashed; English summary), held-out list, outputs, scripts |
| `measure/reproduce.py` | Re-runs the frozen scripts in a temporary copy and compares the outputs byte for byte |
| `second-reader/` | Blind second reading of the doubtful positions |

## Frozen files
The transcriptions, the table, everything in `measure/` except `PROTOCOL_en.md` and `reproduce.py`, and the TSVs in
`second-reader/` are byte-for-byte copies of the files as frozen. Their hashes are those of `measure/SHA256.txt` and
`second-reader/SHA256.txt`. They have therefore not been edited, and:

- Headers, comments and outputs are in French. In the transcriptions, "usage local PRIVÉ" (private local use) was a
  working label; "#GLOSE" is the plaintext line written over a line of numbers, "#CLAIR" text in clear on the page. The
  "brief" they mention is an internal instruction file that is not included.
- `measure/SHA256.txt` uses the names of the original layout (all files in one folder, `../lot1/R8073.txt` beside it).
- `prep_paris.py`, `build_paris.py`, `measure_paris.py` and `compare_table3.py` contain the absolute path of the
  machine they ran on. Use `python measure/reproduce.py`. `compare_table3.py` also needs the Châteauneuf table
  (`table3/table3.tsv`), which is not included; its output is `comparaison-table3.txt`.
- `R8073.txt` has a column pairing words with numbers by horizontal position. It is approximate and was **not** used:
  the scripts only take the words of each line together. It gives "Phelypeaux" for a countersignature that looks like
  "Pecquet".
- The 12 null values are excluded wherever they occur, not only on R8072 P18.

The times in the `SHA256.txt` files are from the local clock: nothing left the machine before the measurement.
