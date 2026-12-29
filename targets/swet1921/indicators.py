"""Replay the order and length predictions, including the misses.

The three direct applications and the later transfer are fixed-order tests.
For the wider searches rescore the saved winners, without rerunning the optimizer.
"""

import csv
import gzip
import json
import random
import re
from collections import defaultdict

import numpy as np

from heldout import ABC
from replay import KEY, ROOT, WIRES, decode, groups, invert, read, unwrap


def rows(file):
    return csv.DictReader(read(file).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)


def order(s):
    return list(map(int, s.split()))


DIGIT = {x: str(i) for i, row in enumerate(read("decimal.txt").splitlines()) for x in row.split()}
# pool_added.tsv: orders published in other folders later. Those folders check that pool.tsv does not hold them.
BANK = {r["code"]: order(r["order"]) for f in ("pool.tsv", "pool_added.tsv") for r in rows(f)}
HELD = json.loads(read("reserve.json"))


def unpack(g):
    early = "".join(s[2] for s in g[:10])
    late = "".join(g[-3:-1])

    def label(s):
        return DIGIT.get(s[:2], "?") + DIGIT.get(s[2:4], "?") + s[4]

    a, b, c, e = map(label, (early[:5], late[5:], early[5:], late[:5]))
    code = next((v for v in (a, b, e) if v.isdigit() and v.startswith("0")), "-")
    size = next((int(v) for v in (c, b if e == code else e)
                 if v.isdigit() and 40 <= int(v) <= 998 and int(v) % 2 == 0), 0)
    return early, late, a, b, c, e, code, size


def predict():
    assert len(DIGIT) == 100
    direct = {}
    expected = list(rows("predict.tsv"))
    assert list(HELD) == [r["id"] for r in expected]
    for result in rows("length.tsv"):
        family = result["family"]
        slots, lengths = [], []
        for r in expected:
            k = r["id"]
            if HELD[k]["family"] != family:
                continue
            g = HELD[k]["groups"].split()[1:]
            early, late, a, b, c, e, code, length = unpack(g)
            x = "".join(v for v, _ in unwrap(g, {}))
            pads = range(len(x) % 2, 5, 2)
            pad = max((j for j in pads if x[len(x)-j:] == "0" * j), default=len(x) % 2)
            obs = len(x) - pad
            slots.append((b, c, e))
            lengths.append(f"{obs:03d}")
            line = (k, family, early, late, a, b, c, e, code, length, obs,
                    int(length == obs), int(lengths[-1] in slots[-1]), "yes" if code in BANK else "no")
            assert list(r.values()) == list(map(str, line)), k
            if code in BANK and 0 <= len(x) - length <= 4:
                direct[k] = (code, len(x) - length)

        def matches():
            return sum(n in s for n, s in zip(lengths, slots, strict=True))

        actual = matches()
        rng = random.Random(145067)
        draws = []
        for _ in range(9999):
            rng.shuffle(slots)
            draws.append(matches())
        values = (family, len(slots), actual, len(draws), sum(t >= actual for t in draws),
                  max(draws), sum(draws) / len(draws))
        assert list(result.values()) == list(map(str, values))
        print(f"{family}: {actual}/{len(slots)} lengths, {values[4]}/{len(draws)} permutations >= observed")
    assert direct == {"N421": ("065", 3), "N680": ("055", 4), "N347": ("053", 4)}
    return direct


def score_table():
    """Frozen combination of pair statistics and Russian letter transitions."""
    counts = np.array([int(r["train_N"]) + 1 for r in rows("key.tsv")])
    bi = np.zeros((100, 100))
    for r in rows("contacts.tsv"):
        bi[int(r["first"]), int(r["second"])] = int(r["count"])
    h = counts.reshape(10, 10)
    digits = (h.sum(0) + h.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base = np.log(p / np.outer(digits, digits).ravel())
    contact = np.log((bi + 28 * p) / (bi.sum(1, keepdims=True) + 28) / p)
    pairs = np.zeros((101, 101))
    pairs[:100, :100] = base + .66 * contact
    pairs[100, :100] = base

    raw = np.frombuffer(gzip.decompress((ROOT / "dvp.u32.gz").read_bytes()), dtype="<u4")
    h, start = raw[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw[start:start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)
    letters = [v if v.isalpha() else "" for v in KEY.values()] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array([sum(ABC.index(c) * 30**i for i, c in enumerate(reversed(s)))
                         for s in contexts])
    sizes = np.array(list(map(len, contexts)))
    gain = np.zeros((101, 101, 101))
    for i, text in enumerate(letters[:100]):
        a, size, value = prefixes, sizes, np.zeros(len(contexts))
        for c in text:
            a = a * 30 + ABC.index(c)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a[mask]])
            a, size = a % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4, 3.5).reshape(101, 101)
    return (.72 * pairs + .97 * gain).astype("<f4")


def shuffled(k, draw):
    g = HELD[k]["groups"].split()[1:]
    a = [v[:2] + v[3:] if i < 10 else v for i, v in enumerate(g)
         if i not in (len(g)-3, len(g)-2)]
    if not draw:
        return "".join(a)
    rng = random.Random(f"swet-r5/{k}/{draw}")
    classes = defaultdict(list)
    for i in range(1, len(a)-1):
        if a[i] not in (a[i-1], a[i+1]):
            classes[re.sub("[0-9]", "_", a[i])].append(i)
    b = a[:]
    for ids in classes.values():
        for _ in range(50):
            for i, j in zip(ids, rng.sample(ids, len(ids))):
                b[i] = a[j]
            if all(b[i] not in (b[i-1], b[i+1]) for i in ids):
                break
        else:
            for i in ids:
                b[i] = a[i]
    return "".join(b)


def check_scores(direct):
    table = score_table()

    def mean(signs):
        z = np.array([100, 100] + [int(x) if x.isdigit() else 100 for x in signs])
        return table[z[:-2], z[1:-1], z[2:]].mean(dtype="f8")

    def score(k, draw, perm, pad, pos=-1, delta=0):
        x = shuffled(k, draw)
        if pos >= 0:
            x = x[:pos] + "?" * max(-delta, 0) + x[pos+max(delta, 0):]
        return mean([t[2] for t in invert([(v, "") for v in x], perm, pad)])

    maxima = {(r["id"], r["test"]): list(map(float, r["maxima_by_draw"].split()))
              for r in rows("held-max.tsv")}
    for r in rows("held-bank.tsv"):
        k, test = r["id"], r["test"]
        args = BANK[r["code"]], int(r["pad"]), int(r["pos"]), int(r["remove"])
        real = score(k, 0, *args)
        assert abs(real - float(r["mean"])) < 1e-9, (k, real, r["mean"])
        draws = maxima.pop((k, test))
        assert len(draws) == int(r["draws"]) == 999
        assert abs(max(draws) - float(r["high"])) < 1e-7
        assert sum(v >= real - 1e-9 for v in draws) == int(r["ge"])
        if test == "pred":
            assert direct.pop(k) == (r["code"], args[1]) and args[2:] == (-1, 0)
            for j, v in enumerate(draws, 1):
                assert abs(score(k, j, *args) - v) < 1e-7
            print(k, "direct", round(real, 6), r["ge"] + "/999")
    assert not direct and not maxima
    later = next(rows("transfer.tsv"))
    perm = order(read("later031.txt"))
    assert "031" not in BANK and perm == WIRES["604"]["order"]
    scores = [score("N604", j, perm, 0) for j in range(1000)]
    assert abs(scores[0] - float(later["mean"])) < 1e-9
    assert abs(max(scores[1:]) - float(later["high"])) < 1e-9
    assert sum(x >= scores[0] for x in scores[1:]) == int(later["ge"]) == 0
    print("N604 later 031", round(scores[0], 6), "0/999")
    trials = defaultdict(list)
    for r in rows("held.tsv"):
        k = r["id"]
        value = score(k, int(r["control"]), order(r["order"]), int(r["pad"]))
        assert abs(value - float(r["mean"])) < 1e-9
        assert int(r["control"]) == len(trials[k])
        trials[k].append(value)
    assert set(trials) == set(HELD) and all(len(v) == 20 for v in trials.values())
    print("Reserve wide search, saved winners rescored:", len(trials) * 20)
    for n, w in WIRES.items():
        tape = list(decode(n))
        assert abs(mean([t[2] for t in tape]) - float(w["test"]["mean"])) < 1e-8, n
        if w["witness"] in HELD:
            assert groups(n) == HELD[w["witness"]]["groups"].split()
            if w["test"]["mode"] in ("fixed", "pool"):
                assert w["order"] == BANK[w["code"]]


def witness_indicators(write):
    """The original positions, before any fitted gap, for each reception."""
    from replay import project

    result = ["doc\twitness\tearly\tlate\ta\tb\tc\te\tpredicted\tlength\torder\tdigits"]
    hits = length_hits = 0

    def append(n, k, g, w):
        nonlocal hits, length_hits
        fields = unpack(g)
        size = 2 * int(w["test"]["pairs"]) if "test" in w else len(unwrap(g, w)) - w["fill"]
        hits += fields[-2] == w["code"][:3]
        length_hits += fields[-1] == size
        result.append("\t".join(map(str, (n, k, *fields, w["code"], size))))

    for n, w in WIRES.items():
        append(n, w["witness"], groups(n)[1:], w)
    append("627", "P6334", groups("627", "B")[1:],
           {"code": WIRES["627"]["B_code"], "fill": WIRES["627"]["B_fill"]})
    for k, w in json.loads(read("copies.json")).items():
        append(w["doc"], k, w["groups"].split()[1:], w)
    project("indicators.tsv", "\n".join(result) + "\n", write)
    print(f"{len(result) - 1} witnesses, {hits} order families and {length_hits} lengths matched")


if __name__ == "__main__":
    witness_indicators(False)
    check_scores(predict())
