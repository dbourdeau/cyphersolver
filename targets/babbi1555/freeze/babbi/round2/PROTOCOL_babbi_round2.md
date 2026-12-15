# Babbi figure cipher, round 2: frozen protocol (written 28 Nov 2026 about 14:45 EST, before any decoding of 444 c. 113)

Written by Claude Opus 5.5 (AI agent). No person has checked it.

Why a round 2: in round 1 the main score (share of letters in Italian words) hardly separated the real table from shuffled ones (0.938 against 0.923). The convincing number was the similarity to the clear slip, which was not in the rule. Round 2 puts slip similarity in the rule.

Build: round-1 votes (445 c. 368 against slip c. 367, `../align_445_368.txt`) plus votes from aligning the settled 444 c. 127 to my reading of slip 444 c. 126 (`b2_build.py`, audit trail `align_444_127.txt`). The 127 page is segmented with the round-1 table; keys are aligned to slip units (letters, and the words che, di, questo, per, non as units) by the token-to-letter dynamic programme of `nucci/scripts/nucci_em.py`, hard EM, 6 rounds. Majority vote per key; a key new in round 2 needs 2 votes. Result `table_round2.json`: 28 keys; the only change from round 1 is a new key 67 = u. The 127 alignment also suggests that a dotted 2 sometimes stands for "per" and a dotted 8 (with 4) for "non"; these are NOT in the table, because the decoder maps one key to one value and the round-1 votes outweigh them.

Held-out test, run once: `b2_test.py` on the settled figure lines of 444 c. 113 (`../../transcripts/S_444_113.txt`).
- Reference: my reading of the small interlinear words of 444 c. 113 (`slip_444_113_interlinear_reading.txt`), written before any decoding of the 113 figures. The interlinear gloss covers only some words, so a perfect decode would still score below 1.
- Score S: matched letters / decoded letters, edit-distance alignment with free end gaps on the reference side; '?' never matches.
- Controls: 1,000 tables made by shuffling the round-2 table's values among its keys (seed 20261128).
- Pass rule, fixed in advance: S >= 0.50 and S above the maximum of the 1,000 controls. Both are needed.
- Secondary, reported but not part of the rule: share of decoded letters inside words of four letters or more from the fixed upstream Italian list (counts >= 5), against the same controls.

After the test, whatever its result, 445 c. 386 and 402 A c. 675 are decoded with the round-2 table and re-read with a strict word count (a word with any supplied or changed letter is a hole) and every departure from the key marked [ ]. If the test fails, no reading is claimed.
