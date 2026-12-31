# Ridolfi 1508, cc. 3r-4r: second pass, rebuilt

Asked for in #2922 (25 December 2026). **These are not the original files.** I no longer have `transcription_pass2.txt` (SHA-256 79ffec15...) or `eval_blind.py`. This is the frozen first pass (SHA-256 baf74986..., #3546) with the 44 changes I listed in #2922, applied by a script. The first pass is unchanged.

**This is not a new blind pass.** On 30 December I wrote in #3546 that I will not make one, and that stands. This is the pass I described on 25 December, where two signs were already known. #3371 does not need to wait for it.

No reading is claimed. `NOTES.md` and `profile.json` are not touched. The letter is still decoded, not read, from this transcription.

## Files

- `transcription_pass2_rebuilt.txt`: SHA-256 `844b20743a2caaf65f0e49beb2799af513d6b01fdf7df0350c16f30d5a403633`
- `changes_pass1_to_pass2.tsv`: the 44 changed signs (line, place in the line, old label, new label, reason)
- `rebuild_pass2.py`: makes the transcription from pass 1 and the list
- `ngram_test.py`: a new test, written on 30 December 2026
- `results.json`: all scores

## What was not blind

The two signs identified in #2922 on 24 December were known: *et* (the rectangle, 24 places) and *che* (the dotted cross, 8 of 12 places). Four more changes, where *et* stood on another sign, also follow that comment. The names of the five `[shape:...]` labels among the 44 are new, because the original spelling is not known.

When the file was rebuilt, Claude had already seen the reading in #3205 and #3371. It was not used: a script applies the list from #2922 and nothing else.

## How close it is to the original

The hash does not match, so the file is not identical. The text can only be checked in one way: my comment gave 46 consonant runs at 15.710 per 1,000 letters, which means 2,928 letters. The rebuilt text gives 2,928 letters when signs with two candidate labels are skipped. The number of runs is 48 here, not 46; the original counting rule is not known.

## Scores

**Old test, unchanged** (`test2026/decode_score_2026.py`): S = 0.579, best control 0.714. The bar is not met, as for pass 1 (0.569 against 0.712).

**New test** (`ngram_test.py`, 200 shuffled keys, values moved only among values of the same length):

| | key | control mean | z | p | z, pass 1 |
|---|---|---|---|---|---|
| 3-gram, log-prob per letter | -3.10 | -3.85 | 3.26 | 0.005 | 3.18 |
| 4-gram, log-prob per letter | -3.42 | -4.37 | 3.67 | 0.005 | 3.56 |
| consonant runs of 4 or more, per 1,000 letters | 16.39 | 26.58 | -1.17 | 0.119 | -1.27 |

- This test is not pre-registered. It was written after the results of 25 December (z 3.32 and 4.15) were known, and it uses another language model.
- With a free shuffle the key does not beat the controls (z -0.92 and -1.00), because whole words of the key then land on frequent signs. I ran that first and added the same-length control afterwards. Both are in `results.json`.
- Pass 1 gives almost the same scores, so the 44 changes make little difference.

## Run it

From `targets/ridolfi1508/transcription2026/pass2_rebuilt/`:

```
python3 rebuild_pass2.py ../transcription_cc3r-4r_2026-12-22.txt changes_pass1_to_pass2.tsv transcription_pass2_rebuilt.txt
python3 ngram_test.py transcription_pass2_rebuilt.txt ../../h3/key/KEY_UNIFIED.tsv ../../../../lang/lexicons/it.json.gz out.json
```

## Credit and licence

Mikael Hammarlind, with Claude (Anthropic), which made the rebuild, the new test and this text on 30 December 2026. Transcription and notes CC BY 4.0; code MIT. No images are included, and the images were not looked at again for the rebuild.
