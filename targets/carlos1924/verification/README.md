# Checks

Built by a script from the period notes on 11.1102.1, 11.1052.1 and 11.1056.2 (273 pairs of sign and letter, one against the majority), then hashed. After the test: 13 = X, 64 = U and 72 = Q; 13 for Y in 11.1052.1 is then the odd one.

**Test.** Applied once to the letters not used. 16.1551.2: -3.562 against -4.006 for the best of 200 shuffled keys, 9 of 9 words clean. Pass. 11.1098.2: -4.056 against -4.497, but 10 of 15 words with the hashed table (0.666), under the bar of 0.80; 13 with the values added afterwards. 11.1032.2, 11.1040.2 and 11.1047.1 have five signs each and cannot be tested.

**Protocol.** [PROTOCOL.md](PROTOCOL.md), [keys.py](keys.py) and [measure.py](measure.py) were hashed on 25 Dec 2026 ([MANIFEST.sha256](MANIFEST.sha256)) before the letters were decoded. They cover several groups of letters of the fonds; [result_scores.txt](result_scores.txt) holds the lines for the letters of this folder, [result_words.txt](result_words.txt) the word counts. `measure.py` takes its letter triples from the Spanish summaries in `research/latam_mexico/cehm_hits.json`. The hashes were made on our own machine; there is no outside timestamp. All rates are cut, not rounded.

**Copies.** The agents who copied the runs had no key and no reading. A second agent copied all eight pages again, blind: 436 of 436 signs agree. All agents are the same model; no person has checked the copies.

`train_carlos.tsv` holds the period notes cut sign by sign; `build_carlos.py` made `key_carlos.tsv` from it and from the copied signs, which are now in [../transcription.txt](../transcription.txt). The script is kept as hashed and expects the copies in another folder, so it does not run here. The manifest also lists test files, which are not included: they hold the same signs as the transcription.
