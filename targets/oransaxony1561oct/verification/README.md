# Verification of the WVO 53 reading

## Copies (`copies/`)
- `copy_53_readerE.txt`: reader E, an AI agent, copied the passage blind from the WVO scans (pages 1 and 2). It saw no other copy, no key and no solution, and it deciphered nothing (`NOTES_reader_E.md`). The copy has 13 lines and 364 signs.
- `check_53.txt`: the first reader's copy, with its own sign names. It has the same lines and the same lengths. The first reader had begun to read the text by eye before the copy was finished, so the copy is not blind to the sense.
- `settled_53.txt`: reader E's copy as base. 14 places that were doubtful or differ between the copies were settled on the image before the solver ran (`SETTLED.md`). The copy was then frozen (sha256 in `SHA256SUMS`).
- One sign stays open: f. 266v line 2, after "werd". It is a flagged stroke, probably e but not certain; ascenders of the German below run into it.

## Who found the key, and how
- **The first reader**, an AI agent, read the passage with a table of its own: `first_reader/decode_53.py` and `decode_53_output.txt`. The script reads `my_copy_53.txt`, which here is `copies/check_53.txt`. It also shows the passage decoded with the key of 57/74: nonsense.
- **A second agent then solved the settled copy with a script.** It had read the first reader's German text, but not its table.
  - The script, `solver/solve.py`, does simulated annealing over keys, scored by German letter 4-grams.
  - The model's corpus is 131,048 letters taken from the German letters printed in Groen van Prinsterer, Archives I (`solver/lm_de.py`). The corpus is not included; `lm_de.py` rebuilds it from the DBNL text.
  - The copy here differs from the frozen solver only in the path of the corpus (frozen solver sha256 bab7ef42...).
- **The two tables give the same value for every sign.**
- **The first reader and the solver are not independent of each other.** The first reader's copy is not blind to the sense, and the solver had read the first reader's German.

## Check by an agent that had not solved 53 (`second_check/`)
Checked by an agent that had not solved it (its files are in `verification/second_check/`): fresh reader, not blind to the gist, blind to the key and the transcription; own copy of the same 364 signs (two doubtful places, no contradiction); own solver on another German corpus (Groen IV and Supplement) gives the same 21 values in 15 of 16 starts (-1.818 a sign; next solution -3.292, nonsense; shuffles -3.345 to -3.454; plant 100%); 66 of 68 confirmed, zw regieren included.

Its files, unchanged (the report itself is CHECK.md in that working folder, not copied):
- `my_copy.txt`: its copy, hashed before it opened any transcription, key or reading (`my_copy.sha256`).
- `compare.py`, `compare_out.txt`: its copy against the settled copy.
- `decode_mine.py`, `decode_mine.txt`, `my_reading.md`: its German from its own copy. The German was written before it opened our reading, but after it opened `key.tsv`, whose evidence column lists words of the reading.
- `control.py`, `control_out.txt`: its solver (iterated local search, 4-grams from Groen IV and the Supplement, 209,955 letters, 16 random starts per run), with the plant, six shuffles and the margin of each value. The paths in the scripts are those of its working folder.

## Controls and reruns (`solver/`)
- **Positive control** (`solve_plant.txt`, `python3 solve.py plant`): a 364-letter German text from the corpus, held out of the model and enciphered with homophones for e and n. Recovered at 99.2% of letters. Rerun while packaging: the same 0.992.
- **Real copy** (`solve_real.txt`, 16 random starts): the best key, reached by several starts, reads German throughout, at -2.455 a sign.
- **Reader E's blind copy before settling** (`solve_E_unsettled16.txt`, frozen solver, 16 starts): the same key and the same German, at -2.405 a sign.
  - All 22 sign names the two copies share get the same value.
  - Reader E's one-off shapes 7c and y, which settling merged into 7 and x, get stray values ("tuerden", "mach").
  - So the reading depends neither on the first reader's copy nor on the settling.
- **Negative controls**: the same signs shuffled, seeds 1-5 (`python3 solve.py shuffle <copy> <seed>`).
  - 8 starts each (`solve_shuf1-5.txt`): -4.66 to -4.83 a sign, no German.
  - 16 starts each (`solve_shuf1-5_16.txt`): best -4.659 to -4.834, no German.
- **Statistical test** (`../validation.tsv`, `docs/_validate.py`): pass; figures in NOTES.md.

## How far the text fixes the key
- From the checker's margins (`second_check/control_out.txt`: loss when one value is changed and all others held):
  - 9 = f (2 places, Franckreich and furgang) is the weakest. b in its place costs 5.3 units, so it rests on the sense of the two words.
  - Next: pi = p (2 places, Printzen and Hispanien; 15.0) and 8 = b (5 places; 20.3).
  - All other signs cost 23 or more.
- Every place of every sign gives a known word. A key or decipherment of the time would still be the stronger proof.
- The short lambda and the wedge (both s) may be one shape: the first reader and the checker each copied them as one.
