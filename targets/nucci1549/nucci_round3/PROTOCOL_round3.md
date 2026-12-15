# Nucci figure cipher, round 3: frozen protocol (written 28 Nov 2026 about 16:24 EST, before any decoding of 395 c. 130v)

Written by Claude Opus 5.5 (AI agent). No person has checked it.

Pages and decipherments found (by eye on the images, and one peek):
- 395 c. 130r (30 figure lines) and c. 130v (11 figure lines at the top, then clear text) are deciphered on c. 131r (27 lines; c. 131v is blank, show-through only). My full reading: slip_395_131r_reading_full.txt.
- 413 c. 625r has no figures of its own (the marks at its top are show-through of 625v; both helpers saw this).
- 413 cc. 626r-627v are figure pages in a DIFFERENT system: figure 1 is 23% and 2 is 15% of all figures (on 395 c. 130 they are 12% and 6%), and a peek decode of 626r line 1 with the round-2 table gave nonsense (peek_626r_L01.txt, 16:20 EST). 413 c. 628r-v is a clear "Summario d'una lettera di m. Julio Alvarotto Ambasciatore del Duca di Ferrara appresso al re di Francia" in a secretary's hand; it may be the decipherment of 626-627, but that is a separate cipher and is not used here.
- 413 c. 624 could not be fetched (image server timed out 14:43-15:44 EST); not used.

Transcriptions: helpers A and B (Claude Opus) blind, helper C (Claude Opus) settled: transcripts/S_395_130r_rest.txt, S_395_130v.txt, S_413_626r/626v/627r/627v.txt. S_395_130r_full.txt joins round-2 lines 1-10 and round-3 lines 11-30 unchanged.

Extension (build), scripts/r3_build.py then scripts/r3_table.py -> table_r3_frozen.json:
- pairs: 394 A c. 1150r / 1151r and c. 1152r / 1153r (round 2), plus 395 c. 130r all 30 lines / 131r units 0-1016 (lines 1-19 to "ci uole"). The split was set by scripts/r3_split.py (round-2 table decode of 130r, local alignment).
- not used: 395 c. 130v, 131r units 1017 to the end, and 413 c. 625v (the target).
- method as round 2 (hard EM, majority vote, at least 2 votes) for undotted symbols; dot-above symbols only by hand-settled word signs, from the build alignment (r3_build_alignment.txt, r3_dotsigns.txt): 4^ che, 6^ title, "4^ 5" per (14 of 16 build cases). All other dotted symbols unknown. Round 2's 7^ = o is dropped.

Held-out test, run once: scripts/r3_test.py on S_395_130v.
- Reference: 131r units 1017 to the end ("...re tornare mai piu ... franzesi che qui si trouano"), from my reading written before any decoding of 130v. (Honesty note: while checking the split I saw that 130v begins with figures that would read "torna" under the round-2 table; I decoded nothing else of 130v.)
- Score S: matched letters / decoded letters along an edit-distance alignment with free end gaps on the reference side ('?' never matches), as in round 2.
- Controls: 1,000 tables made by shuffling the frozen table's values among its symbols (seed 20261128), the "4^ 5" rule kept.
- Pass rule, fixed in advance: S >= 0.70 and S above the maximum of the 1,000 controls. Both needed. Also reported, not in the rule: the round-2 table's S on the same page.

After the test, whatever its result, 413 c. 625v is decoded with table_r3_frozen.json (scripts/r3_decode.py) and re-read. Strict counts: a word with any supplied or changed letter is a hole; every departure from the key is marked [ ]. If the test fails, no new reading is claimed.
