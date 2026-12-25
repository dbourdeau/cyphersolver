# Second test: key v2 + dot rule on ff. 311r-312r: FAILED its 95% mark
Frozen 21 Dec 2026 16:35 EST (FROZEN_SHA256_v2.txt); gloss read afterwards (trans/gloss_311.txt); scored by scripts/heldout2.py.
615 of 664 signs = 92.6% (pass mark 95%). Shuffled keys (1,000): mean 14.9%, best 27.1%. (The plan's per-line alignment by longest common subsequence is generous to any key, hence the higher null.)
No letter value of the key was wrong. The misses are:
- the decoder's joining rule: 18 (q) formed where the writing means ..1 8 (sa); 31' 38 not split as 31 13 8 (dalla); 31' 0 17' not read as 31 101 17;
- double letters written once in cipher and doubled by the glossator (effetti, ottenesse);
- the helper's word spacing (32 5 read as 3 25; 1 39 as 139; 46 as 4 6; 86 as 8 6);
- values new to us: 105 = Italia, 148 written "14 8" = Toscana.
Consequence: the joining rule was rewritten (key v3 / decode3.py) and tested on a third letter.
