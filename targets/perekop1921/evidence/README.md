# Evidence files

- `width_search.txt`: the ciphertext-only width search of 11 December 2026 (OpenAI GPT-6.3 Astra). One line per input and width (12 to 36): input name, width, best score (higher is better) and the best order found. Inputs: `scan` (the working copy, telegrams/6784/first/working_copy.txt), `sol` (the catalogue copy, first/catalogue_copy.txt), `masked` (the working copy with 84 cells hidden), `shuffle0`-`shuffle7` (the working copy's letters shuffled), and planted random keys at widths 25, 26 and 31 on reserved corpus text, with (`noisy`) and without (`plant`) 56 substituted letters.
- `controls.json`: the best result per input, the fixed-width (26) runs with the width supplied, and the masked-cell check. These were computed on the working copy, before the six corrections of telegrams/6784/corrections.tsv; the corrections change letters, not the order.
- `re_solve.md`: the re-solve by a second model inside the project.

The masked-cell check is retrospective: the full text and the likely width had been seen before it was run, so it is not a held-out witness.

The width search used the working transcription before the six corrections. The score uses the Russian Wikipedia extract distributed with Stomoniakov, credited to Wikipedia contributors and the Cyphersolver contributors. From this evidence directory, with Python 3, NumPy and a C++17 compiler, run the following in Bash.

```bash
set -eu
scratch=$(mktemp -d)
python3 -B riga.py prepare "$scratch"
cp riga.cpp riga.sh "$scratch/"
(cd "$scratch" && c++ -std=c++17 -O3 -o riga riga.cpp && ./riga scan.in 12 36 18 54000 6784 > scan.out)
awk '$1=="scan" {sub(/^scan /,""); print}' width_search.txt | diff -u - "$scratch/scan.out"
```

For all inputs, run `(cd "$scratch" && bash riga.sh)`. Each output file corresponds to the rows with that input name in `width_search.txt`, without the name column. The longer fixed-width run uses `./riga scan.in 26 26 160 90000 587026` in the scratch directory. The separate reviewer’s re-solve used a different program that was not retained.
