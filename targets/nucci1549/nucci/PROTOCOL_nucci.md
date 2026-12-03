# Nucci figure cipher: frozen protocol (written 28 Nov 2026 about 14:35 EST, before any decoding of 395 c. 130r)

Written by Claude Opus 5.5 (AI agent). No person has checked it.

Transcriptions: helpers A and B (Claude Opus) transcribed four cipher pages blind (they never saw a decipherment); helper C (Claude Opus) settled their differences on the images: `transcripts/S_394A_1150r.txt`, `S_394A_1152r.txt`, `S_395_130r.txt` (figure lines 1-10 only), `S_413_625v.txt`.

Build material: two pairs, 394 A c. 1150r against its filed decipherment c. 1151r, and c. 1152r against c. 1153r. Plain text: my readings `slip_394A_1151r_reading.txt` and `slip_394A_1153r_reading.txt`.

System as found while building: a figure 1, 3 or 8 opens a two-figure symbol (consonants: 13 d, 15 f, 18 c, 30 p, 31 t, 33 q, 35 r, 38 s, 80 n, 81 g, 85 l, 88 m, ...); any other figure stands alone (vowels: 4 a, 9 e, 6 i, 7 o, 2 u); a dot above makes a word sign (4^ che, 6^ the title V.S.); a lone 5 is "per". No sign for h was found (h seems to be left out). The long stroke after 4 is a writing habit, not a sign.

Table: `scripts/nucci_build.py` (hard-EM token-to-letter alignment from a five-symbol seed, then a majority vote per symbol, at least 2 votes) -> `table_frozen.json`; audit trail `build_alignment.txt`.

Held-out test, run once: `scripts/nucci_test.py` on `S_395_130r` (figure lines 1-10 of 395 c. 130r, Nucci to Cosimo I, 8 Dec 1549).
- Reference: my reading of the first 11 lines of the filed decipherment 395 c. 131r (`slip_395_131r_reading_top.txt`), written before any decoding of c. 130r.
- Score S: matched letters / decoded letters along an edit-distance alignment of the decode to the reference, with free end gaps on the reference side ('?' never matches).
- Controls: the same score for 1,000 tables made by shuffling the frozen table's values among its symbols (seed 20261128).
- Pass rule, fixed in advance: S >= 0.70 and S above the maximum of the 1,000 controls. Both are needed.

After the test, whatever its result, 413 c. 625v (figure lines) is decoded with the frozen table (`scripts/nucci_decode.py`) and read; a word with any letter I supply or change against the key is a hole, and every departure from the key is marked [ ]. If the test fails, no reading is claimed.
