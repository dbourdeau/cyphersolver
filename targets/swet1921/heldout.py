"""Reproduce the two sealed comparisons, using aggregate counts and fixed masks."""

import gzip
import json
from collections import defaultdict

import numpy as np
from replay import HELD, KEY, ROOT, decode, read

DRAWS = 1999
ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
K = KEY | {"??": "?"}
KEEP = json.loads(read("novel.json"))


def lm():
    # Consecutive unsmoothed histograms, orders 1..4, in base-30 order.
    raw = np.frombuffer(gzip.decompress((ROOT / "dvp.u32.gz").read_bytes()), dtype="<u4")
    h = raw[:30].astype(np.int64)
    start = 30
    p = (h + 50 / 30) / (h.sum() + 50)
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw[start : start + 30**j].astype(np.int64)
        assert h.sum() == old.sum() - 1
        start += len(h)
        p = (h + weight * np.tile(p, 30)) / np.repeat(old + weight, 30)
    assert start == len(raw)
    return np.log(p)


def sample(n):
    t = list(decode(n))
    return t[165:235] if n == "627" else t


def phases(n):
    return [int(x.split(".")[1]) - 1 for r in sample(n) for x in r[:2]]


def values(a):
    return np.array([int(x) if x.isdigit() else 100 for x in a])


def code():
    z = np.full((101, 2), -2, np.int32)
    for x, v in K.items():
        if x == "??":
            continue
        for j, c in enumerate(v):
            z[int(x), j] = ABC.index(c) if c in ABC else -1
    z[100, 0] = -1
    return z


def windows(txt, p, keep):
    # Expand the dinomes before scoring, blocking even one uncertain position.
    # keep is on the original sign axis and is shared across all trials.
    n, m, _ = txt.shape
    good = np.all((txt[:, :, 1] != -2) == (txt[0:1, :, 1] != -2))
    assert good
    u = txt.copy()
    u[:, ~keep, 0] = -1
    u[:, (~keep) & (txt[0, :, 1] != -2), 1] = -1
    a = u.reshape(n, 2 * m)
    a = a[:, a[0] != -2]
    v = a[:, :-3].copy()
    ok = v >= 0
    for j in (1, 2, 3):
        t = a[:, j : j + v.shape[1]]
        ok &= t >= 0
        v = v * 30 + t
    assert np.all(ok == ok[0])
    if not ok[0].any():
        return 0, None
    return ok[0].sum().item(), p[v[:, ok[0]]].mean(1)


def shuf(n, a, rng):
    # Preserve both raw printed digit phases and token length, conditioning on exact
    # doubles. Rejection in consecutive blocks with locked endpoints.
    z = values(a)
    addr = phases(n)
    blocks = []
    for start in range(0, len(z), 100):
        w = z[start : start + 100]
        bins = defaultdict(list)
        for edge in range(1, len(w) - 1):
            j = start + edge
            x = a[j]
            if x in (a[j - 1], a[j + 1]) or not K[x].isalpha():
                continue
            bins[addr[2 * j] % 5, addr[2 * j + 1] % 5, len(K[x])].append(edge)
        groups = [ix for ix in bins.values() if len(ix) > 1]
        out = []
        left = DRAWS
        for _ in range(2000):
            v = np.tile(w, (min(1200, max(32, left * 3)), 1))
            for ix in groups:
                v[:, ix] = rng.permuted(v[:, ix], axis=1)
            s = v[np.all((v[:, 1:] == v[:, :-1]) == (w[1:] == w[:-1]), axis=1)][:left]
            if len(s):
                out.append(s)
                left -= len(s)
            if not left:
                break
        assert not left
        blocks.append(np.concatenate(out))
    return np.concatenate(blocks, axis=1)


def redeal(z, rng):
    # Leave digit sequence, signatures of repetition, punctuation and lengths unchanged.
    u = np.tile(np.arange(101), (DRAWS, 1))
    for L in (1, 2):
        ix = [int(x) for x, y in K.items() if y.isalpha() and len(y) == L and int(x) in z]
        u[:, ix] = rng.permuted(u[:, ix], axis=1)
    return u[:, z]


def measure(t, p):
    results = {}
    rng = np.random.default_rng(627121921)
    table = code()
    for n, a in t.items():
        z = values(a)
        variants = [shuf(n, a, rng), redeal(z, rng)]
        res = {
            "pairs": len(a),
            "known": sum(K[x] != "?" for x in a),
            "literal": "".join(K[x] for x in a),
        }
        for tag, keep in [
            ("all", np.ones(len(a), bool)),
            ("novel", np.array([x == "1" for x in KEEP[n]])),
        ]:
            k, s = windows(table[z][None, :, :], p, keep)
            if k == 0:
                res[tag] = None
                continue
            d = {"windows": k, "score": round(s.item(), 6)}
            for b, txt in zip(("shuffle", "redeal"), variants):
                q, v = windows(table[txt], p, keep)
                assert k == q
                d[b] = {
                    "draws": len(v),
                    "ge": int((v >= s[0] - 1e-10).sum()),
                    "mean": round(v.mean().item(), 6),
                    "max": round(v.max().item(), 6),
                    "changed": round(float((txt != z).sum(1).mean()), 2),
                }
            res[tag] = d
        results[n] = res
    return results


if __name__ == "__main__":
    data = {
        n: [p if p.isdigit() else "??" for _, _, p, _ in sample(n)] for n in ("627", "638", "305")
    }
    result = measure(data, lm())
    for n, row in result.items():
        assert row == HELD[n], (n, row)
        print(n, "both comparisons and both masks match")
