# work/: how the key was found and tested

14 December 2026
- The first plan and its runs are with the two messages it was written for: `../../oxfords1921/work/PLAN.md` (frozen, DigiCert stamp), `run_keyword_O4.txt` (PALSTER first, fragments), `run_kcontrols_O4.txt` (20 shuffles).
- `dec14_round4/`, `dec14_round5/`: two more frozen rounds on this message (`FREEZE*.sha256`, DigiCert stamps), filed as misses at "about 70% of letters in words" against an 80% mark; best square PAKSTER. The scripts are kept as frozen. To rerun them, put `quadgrams.json` beside them; round 4's refinement also needs `quad.bin` and `pfsa_refine.c` compiled, and the plant tests need the plain texts of nenagh1921, not copied here.

22 December 2026
- `run_brigtipp_family.txt`: the round-5 squares (3,459,914; `dec14_round5/fam.py`) on the message with one letter lost after BWNG, and 200 shuffles through the same search (`srch.c`, mode p). `run_brigtipp_allwords_*.txt`: every keyword square of the 261,640-word list, as typed and with the lost letter, 200 shuffles each.
- `bt.py`: keyword tries for the true keyword (top 40 in `tries_words_top40.tsv` and `tries_phrases_top40.tsv`; the script rebuilds the full lists) and `show` for the places of the lost letter (`run_pakster_variants.txt`). `lost_letter_scan.py` / `run_lost_letter_scan.txt`: every letter at every place in BWNG.
- `halves.py` / `run_halves.txt`: the held-out part.
- `blind_sheet.txt`, `blind_sheet_key.tsv`, `blind_reader.md`: the blind reading check (this message is item 3). The same sheet served elphin1921 and mullinahone1921.

To rerun the searches: `wordlist.py` makes the word list (with `gaz_memory.txt`; its header says how to rebuild the one input that is not here), `build_squares.py` makes `quad.bin` and `keys_pf.tsv` from it and from an English 4-gram table, `quadgrams.json`, 3.2 MB, not committed (the table of nenagh1921 and aerial1921). `lost_letter_scan.py` and the decode (`../playfair.py`) need neither.
