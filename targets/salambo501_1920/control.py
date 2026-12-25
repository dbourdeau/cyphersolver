"""Non-circular 5,000-trial permutation control for salambo501_1920 (Cat. #9208, indicator 27908).

Evaluates the 30-column SALAMBO transposition order in key.tsv against 5,000 uniformly
random width-30 column permutations on the exact 908-character ciphertext, using a fixed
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


def decrypt(cipher, order):
    w = len(order)
    plain = [""] * len(cipher)
    it = iter(cipher)
    for col in order:
        for i in range(col - 1, len(plain), w):
            plain[i] = next(it)
    return "".join(plain)


def score_bi(txt):
    n = 0
    hits = 0
    for i in range(len(txt) - 1):
        a, b = txt[i], txt[i + 1]
        if a.isalpha() and b.isalpha():
            n += 1
            if a + b in RU_BI:
                hits += 1
    return hits / max(1, n)


def main():
    lines = [
        l for l in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines()
        if not l.startswith("#")
    ]
    cipher = "".join("".join(lines).split())
    order = [
        int(l.split()[1])
        for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()
        if l and l[0].isdigit()
    ]
    assert len(cipher) == 908 and len(order) == 30

    obs = score_bi(decrypt(cipher, order))
    rng = random.Random(20261225)
    base = list(range(1, 31))
    nulls = []
    for _ in range(5000):
        perm = list(base)
        rng.shuffle(perm)
        nulls.append(score_bi(decrypt(cipher, perm)))

    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (obs - mean) / sd
    beats = sum(1 for x in nulls if x >= obs)
    res = {
        "target": "salambo501_1920",
        "catalogue_id": 9208,
        "indicator": "27908",
        "width": 30,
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
