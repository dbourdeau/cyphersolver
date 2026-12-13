"""5771: exhaustive search of the four-row table family, held-out test, shuffle and planted controls.

The family (first shown on FAPECFT telegrams by Prabal Gupta for 1915 traffic and by impossiblebearclaw, PRs #1845 and
#1857): signs 01-26, 27-52, 53-78 and 79-99/00 each carry the alphabet A-Z in order, starting at a letter that is the
key for that row. Key space 26^4 = 456,976, searched in full. No crib, no clear word and no reading is given to the
search: it sees the 131 cipher groups, split into the four runs between clear passages.

Score: mean log10 probability per letter 4-gram of a Spanish model built from the 1918 "Libro Rojo" (Cándido Aguilar,
comp., Labor internacional de la Revolución constitucionalista de México; Internet Archive OCR text, sources.tsv),
spaces and accents removed, counted inside each cipher run (clear words break the context).

    python3 targets/calles1916/fit.py [path to the Libro Rojo text]     -> fit.json   (NumPy; one core, a few minutes)

Without a path the text is fetched from the Internet Archive into targets/calles1916/data/ (git-ignored) and its
SHA-256 is checked against sources.tsv. Seeds are fixed, so the output is the same on every run.

1. whole telegram: the best key and the runners-up;
2. held out: the search on the first two runs only (67 groups, before the clear word INFORMANME), the frozen key
   scored on the other two runs (64 groups) against 2,000 within-run shuffles, 20,000 random keys and every key;
3. key-choice control: the full search refitted on 200 telegrams made by shuffling all 131 groups across the runs;
4. band-preserving control: the full search refitted on 199 telegrams made by permuting the groups within each row
   of each run, so every position keeps its row (NumPy default_rng(19085771); runs in sheet order, rows 0-3);
5. planted control: 60 Libro Rojo passages with the telegram's run lengths, enciphered with a random key and random
   choice among the groups for each letter, 7% of groups changed in one digit; how often the search recovers the key.
"""
import csv
import hashlib
import itertools
import json
import math
import random
import re
import sys
import unicodedata
import urllib.request
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay  # noqa: E402  (the runs of the transcription, as the replay reads them)

AZ = "abcdefghijklmnopqrstuvwxyz"


def corpus_text():
    with (HERE / "sources.tsv").open(encoding="utf-8", newline="") as f:
        src = next(r for r in csv.DictReader(f, delimiter="\t") if r["name"] == "libro_rojo_ia.txt")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / src["name"]
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        req = urllib.request.Request(src["url"], headers={"User-Agent": "Mozilla/5.0 (cyphersolver replay)"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != src["sha256"]:
        raise SystemExit(f"{path}: SHA-256 differs from sources.tsv")
    return raw.decode("utf-8", errors="replace")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


corpus = norm(corpus_text())
ci = np.frombuffer(corpus.encode(), dtype=np.uint8) - 97
idx = ((ci[:-3].astype(np.int64) * 26 + ci[1:-2]) * 26 + ci[2:-1]) * 26 + ci[3:]
cnt = np.bincount(idx, minlength=26 ** 4).astype(np.float64)
LP = np.where(cnt > 0, np.log10(np.maximum(cnt, 1) / cnt.sum()), math.log10(0.01 / cnt.sum())).astype(np.float32)

rng = np.random.default_rng(57710510)
random.seed(57710510)


def band(n):               # 1..99 -> row 0..3 and position in the row; 00 -> row 3 position 21
    n = 100 if n == 0 else n
    return (0, n - 1) if n <= 26 else (1, n - 27) if n <= 52 else (2, n - 53) if n <= 78 else (3, n - 79)


RUNS = [[int(s) for s in run] for run in replay.runs()]
KEYS = np.array(list(itertools.product(range(26), repeat=4)), dtype=np.int16)      # (456976, 4) row start letters


def letters(run, keys):
    b = np.array([band(n)[0] for n in run])
    p = np.array([band(n)[1] for n in run])
    return (keys[:, b] + p[None, :]) % 26


def score_runs(runs, keys):
    tot = np.zeros(len(keys), dtype=np.float64)
    n4 = 0
    for run in runs:
        if len(run) < 4:
            continue
        L = letters(run, keys).astype(np.int64)
        g = ((L[:, :-3] * 26 + L[:, 1:-2]) * 26 + L[:, 2:-1]) * 26 + L[:, 3:]
        tot += LP[g].sum(axis=1)
        n4 += g.shape[1]
    return tot / n4


def best(runs, chunk=60000):
    out = np.empty(len(KEYS))
    for i in range(0, len(KEYS), chunk):
        out[i:i + chunk] = score_runs(runs, KEYS[i:i + chunk])
    return np.argsort(-out), out


def name(k):
    return "".join(AZ[int(x)].upper() for x in k)


def dec(runs, k):
    k = np.array(k, dtype=np.int16)[None, :]
    return ["".join(AZ[int(x)] for x in letters(r, k)[0]) for r in runs]


res = {"model": {"corpus": "libro_rojo_ia.txt (sources.tsv)", "letters": len(corpus), "ngram": 4},
       "runs": [len(r) for r in RUNS], "signs": sum(map(len, RUNS))}

# 1. whole telegram
order, sc = best(RUNS)
k0 = KEYS[order[0]]
observed = float(sc[order[0]])
res["whole_telegram"] = {"best_key": name(k0), "score": round(observed, 4),
                         "next": [(name(KEYS[i]), round(float(sc[i]), 4)) for i in order[1:6]],
                         "literal": dec(RUNS, k0)}
print("whole", res["whole_telegram"]["best_key"], res["whole_telegram"]["score"], res["whole_telegram"]["next"][:3], flush=True)

# 2. held out: fit on runs 1-2 (before INFORMANME), test on runs 3-4
train, test = RUNS[:2], RUNS[2:]
o_tr, s_tr = best(train)
kt = KEYS[o_tr[0]]
s_test = float(score_runs(test, kt[None, :])[0])
N = 2000
sh = np.array([float(score_runs([list(rng.permutation(r)) for r in test], kt[None, :])[0]) for _ in range(N)])
rk = score_runs(test, KEYS[rng.choice(len(KEYS), 20000, replace=False)])
all_test = np.concatenate([score_runs(test, KEYS[i:i + 60000]) for i in range(0, len(KEYS), 60000)])
res["held_out"] = {"train_signs": sum(map(len, train)), "test_signs": sum(map(len, test)),
                   "train_best_key": name(kt), "train_score": round(float(s_tr[o_tr[0]]), 4),
                   "train_next": [(name(KEYS[i]), round(float(s_tr[i]), 4)) for i in o_tr[1:4]],
                   "test_score_frozen_key": round(s_test, 4), "test_literal": dec(test, kt),
                   "test_shuffles": {"n": N, "mean": round(float(sh.mean()), 4), "sd": round(float(sh.std()), 4),
                                     "max": round(float(sh.max()), 4), "n_ge": int((sh >= s_test).sum()),
                                     "z": round((s_test - float(sh.mean())) / float(sh.std()), 1)},
                   "test_random_keys": {"n": 20000, "mean": round(float(rk.mean()), 4), "sd": round(float(rk.std()), 4),
                                        "max": round(float(rk.max()), 4), "n_ge": int((rk >= s_test).sum())},
                   "test_rank_of_frozen_key_among_all_keys": int(1 + (all_test > s_test).sum())}
print("heldout", res["held_out"]["train_best_key"], res["held_out"]["test_score_frozen_key"], res["held_out"]["test_shuffles"], flush=True)

# 3. key-choice control: the full search on telegrams whose groups are shuffled across the whole text
M = 200
bests = []
allsigns = [n for r in RUNS for n in r]
for t in range(M):
    perm = list(rng.permutation(allsigns))
    rr, j = [], 0
    for r in RUNS:
        rr.append(perm[j:j + len(r)])
        j += len(r)
    bests.append(float(best(rr)[1].max()))
    if t % 50 == 0:
        print("refit control", t, flush=True)
bests = np.array(bests)
res["refit_on_shuffled_telegram"] = {"n": M, "mean_best": round(float(bests.mean()), 4), "sd": round(float(bests.std()), 4),
                                     "max_best": round(float(bests.max()), 4), "observed": round(observed, 4),
                                     "n_ge": int((bests >= observed).sum()),
                                     "z": round((observed - float(bests.mean())) / float(bests.std()), 1)}
print("refit", res["refit_on_shuffled_telegram"], flush=True)

# 4. band-preserving control: groups permuted within each row of each run, every key refitted
rng2 = np.random.default_rng(19085771)
B = 199
bb = []
for t in range(B):
    rr = []
    for r in RUNS:
        r = np.array(r)
        rows = np.array([band(n)[0] for n in r])
        for b in range(4):
            pos = np.flatnonzero(rows == b)
            r[pos] = rng2.permutation(r[pos])
        rr.append([int(x) for x in r])
    bb.append(float(best(rr)[1].max()))
    if t % 50 == 0:
        print("band control", t, flush=True)
bb = np.array(bb)
res["refit_band_preserving"] = {"n": B, "seed": 19085771, "mean_best": round(float(bb.mean()), 4),
                                "sd": round(float(bb.std()), 4), "max_best": round(float(bb.max()), 4),
                                "observed": round(observed, 4), "n_ge": int((bb >= observed).sum())}
print("band", res["refit_band_preserving"], flush=True)


# 5. planted control
def encipher(text, key):
    out = []
    for ch in text:
        x = ord(ch) - 97
        opts = []
        for b, (lo, size) in enumerate([(1, 26), (27, 26), (53, 26), (79, 22)]):
            p = (x - key[b]) % 26
            if p < size:
                opts.append(lo + p)
        out.append(random.choice(opts) % 100)
    return out


def corrupt(n):
    t, u = divmod(n, 10)
    if random.random() < 0.5:
        t = random.choice([d for d in range(10) if d != t])
    else:
        u = random.choice([d for d in range(10) if d != u])
    return t * 10 + u


P = 60
rec = 0
exact_scores = []
for t in range(P):
    key = [random.randrange(26) for _ in range(4)]
    rr = []
    for r in RUNS:
        i = random.randrange(0, len(corpus) - len(r))
        c = encipher(corpus[i:i + len(r)], key)
        rr.append([corrupt(n) if random.random() < 0.07 else n for n in c])
    o, s = best(rr)
    rec += int(list(KEYS[o[0]]) == key)
    exact_scores.append(float(s[o[0]]))
res["planted"] = {"n": P, "sign_error_rate": 0.07, "key_recovered": rec,
                  "best_score_median": round(float(np.median(exact_scores)), 4),
                  "best_score_p05": round(float(np.percentile(exact_scores, 5)), 4),
                  "best_score_p95": round(float(np.percentile(exact_scores, 95)), 4)}
print("planted", res["planted"], flush=True)
(HERE / "fit.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
