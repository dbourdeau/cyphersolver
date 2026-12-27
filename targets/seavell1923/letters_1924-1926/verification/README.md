# Checks

**Test.** The published key, hashed, then applied once to each letter against 200 shuffled keys. Four letters are long enough (30 signs) and score above all controls: 11.1050.1 (-3.407 against -3.973), 12.1133.1 (-3.362 against -4.49), 12.1169.1 (-3.485 against -4.617), 13.1269.2 (-3.644 against -3.98). With the key as published, 8 of 9, 14 of 17, 8 of 10 and 3 of 7 words are clean, so the first three pass the bar of 0.80 and the last does not. The key of seavell1923, not validated there for lack of signs, is now validated. The other ten letters are too short.

**Protocol.** [PROTOCOL.md](PROTOCOL.md), [keys.py](keys.py) and [measure.py](measure.py) were hashed on 25 Dec 2026 ([MANIFEST.sha256](MANIFEST.sha256)) before the letters were decoded. They cover several groups of letters of the fonds; [result_scores.txt](result_scores.txt) holds the lines for the letters of this folder, [result_words.txt](result_words.txt) the word counts. `measure.py` takes its letter triples from the Spanish summaries in `research/latam_mexico/cehm_hits.json`. The hashes were made on our own machine; there is no outside timestamp. All rates are cut, not rounded.

**Copies.** The agents who copied the runs had no key and no reading. A second agent copied 35 runs again, blind, among them the runs with holes: the same signs. All agents are the same model; no person has checked the copies.
