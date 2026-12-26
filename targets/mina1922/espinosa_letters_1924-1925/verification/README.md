# Checks

**Test.** The published key, hashed, then applied once to each letter against 200 shuffled keys. All four score above every control: 11.1034.1 -3.397 against -4.507, 11.1059.2 -3.232 against -3.981, 11.1066.2 -4.119 against -4.252, 11.1098.1 -3.342 against -4.604. The bar also asks for 0.80 clean words: 11.1034.1 (19 of 21) and 11.1059.2 (24 of 24) pass; 11.1066.2 (6 of 11) and 11.1098.1 (15 of 19, 0.789) do not.

**Protocol.** [PROTOCOL.md](PROTOCOL.md), [keys.py](keys.py) and [measure.py](measure.py) were hashed on 25 Dec 2026 ([MANIFEST.sha256](MANIFEST.sha256)) before the letters were decoded. They cover several groups of letters of the fonds; [result_scores.txt](result_scores.txt) holds the lines for the letters of this folder, [result_words.txt](result_words.txt) the word counts. `measure.py` takes its letter triples from the Spanish summaries in `research/latam_mexico/cehm_hits.json`. The hashes were made on our own machine; there is no outside timestamp. All rates are cut, not rounded.

**Copies.** The agents who copied the runs had no key and no reading. A second agent copied 20 runs again, blind, among them the runs with holes: the same signs (WW in 11.1034.1, p1.10, is one sign struck twice or two). All agents are the same model; no person has checked the copies.
