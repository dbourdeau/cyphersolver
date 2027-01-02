#!/usr/bin/env python3
"""Control: the key fixed on the 25 November and 1 December telegrams, scored unchanged on the 5 December one (en-modern, order 4).

Compared with the 25 other Caesar shifts and 1,000 random alphabets. Nothing is fitted to this telegram.
"""
import importlib.util
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lang" / "lm.py").exists())
sys.path.insert(0, str(ROOT))
from lang import lm

_spec = importlib.util.spec_from_file_location("cam1876sc_add2_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)
ALPHA = "abcdefghijklmnopqrstuvwxyz"


def main():
    model = lm.load("en-modern", order=4, spaces=True)
    text = " ".join(_d.body("transcription.txt"))

    def score(table):
        return model.per_char(lm.norm(_d.decode(text, table), "modern", spaces=True))

    real = score(_d.load_key())
    caesar = [score({ALPHA[i]: ALPHA[(i - s) % 26] for i in range(26)}) for s in range(1, 26)]
    rng = random.Random(18761205)
    nulls = [score(dict(zip(ALPHA, rng.sample(ALPHA, 26)))) for _ in range(1000)]
    mean, sd = statistics.mean(nulls), statistics.pstdev(nulls)
    print(f"key fixed beforehand: {real:.4f} nats/char")
    print(f"25 Caesar shifts: max {max(caesar):.4f}, beaten {sum(real > x for x in caesar)}/25")
    print(f"1000 random alphabets: mean {mean:.4f} +/- {sd:.4f}, max {max(nulls):.4f}, z = {(real - mean) / sd:.2f}, as good or better {sum(x >= real for x in nulls)}/1000")
    assert real > max(caesar + nulls)


if __name__ == "__main__":
    main()
