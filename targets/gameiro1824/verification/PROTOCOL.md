# Held-out protocol, brazil1825 (DB catalogue 4298, 4316, 4296, 4297). Written 9 Dec 2026 before any measurement.

Training: 4298 only (no. 8, London, 2 Nov 1824), whose cipher carries a pencil letter-by-letter decipherment (unknown hand, date unknown). A group gives a sign value only where the two independent readings of the pencil (T1, blind T2) agree on a letter. Ties give no value. Script: build_key.py -> key_K0.json (all 16 lines), key_p3.json (lines 1-9, manuscript p. 3).

Test 1 (truth = pencil): key_p3 decodes 4298 lines 10-16 (manuscript p. 4); compare with the agreed pencil letters. Pass: accuracy >= 0.85 on covered groups, coverage >= 0.70, accuracy above the 99th percentile of 1000 keys with key_p3's values shuffled among its signs.

Test 2 (no truth; the three letters have no decipherment): key_K0 decodes the pooled cipher of 4316, 4296 and 4297 (settled transcription in settled.py). Signs with no value are dropped as nulls and counted. Coverage A = share of groups with a value. Word share B = share of decoded letters covered by lexicon words of 4+ letters in the best segmentation (lexicon.py: modern Portuguese 50k lists, mechanically normalised; nothing from the targets). Pass: A >= 0.85, B >= 0.70, B above the 99th percentile of 1000 keys with key_K0's values shuffled among its signs. Per-letter figures are reported but not judged (4316 and 4297 are short).

Disclosure: while classifying the system, the first transcriber decoded 4316 by eye and glanced at the other two before this freeze. The key is built by script from 4298 data only, so this does not enter the key; the transcription of the three letters was settled against the blind second reading before the freeze. measure.py is run once; a miss is reported as a miss.
