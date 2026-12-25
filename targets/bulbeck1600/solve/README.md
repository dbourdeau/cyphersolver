# Solve files (f. 115r, ciphertext only)

- `ct_115r_firstpass.txt`: the first-pass sign transcription of f. 115r that the solver saw, with its provisional codes
  (header). Several shapes were merged in it (4 for l, n and a; 9 for r and for l; T for u and for the h-variant Θ); the
  normalised transcription is `../transcription.txt`.
- `build_enhg.py`: builds the 5-gram letter model (`enhg_5.bin`, 47.5 MB, not committed) from the German Text Archive
  (DTA) CSVs of 1520-1660 in github.com/alexanderboxer/voynich-attack (`corpora/german/DTA`, column `textstring_rich`);
  `lm_texts_used.tsv` lists the 542 texts and their sizes. Alphabet a-z without j (j = i), word gap as a letter.
- `anns.c` (`gcc -O3 -march=native -o anns anns.c -lm`): simulated annealing over sign-to-letter keys, scored by the
  model, with a soft one-to-one prior; `run.py` parses a transcription and calls it.
- `blind.py <file> noclear|clear <restarts> <seed>`: the solve. `noclear` gives the solver the cipher signs and the word
  gaps only; `clear` adds the clear words of the page as fixed letters. Logs: `blind_noclear_seed101/202/303.log`
  (24 restarts each, same best key, score -928.8), `blind_clear_seed404.log` (same key).
- `control_shuffle.py`: the same solver on 20 shuffles of the sign stream, word lengths kept (`control_shuffle.log`:
  best -1216.4, median -1299.9, against -928.8).

Run: `ENHG_LM=enhg_5.bin python3 blind.py ct_115r_firstpass.txt noclear 24 101` (about 10 s on two cores).
