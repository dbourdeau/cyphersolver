# Babbi figure cipher: frozen protocol (written 28 Nov 2026 about 13:25 EST, before any decoding of 444 c. 127)

Written by Claude Opus 5.5 (AI agent). No person has checked it.

Build material: 445 c. 368r (figures) against its decipherment slip 445 c. 367r. Cipher text: helper C's settled transcription `transcripts/S_445_368.txt` (from blind transcriptions by helpers A and B). Plain text: my reading of c. 367r. Hand alignment: `babbi/align_445_368.txt`. Table: majority vote per symbol, `scripts/babbi_build.py` -> `babbi/table_frozen.json` (21 letter values, 3 word values: 92 = che, 5y = di, 66 = questo).

System as built: a dotted figure is a one-figure symbol (vowels and some consonants); undotted figures pair into two-figure symbols (10 c, 12 g, 13 h, 14 l, 15 m, 16 n, 17 p, 19 r ...). Labels y and u are helper C's names for two written shapes not settled as digits.

Decoding (`scripts/babbi_lib.py`, decode_items): deterministic dynamic programme over the settled figures, no language model; a dotted figure is one symbol, undotted figures pair (or stand alone at a penalty); unknown symbols decode to '?'.

Held-out test, run once: decode `transcripts/S_444_127.txt` with the frozen table (`scripts/babbi_test.py`).
- Score W: share of decoded letters that fall inside Italian words, found by a maximal-cover segmentation against the upstream lexicon `lang/lexicons/it.json.gz` (words of 3+ letters with count >= 5, 2-letter words with count >= 200; j->i, v->u). '?' is never inside a word.
- Controls: the same score for 1,000 tables made by shuffling the frozen table's values among its symbols (seed 20261128).
- Pass rule: W >= 0.70 and W above the maximum of the 1,000 controls. Both are needed.
- Secondary, reported but not part of the rule: character similarity (difflib ratio) between the decode and my reading of slip 444 c. 126r (`babbi/slip_444_126_reading.txt`, written before the test), against the same 1,000 controls.
- Strict word count for the later readings of 402 A c. 675 and 445 c. 386: a word with any letter I supply or change against the key's decode is a hole; I report words read straight from the key and holes separately.

If the test fails, the bare pages are still decoded with the frozen table for the record, but no reading is claimed.
