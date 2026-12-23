# work/: how the key was found and tested

- 14 December 2026: the plan is `../../oxfords1921/work/PLAN.md` (frozen, DigiCert stamp; this message is W2a and W2b there). It was never run on this message. `transcription_w2_2026-12-14.txt`: the message as first transcribed.
- 22 December 2026: `w2_decode.py`: the decode with any keyword and the gap variants. `run_w2_part2_allwords.txt`: the first-stage search on the second part (`srch.c`, mode p), 200 shuffles.
- `w2_twostage.py` (with `pf.py`): the two-stage search; `run_w2_target.txt`, and `run_w2_nulls_seeds*.txt` (400 shuffles). It names a square by one of the strings that give it, so a rerun may print another spelling of the same square (YAPOYCK, YAPOOCK); scores and decodes do not change. `plan_addendum_2026-12-22.md`: written after the decode was seen, before the controls.
- `w2_kw.py`, `tries_words_top40.tsv`, `tries_phrases_top40.tsv`: keyword tries. `w2_swaps.py` / `run_w2_swaps.txt`: no single exchange of two cells improves the square.
- `halves.py` / `run_halves.txt`: the held-out part.
- `blind_sheet.txt`, `blind_sheet_key.tsv`, `blind_reader.md`: the blind reading check (this message is item 7). The same sheet served elphin1921 and cahir1921.

To rerun the searches: `wordlist.py` makes the word list (with `gaz_memory.txt`; its header says how to rebuild the one input that is not here), `build_squares.py` makes `quad.bin` and `keys_pf.tsv` from it and from an English 4-gram table, `quadgrams.json`, 3.2 MB, not committed (the table of nenagh1921 and aerial1921). `w2_decode.py` and the decode (`../playfair.py`) need neither.
