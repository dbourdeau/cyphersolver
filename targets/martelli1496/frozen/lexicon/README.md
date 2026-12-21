# Frozen lexicon of the held-out measurement (21 Dec 2026)

`lexicon_20620.txt` holds the 20,620 normalised words used by `../scripts/measure2.py` on 21 Dec 2026, one per line, sorted.
They were built by `lexmeasure.build_lexicon()` from `lang/lexicons/it.json.gz` (frequency 20 or more) and a glob over other
folders of `targets/`. That glob follows the repository, so the lexicon, and therefore the score, would drift if those files changed.
The file removes the dependency without touching the measurement: `measure2.py`, `lexmeasure.py` and the key are unchanged.

- SHA-256 of the file and of the replay script: in `../SHA256SUMS`. Lexicon hash as printed by the measurement (SHA-256 of the sorted words joined by newlines, no final newline): prefix `c24b3739`.
- `python3 -I ../scripts/replay_frozen_lexicon.py` recomputes S_H, the 200 witnesses and S_T with this file (no glob) and compares
  the lexicon hash. Expected: S_H 0.6463, best witness 0.3224, gate S_T 0.5577.
- `python3 -I ../scripts/replay_frozen_lexicon.py --compare-live` also rebuilds the lexicon from the current repository and says whether it still equals the frozen one.
