# Planted tests (run 26 Dec 2026, before the real decoding)
Synthetic key `plant_key.json` (24 sign codes in the transcribers' notation), random RAE headwords, sorted.
| test | words | noise | solver | result |
|---|---|---|---|---|
| clerk-key style: 8 signs open, rest fixed | 180 | none | solve.py climb | 8 of 8 open signs right; 180/180 words |
| same | 60 | 10% of signs replaced at random | solve.py climb | 7 of 8 (p missed); 23/60 words |
| cipher alone: all signs open | 180 | none | openfast.py (one-to-one key, annealing on letter trigrams) | 23 of 23 signs right; 180/180 words |
| same | 60 | 10% | openfast.py | 16 of 24 signs right (all common ones); 15/60 words |
First naive open climb (many-to-one allowed) failed (22/180): replaced by openfast.py. Kept as a failure.
