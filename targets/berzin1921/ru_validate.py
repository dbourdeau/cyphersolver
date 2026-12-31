#!/usr/bin/env python3
"""Whole-text Russian character 4-gram validation via Cyphersolver's docs/_validate.py.

Uses only this folder's self-contained DVP SSSR 1-4-gram histogram (dvp_ru4.u32.gz).
Run from the Cyphersolver repository root:
  python3 targets/berzin1921/ru_validate.py
  python3 targets/berzin1921/ru_validate.py --control
"""

import gzip
import json
import re
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path[:0] = [str(REPO / "docs"), str(REPO)]

import _validate as v  # noqa: E402

ABC30 = "абвгдежзиклмнопрстуфхцчшщыьэюя"
CH2I = {c: i for i, c in enumerate(ABC30)}


def normalize(s: str) -> str:
    return re.sub(
        "[^" + ABC30 + "]",
        "",
        s.lower().replace("ё", "е").replace("і", "и").replace("й", "и").replace("ъ", "ь"),
    )


class Dvp4LM:
    """Dense order-4 Russian character language model built from dvp_ru4.u32.gz."""

    def __init__(self, path: Path):
        raw = np.frombuffer(gzip.decompress(path.read_bytes()), dtype="<u4")
        h1 = raw[:30].astype(np.float64)
        p = (h1 + 50.0 / 30.0) / (h1.sum() + 50.0)
        start = 30
        h_prev = h1
        for j, weight in ((2, 50.0), (3, 25.0), (4, 12.0)):
            h = raw[start : start + 30**j].astype(np.float64)
            start += len(h)
            p = (h + weight * np.tile(p, 30)) / np.repeat(h_prev + weight, 30)
            h_prev = h
        assert start == len(raw)
        self.logp4 = np.log(p)

    def encode(self, s: str):
        return np.array([CH2I[c] for c in normalize(s)], dtype=np.int64)

    def score_idx(self, x):
        if len(x) < 4:
            return 0.0
        codes = ((x[:-3] * 30 + x[1:-2]) * 30 + x[2:-1]) * 30 + x[3:]
        return float(self.logp4[codes].sum())


MODEL = Dvp4LM(HERE / "dvp_ru4.u32.gz")


class RussianDvp(v.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == "ru-caw"
        self.model_id = model_id
        self.m = MODEL

    def enc(self, value):
        return self.m.encode(value)


def main():
    v.Scorer = RussianDvp
    is_ctrl = "--control" in sys.argv
    result = v.validate(HERE.name, pairs=HERE / "validation.tsv", seed=1, control=is_ctrl)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if is_ctrl and result.get("verdict") == "pass":
        sys.exit(1)


if __name__ == "__main__":
    main()
