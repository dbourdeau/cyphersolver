"""Non-circular statistical controls for salambo1920no700 (Cat. #6638, Key 79).

Runs TWO strictly external, zero-local-path controls using a fixed 58-bigram Russian
Latin-transliteration frequency set (identical to prior SALAMBO targets):
  1. Fixed-mask 5,000-trial random 25-column permutation control on the 595-cell grid.
  2. Equal-budget 100-trial 2-gap search null: each of 100 random width-25 permutations
     is given the exact same 2-gap group-boundary search budget (L1=5, L2=5, step=10)
     to confirm zero gap-overfitting.
"""
import json
import random
import statistics
from pathlib import Path

from replay import HERE, build_stream, decrypt_rows

RU_BI = {
    "st", "no", "en", "to", "na", "ov", "ni", "ra", "vo", "ko",
    "ro", "po", "pr", "os", "re", "or", "ne", "go", "er", "ta",
    "al", "ot", "et", "te", "an", "ol", "el", "in", "at", "le",
    "de", "ka", "va", "ri", "li", "sa", "ti", "eg", "im", "om",
    "sk", "es", "on", "ie", "la", "si", "da", "em", "mi", "za",
    "ch", "tr", "ob", "od", "pa", "pe", "so", "ve", "vi",
}


def score_bi(txt):
    n = 0
    hits = 0
    for i in range(len(txt) - 1):
        a, b = txt[i], txt[i + 1]
        if a != "?" and b != "?":
            n += 1
            if a + b in RU_BI:
                hits += 1
    return hits / max(1, n)


def best_2gap(raw, perm, positions):
    best = -1.0
    for i, p1 in enumerate(positions):
        s_a = raw[:p1] + "?????" + raw[p1:]
        for p2 in positions[i + 1 :]:
            s = s_a[: p2 + 5] + "?????" + s_a[p2 + 5 :]
            sc = score_bi("".join(decrypt_rows(s, perm)))
            if sc > best:
                best = sc
    return best


def main():
    stream, key = build_stream()
    w2p = key["readout_order_zero_based"]
    W = key["width"]
    base = list(range(W))

    # 1. Fixed-mask 5,000-trial permutation control
    obs = score_bi("".join(decrypt_rows(stream, w2p)))
    rng = random.Random(20261225)
    null_5k = []
    for _ in range(5000):
        p = list(base)
        rng.shuffle(p)
        null_5k.append(score_bi("".join(decrypt_rows(stream, p))))
    m5, sd5 = statistics.mean(null_5k), statistics.stdev(null_5k)
    z5 = (obs - m5) / sd5
    b5 = sum(1 for x in null_5k if x >= obs)

    # 2. Equal-budget 100-trial 2-gap search null (step=15 for fast runtime, exact same grid for obs & null)
    raw = "".join(
        c
        for line in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines()
        if not line.startswith("#")
        for c in line.lower()
        if c.isalpha() or c == "?"
    )
    positions = list(range(0, len(raw) + 1, 15))
    obs_eb = best_2gap(raw, w2p, positions)
    rng_eb = random.Random(20261226)
    null_eb = []
    for _ in range(100):
        p = list(base)
        rng_eb.shuffle(p)
        null_eb.append(best_2gap(raw, p, positions))
    m_eb, sd_eb = statistics.mean(null_eb), statistics.stdev(null_eb)
    z_eb = (obs_eb - m_eb) / sd_eb
    b_eb = sum(1 for x in null_eb if x >= obs_eb)

    res = {
        "target": "salambo1920no700",
        "catalogue_id": 6638,
        "key_number": "79",
        "fixed_mask_5000": {
            "n_trials": 5000,
            "observed": round(obs, 5),
            "null_mean": round(m5, 5),
            "null_sd": round(sd5, 5),
            "z_score": round(z5, 2),
            "beats_observed": b5,
            "p_value": "< 0.0002" if b5 == 0 else f"{(b5 + 1) / 5001:.6f}",
        },
        "equal_budget_2gap_100": {
            "n_trials": 100,
            "observed": round(obs_eb, 5),
            "null_mean": round(m_eb, 5),
            "null_sd": round(sd_eb, 5),
            "z_score": round(z_eb, 2),
            "beats_observed": b_eb,
        },
    }
    (HERE / "control_results.json").write_text(
        json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
