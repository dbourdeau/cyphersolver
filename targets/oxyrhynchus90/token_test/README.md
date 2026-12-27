# Token test, 27 Dec 2026

Scripts behind the 27 Dec 2026 section of `../NOTES.md`. They run in one working folder, in this order:

1. `extract.py <idp.data>/DDbDP corpus.jsonl` - texts of the Duke Databank (github.com/papyri/idp.data, CC BY 3.0,
   checked out 27 Dec 2026) as written and as standardised, plus the editors' original/standard spelling pairs.
   The corpus is not committed.
2. `build.py` - word and word-pair counts from the standardised text, spelling-change rates from the pairs. One text
   in 50 is held out.
3. `openings.py` - every place in the corpus where the letters of an opening occur, matched by sound across word
   breaks. Output: `openings.txt`.
4. `controls.py` - the decoder (`dec.py`) on the two lines, on 100 shuffles of each, and on 60 held-out papyrus
   passages with at least two non-standard spellings and the first two letters hidden. Output: `controls.txt`.
5. `stability.py` - the best parse of each line under three spelling-cost settings and three gap lengths.
6. `build_loo.py`, then `leave_out.py` - the test that counts for the opening. The texts holding the token formula
   (SB V 7574, SB V 8005, P.Cair.Zen. II 59192, P.Euphrates 17, P.Petaus 28) are left out of training, and the best
   parse is listed for each possible first word. Output: `leave_out.txt`. Steps 4 and 5 trained on SB V 7574, so
   their preference for the formula is not independent evidence.
7. `corrected.py` - the leave-out decoder on the letters Litinas reads (ZPE 227, 2023), added after the article was
   seen. Output: `corrected.txt`.
