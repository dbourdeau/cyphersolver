# Test

Written and hashed on this machine only, not posted anywhere beforehand. Times are 24 December 2026, Paris.

## Plan, fixed before any calculation by program
Written after pp. 10-11 had been seen (cipher and the pencilled PALA) and no other page had been opened in this work. The library's catalogue note on the item, which mentions what Caraveo reported, had been read. While identifying the rule, the first four groups were worked out by head ("OPER").

1. Rule: the one published for ANGE and LINA; key PALA; the key starts again at P with each run. No fitted parameter.
2. Two independent copies of the figures, the second by another model instance that saw neither the first nor the rule.
3. One scoring of the whole text: Spanish letter trigrams, against 200 random four-letter keys (seed 2412). PALA must beat all of them.
4. If a decipherment of the time is found after the copy is frozen: letter agreement at least 0.85 and at least the best random key + 0.30. Its text is copied by a reader who sees neither the figures nor the output.

SHA-256 of the plan (French original): `a47fbff213a1b9c6eedef605853e9adcb3a88fc1e6818860d11bec94537aa5d4`. Frozen figures: `30c19d605b904181fa4582af287b049f18e7988c45a944741b6ef4b42d744599`.

## Results
| Test | PALA | Best of 200 random keys |
|---|---|---|
| Trigram score (step 3) | -8.095 | -13.363 |
| Letter agreement with p. 12 (step 4) | 0.954 (123 of 129) | 0.519 |

Both pass. The trigram counts came from a Spanish corpus kept outside the repository (with the *Quijote* file of `targets/esp318`), so only step 4 replays here: [check_clear.py](check_clear.py).

## Copies
- Figures: 130 groups, no difference between the two copies.
- Decipherment on p. 12: two copies, no difference in wording. The second reader also copied p. 14.
- All copies are by AI models of one family. No person has checked them.
