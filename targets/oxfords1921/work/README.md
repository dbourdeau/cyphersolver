# work/: the frozen Playfair test (14 Dec 2026)

- `PLAN.md`, `transcription.txt` (all four military messages: O1, O2, O4 and the Waterford W2), `pf.py` (as frozen), `pfsa.c`, `run_pf.py` and the quadgram file were hashed in `FREEZE.sha256` at 07:22:24 UTC on 14 Dec 2026, before any decoding; DigiCert RFC 3161 timestamp in `FREEZE.tsq` / `FREEZE_digicert.tsr` (verify with OpenSSL 3).
- Not committed for size: `quadgrams.json` (3.2 MB English 4-grams; hashed) and the binary table `quad.bin` that `pfsa.c` reads (built from it by the one-liner in the lead agent's folder). `run_pf.py plants` reads `../nenagh1921/plants.txt`, copied here as `plants.txt`.
- `pf_fixed.py` is `pf.py` with the one post-freeze fix (cipher J read as I) recorded in `PLAN_ADDENDUM.md`; copy it over `pf.py` to rerun message (4). It does not affect O1 or O2.
- `run_plants.txt`: keyword search hits at 80 and 54 letters; annealing 3/3 at 80+44, 0/2 at 80, 0/2 at 54, 0/1 at 82.
- `run_keyword.txt`: K results per message variant (stops at O4, see the fix). `run_anneal.txt`: S results.
- `run_kcontrols_O1O2.txt` (and `run_kcontrols_O4.txt` for message 4): 20 shuffles each through the keyword test (`kcontrols.py`, written after the freeze to run the controls the plan states).
- `run_sacontrols_O1O2.txt`: the plan's annealing controls, 5 shuffles (best -5.434; S on the messages -5.226, margin 0.208). `run_keyword_O4.txt`: the keyword test on message (4) with the fixed pf. `build_quadbin.py` builds quad.bin for pfsa.c from quadgrams.json.
- `blind_transcription_T2.txt`, `independent_reading.txt`: the second (blind) transcription and the reading check.

## O4 and W2 (22 Dec 2026; see NOTES.md, Method 9-10)
- `o4/dec14_round4/`, `o4/dec14_round5/`: the two frozen rounds of 14 Dec 2026 on O4 (DigiCert stamps), filed as misses at "about 70% of letters in words" against an 80% mark; best square PAKSTER.
- `o4/run_brigtipp_family.txt`: the round-5 family (3,459,914 squares; `dec14_round5/fam.py`) on O4 with one letter lost after BWNG, and 200 shuffles through the same search (`../../elphin1921/work/srch.c`, mode p). `run_brigtipp_allwords_*.txt`: every keyword square of the 261,640-word list (`../../elphin1921/work/wordlist.py`), as typed and with the lost letter, 200 shuffles each.
- `o4/bt.py`: keyword tries for the true keyword (top 40 in `tries_words_top40.tsv`, `tries_phrases_top40.tsv`; the full lists are rebuilt by the script) and `show` for the lost-letter variants (`run_pakster_variants.txt`); `o4/lost_letter_scan.py` / `run_lost_letter_scan.txt`: every letter at every place in BWNG.
- `w2/transcription_w2_2026-12-14.txt`: W2 as first transcribed. `w2/w2_decode.py`: the decode with any keyword and the gap variants. `w2/run_w2_part2_allwords.txt`: the first-stage search on the second part. `w2/w2_twostage.py`: the two-stage search (reads `quad.bin` and `keys_pf.tsv`, built by `../../elphin1921/work/build.py`); `run_w2_target.txt` and `run_w2_nulls_seeds*.txt` (400 shuffles). `w2/w2_kw.py`, `tries_*_top40.tsv`: keyword tries; `w2/w2_swaps.py` / `run_w2_swaps.txt`: no single exchange of two cells improves the square. `plan_addendum_2026-12-22.md`: written after the decode was seen, before the controls.
- `blind_sheet.txt`, `blind_sheet_key.tsv`, `blind_reader.md`: the blind reading check (O4 item 3, W2 item 7, O1 item 6 as a known-right control).
- English 4-grams (`quadgrams.json`) are not committed, as above.
- `halves.py` / `run_halves.txt`: held-out parts (a test the independent cold check suggested, rerun with our own code): each square on part of its message alone, against every word square and 200,000 random squares, and the decode of the unused part.
