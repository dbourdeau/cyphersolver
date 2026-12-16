"""DVP VI only. Use --reserve for the masked wire tests or --control for a fake key."""
import gzip
import hashlib
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

import replay as r

sys.path.insert(0, str(r.ROOT.parents[1] / "docs"))
import _validate as v
from lang import lm

ALPH = "абвгдежзиклмнопрстуфхцчшщыьэюя."
BASE = len(ALPH)
COUNTS = r.ROOT / "vi.u32.gz"


def build(path):
    """Hash of the input text extraction, not of the PDF. Store counts only."""
    b = path.read_bytes().replace(b"\r", b"")
    assert hashlib.sha256(b).hexdigest() == "51fcdd6471bc465b2349240881814dc255f74ad8f780cead972f998fc9c3f5fc"
    s = b.decode("utf-8").lower().replace("-\n", "").replace("\u00ad", "")
    s = s.replace("ё", "е").replace("й", "и").replace("ъ", "ь").replace("№", "нр")
    for i, word in enumerate("нуль один два три четыре пять шесть семь восемь девять".split()):
        s = s.replace(str(i), word)
    s = re.sub("[^а-я.]", "", re.sub("[.!?]+", ".", s))
    assert len(s) == 1407167
    x = np.fromiter(map(ALPH.index, s), dtype=np.int32)
    ix = ((x[:-3]*BASE + x[1:-2])*BASE + x[2:-1])*BASE + x[3:]
    b = np.bincount(ix, minlength=BASE**4).astype("<u4").tobytes()
    COUNTS.write_bytes(gzip.compress(b, mtime=0))


def model():
    freq = np.frombuffer(gzip.decompress(COUNTS.read_bytes()), dtype="<u4").reshape(-1, BASE)
    assert freq.sum() == 1407164
    logp = np.log((freq + .05)/(freq.sum(axis=1, keepdims=True) + .05*BASE))
    return lm.DenseLM(logp.ravel().astype(np.float32), 4, ALPH)


class Russian(v.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == "ru-dvp-vi"
        self.model_id = model_id
        self.m = model()

    def enc(self, value):
        return self.m.encode(value)


def fixed_order(doc, m):
    """Repeat the review's first 10,000 structured shuffles on the original order."""
    h = r.RESERVE[doc]
    g = r.fields(doc, collated=False)
    chunks = [a[:2]+a[3:] for a in g[1:11]] + g[11:-3] + g[-1:]
    route = r.positions(h["original_order"], r.WIRES[doc]["digits"])
    buckets = defaultdict(list)
    pos = 0
    for i, x in enumerate(chunks):
        if 0 < i < len(chunks)-1 and x not in (chunks[i-1], chunks[i+1]):
            buckets[pos % 2, re.sub("[0-9]", "_", x)].append(i)
        pos += len(x)
    rng = random.Random("gemini-anchar-tierA/" + doc)
    idx = {c: i for i, c in enumerate(ALPH)}
    lp = m.lp.tolist()

    def score(parts):
        s = "".join(parts)
        digits = [""] * len(route)
        for p, d in zip(route, s):
            digits[p] = d
        text = "".join(r.FROZEN.get(a+b, "?") for a, b in zip(digits[::2], digits[1::2]))
        total = count = 0
        for seg in text.split("?"):
            z = list(map(idx.get, seg))
            for a, b, c, d in zip(z, z[1:], z[2:], z[3:]):
                total += lp[((a*BASE+b)*BASE+c)*BASE+d]
                count += 1
        return total/count if count else -10.0

    real = score(chunks)
    best = -float("inf")
    ge = 0
    for _ in range(10000):
        alt = chunks.copy()
        for group in buckets.values():
            if len(group) < 2:
                continue
            for attempt in range(50):
                for i, j in zip(group, rng.sample(group, len(group))):
                    alt[i] = chunks[j]
                if all(alt[i] not in (alt[i-1], alt[i+1]) for i in group):
                    break
            else:
                for i in group:
                    alt[i] = chunks[i]
        val = score(alt)
        ge += val >= real
        best = max(best, val)
    print(f"{doc}\t{real:.5f}\t{best:.5f}\t{ge}/10000")
    assert ge == 0


if __name__ == "__main__":
    if "--build" in sys.argv:
        build(Path(sys.argv[sys.argv.index("--build")+1]))
    elif "--reserve" in sys.argv:
        m = model()
        for doc in r.RESERVE:
            fixed_order(doc, m)
    else:
        v.Scorer = Russian
        control = "--control" in sys.argv
        result = v.validate("anchar1921", seed=1, control=control)
        print(json.dumps(result, indent=2))
        if "--write" in sys.argv and not control:
            (r.ROOT / "validation.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
        if (result.get("verdict") == "pass") == control:
            sys.exit(1)
