#!/usr/bin/env python3
"""Independent permutation control for ledon1925 over its 18 (block, unit) classes."""
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "docs"))
sys.path.insert(0, str(HERE))
import _validate as val
import decode


def to_bu(t: str) -> str:
    return f"B{(int(t[0]) - 1) // 3 + 1}_{t[1]}"


def main():
    sc = val.Scorer("es-modern")
    k = decode.load_key()
    toks = decode.units()
    bu_stream = [to_bu(t) for t in toks]
    pt_stream = "".join(k[t] for t in toks)
    bu_key = {}
    for b, c in zip(bu_stream, pt_stream):
        assert bu_key.get(b, c) == c, f"Block-unit collision on {b}"
        bu_key[b] = c
    real = sc.per_char([sc.enc(pt_stream)])[0]
    rng = random.Random(42)
    types = sorted(bu_key.keys())
    vals = [bu_key[t] for t in types]
    nulls = []
    for _ in range(1000):
        v = vals[:]
        rng.shuffle(v)
        km = dict(zip(types, v))
        nulls.append(sc.per_char([sc.enc("".join(km[t] for t in bu_stream))])[0])
    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (real - mean) / sd
    beats = sum(real > x for x in nulls)
    print(f"ledon1925 3-block permutation test (18 classes, 59 tokens, n=1000):")
    print(f"  real={real:.3f}, null mean={mean:.3f}, sd={sd:.3f}, max={max(nulls):.3f}, z={z:.2f}, beats={beats}/1000")
    assert beats == 1000 and z > 5.0


if __name__ == "__main__":
    main()
