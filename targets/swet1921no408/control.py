"""Non-circular 5,000-trial random-order control for Cat. #11203 (SWET 408, Order 011).
Scores the complete even/odd dinome pairs formed in the 480-digit grid by the 280 surviving
payload digits using log-likelihood weights from the frozen training counts (train_N) of
targets/swet1921/key.tsv (trained exclusively on earlier SWET messages, zero data from #11203).
Run: python control.py"""
import csv
import importlib.util
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)


def main():
    kj = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader((HERE / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
    total_n = sum(int(r["train_N"]) for r in rows) + 50.0
    weights = {r["pair"]: math.log((int(r["train_N"]) + 0.5) / total_n) for r in rows}

    seq = rp.unwrap_payload()
    size = kj["declared_length"]
    order011 = kj["readout_order_zero_based"]
    width = len(order011)

    def score_order(ord_):
        row = ["?"] * size
        positions = [i for col in ord_ for i in range(col, size, width)]
        for p, ch in zip(positions, seq):
            row[p] = ch
        sc = 0.0
        n = 0
        for j in range(0, size, 2):
            if row[j] != "?" and row[j + 1] != "?":
                sc += weights[row[j] + row[j + 1]]
                n += 1
        return (sc / n if n else -10.0), n

    real_sc, real_n = score_order(order011)
    rng = random.Random(19210520)
    trials = 5000
    nulls = []
    for _ in range(trials):
        o = list(range(width))
        rng.shuffle(o)
        sc, _ = score_order(o)
        nulls.append(sc)

    mean = sum(nulls) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / trials)
    z = (real_sc - mean) / sd if sd > 0 else 0.0
    ge = sum(1 for x in nulls if x >= real_sc)
    p = (ge + 1) / (trials + 1)

    res = {
        "trials": trials,
        "seed": 19210520,
        "complete_dinomes": real_n,
        "real_score": round(real_sc, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "z_score": round(z, 3),
        "exceedances": ge,
        "p_value": round(p, 5),
    }
    (HERE / "control_results.json").write_bytes((json.dumps(res, indent=2) + "\n").encode("utf-8"))
    print(f"Real Order 011 (n={real_n}): {real_sc:.5f}, null={mean:.5f}+/-{sd:.5f}, z={z:+.3f}, ge={ge}/{trials}, p={p:.5f}")


if __name__ == "__main__":
    main()
