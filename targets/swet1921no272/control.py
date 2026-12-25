"""Fixed-key null control (5,000 shuffled column orders) for swet1921no272 (catalogue #6457).
Uses the frozen targets/swet1921 dinome frequency and contact log-likelihood scorer unchanged."""
from pathlib import Path
import csv, json, math, random
import numpy as np

HERE = Path(__file__).resolve().parent
ORDER = [20, 16, 9, 11, 5, 13, 2, 21, 12, 17, 8, 1, 10, 15, 19, 0, 14, 4, 6, 7, 3, 18]
FILL = 1
MISSING_BODY_POS = 2
COUNTERS = {"00025"}

def build_scorer():
    with open(HERE / "key.tsv", encoding="utf-8") as f:
        krows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    counts = np.array([int(r["train_N"]) + 1 for r in krows])
    bi = np.zeros((100, 100))
    with open(HERE / "contacts.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            bi[int(r["first"]), int(r["second"])] = int(r["count"])
    h = counts.reshape(10, 10)
    digits = (h.sum(0) + h.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base = np.log(p / np.outer(digits, digits).ravel())
    contact = np.log((bi + 28 * p) / (bi.sum(1, keepdims=True) + 28) / p)
    mat = np.zeros((101, 101))
    mat[:100, :100] = base + 0.66 * contact
    mat[100, :100] = base
    return mat

def load_seq():
    groups = [t for l in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines()
              if l and not l.startswith("#") for t in l.split() if t not in COUNTERS]
    body = groups[1:]
    body = body[:MISSING_BODY_POS] + ["?????"] + body[MISSING_BODY_POS:]
    seq = []
    for i, s in enumerate(body):
        if i < 10:
            seq.extend(list(s[:2] + s[3:]))
        elif i in (len(body) - 3, len(body) - 2):
            continue
        else:
            seq.extend(list(s))
    return seq[:len(seq) - FILL]

def score_order(seq, order, mat):
    w = len(order)
    row = ["?"] * len(seq)
    for pos, ch in zip([i for col in order for i in range(col, len(seq), w)], seq):
        row[pos] = ch
    z = [100] + [int(row[j] + row[j+1]) if "?" not in (row[j], row[j+1]) else 100 for j in range(0, len(row), 2)]
    return float(np.mean([mat[z[i], z[i+1]] for i in range(len(z) - 1)]))

if __name__ == "__main__":
    mat = build_scorer()
    seq = load_seq()
    real_sc = score_order(seq, ORDER, mat)
    rng = random.Random(20261224)
    n_trials = 5000
    nulls = []
    for _ in range(n_trials):
        o = list(ORDER)
        rng.shuffle(o)
        nulls.append(score_order(seq, o, mat))
    exc = sum(1 for x in nulls if x >= real_sc)
    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_sc - mean) / sd if sd > 0 else 0.0
    out = {
        "n_trials": n_trials,
        "metric": "swet1921_frozen_pair_bigram_loglik",
        "real_score": round(real_sc, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "null_max": round(max(nulls), 5),
        "z": round(z, 2),
        "exceedances": exc,
        "p": round((exc + 1) / (n_trials + 1), 6),
        "verdict": "pass" if exc == 0 else "fail",
    }
    print(json.dumps(out, indent=2))
    assert exc == 0, f"Control failed: {exc} exceedances"
