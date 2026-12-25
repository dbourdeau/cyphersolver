"""Non-circular 5,000-trial permutation control for chicherin1920no6985 (Cat. #6700).

Evaluates the 26-column SALAMBO transposition order in key.json against 5,000 uniformly
random width-26 column permutations on the exact 874-position ciphertext, using a fixed
external 58-bigram Russian Latin-transliteration frequency set.
"""
import json
import random
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent

RU_BI = {
    "st", "no", "en", "to", "na", "ov", "ni", "ra", "vo", "ko",
    "ro", "po", "pr", "os", "re", "or", "ne", "go", "er", "ta",
    "al", "ot", "et", "te", "an", "ol", "el", "in", "at", "le",
    "de", "ka", "va", "ri", "li", "sa", "ti", "eg", "im", "om",
    "sk", "es", "on", "ie", "la", "si", "da", "em", "mi", "za",
    "ch", "tr", "ob", "od", "pa", "pe", "so", "ve", "vi",
}


def decrypt(wire, ranks):
    W = len(ranks)
    indices = sorted(range(len(wire)), key=lambda i: (ranks[i % W], i))
    p2w = {plain: i for i, plain in enumerate(indices)}
    return "".join(wire[p2w[i]] for i in range(len(wire)))


def score_bi(txt):
    t = txt.lower()
    n = 0
    hits = 0
    for i in range(len(t) - 1):
        a, b = t[i], t[i + 1]
        if a.isalpha() and b.isalpha():
            n += 1
            if a + b in RU_BI:
                hits += 1
    return hits / max(1, n)


def main():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    ranks = key["wire_block_for_each_plain_column_zero_based"]
    wire = (HERE / "ciphertext.txt").read_text(encoding="utf-8").strip()
    assert len(wire) == 874 and len(ranks) == 26
    assert decrypt(wire, ranks) == (HERE / "decryption.txt").read_text(encoding="utf-8").strip()

    obs = score_bi(decrypt(wire, ranks))
    rng = random.Random(20261225)
    base = list(range(26))
    nulls = []
    for _ in range(5000):
        perm = list(base)
        rng.shuffle(perm)
        nulls.append(score_bi(decrypt(wire, perm)))

    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (obs - mean) / sd
    beats = sum(1 for x in nulls if x >= obs)
    res = {
        "target": "chicherin1920no6985",
        "catalogue_id": 6700,
        "width": 26,
        "n_trials": 5000,
        "seed": 20261225,
        "observed": round(obs, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "z_score": round(z, 2),
        "beats_observed": beats,
        "p_value": "< 0.0002" if beats == 0 else f"{(beats + 1) / 5001:.6f}",
    }
    (HERE / "control_results.json").write_text(
        json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
