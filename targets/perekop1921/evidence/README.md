# Evidence files

- `width_search.txt`: the ciphertext-only width search of 11 December 2026 (OpenAI GPT-6.3 Astra). One line per input and width (12 to 36): input name, width, best score (higher is better) and the best order found. Inputs: `scan` (the working copy, telegrams/6784/first/working_copy.txt), `sol` (the catalogue copy, first/catalogue_copy.txt), `masked` (the working copy with 84 cells hidden), `shuffle0`-`shuffle7` (the working copy's letters shuffled), and planted random keys at widths 25, 26 and 31 on reserved corpus text, with (`noisy`) and without (`plant`) 56 substituted letters.
- `controls.json`: the best result per input, the fixed-width (26) runs with the width supplied, and the masked-cell check. These were computed on the working copy, before the six corrections of telegrams/6784/corrections.tsv; the corrections change letters, not the order.
- `re_solve.md`: the re-solve by a second model inside the project.

The masked-cell check is retrospective: the full text and the likely width had been seen before it was run, so it is not a held-out witness.
