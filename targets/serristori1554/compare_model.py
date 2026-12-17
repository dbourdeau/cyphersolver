"""Try the shared Italian model with the same key, beam and penalties as replay.py."""
from pathlib import Path
import sys
from unittest.mock import patch

import decoder
import replay

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm


def main():
    # Use the matching lower orders at the start of a run and after each gap.
    models = [lm.load("it-cinquecento", order=n, spaces=False) for n in range(1, 5)]

    def score(ctx, ch):
        model = models[len(ctx)]
        index = 0
        for letter in ctx + ch:
            index = index * model.A + model.index[letter]
        return float(model.lp[index])

    original = dict(replay.decipher())
    replay.decipher.cache_clear()
    with patch.object(decoder, "lp", score):
        trial = dict(replay.decipher())
    replay.decipher.cache_clear()
    changed = [k for k in original if decoder.text_of(original[k]) != decoder.text_of(trial[k])]
    print(f"{len(changed)}/{len(original)} literal rows differ:", *changed)
    for name, rows in (("bundled", original), ("shared", trial)):
        print(name, "193v:L13", " ".join(code for code, _ in rows["193v:L13"]))


if __name__ == "__main__":
    main()
