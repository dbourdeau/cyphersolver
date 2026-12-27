"""Non-circular 5,000-trial permutation control for chicherin1920no7950 (Cat. #6705, SALAMBO Key 35).

Evaluates the unchanged 26-column order in key.json against 5,000 uniformly random width-26
column permutations on the same 526-position padded wire (523 literal positions plus the 3
model masks of key.json), scored with a fixed external 58-bigram Russian transliteration set.
"""
import json
import random
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
RU_BI = {
    "st", "no", "en", "to", "na", "ov", "ni", "ra", "vo", "ko", "ro", "po", "pr", "os", "re", "or",
    "ne", "go", "er", "ta", "al", "ot", "et", "te", "an", "ol", "el", "in", "at", "le", "de", "ka",
    "va", "ri", "li", "sa", "ti", "eg", "im", "om", "sk", "es", "on", "ie", "la", "si", "da", "em",
    "mi", "za", "ch", "tr", "ob", "od", "pa", "pe", "so", "ve", "vi",
}


def padded_wire(raw, masks):
    out, it = [], iter(raw)
    for i in range(1, len(raw) + len(masks) + 1):
        out.append("?" if i in masks else next(it))
    return "".join(out)


def decrypt(wire, rank):
    w = len(rank)
    order = sorted(range(len(wire)), key=lambda p: (rank[p % w], p))
    plain = [""] * len(wire)
    for wire_pos, idx in enumerate(order):
        plain[idx] = wire[wire_pos]
    return "".join(plain)


def score(txt):
    t = txt.lower()
    n = hits = 0
    for i in range(len(t) - 1):
        if t[i].isalpha() and t[i + 1].isalpha():
            n += 1
            hits += t[i : i + 2] in RU_BI
    return hits / max(1, n)


def main():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    rank = key["wire_block_for_each_plain_column_zero_based"]
    masks = {m["position"] for m in key["model_masks"]}
    raw = (HERE / "ciphertext.txt").read_text(encoding="utf-8").strip()
    wire = padded_wire(raw, masks)
    assert len(wire) == 526 and len(rank) == 26
    dec = decrypt(wire, rank)
    assert dec == (HERE / "decryption.txt").read_text(encoding="utf-8").strip()
    obs = score(dec)
    rng = random.Random(20261225)
    nulls = []
    for _ in range(5000):
        p = list(range(26))
        rng.shuffle(p)
        nulls.append(score(decrypt(wire, p)))
    mean, sd = statistics.mean(nulls), statistics.stdev(nulls)
    z = (obs - mean) / sd
    beats = sum(x >= obs for x in nulls)
    res = {"target": "chicherin1920no7950", "catalogue_id": 6705, "width": 26, "n_trials": 5000,
           "seed": 20261225, "observed": round(obs, 5), "null_mean": round(mean, 5),
           "null_sd": round(sd, 5), "z_score": round(z, 2), "beats_observed": beats,
           "p_value": "< 0.0002" if beats == 0 else f"{(beats + 1) / 5001:.6f}"}
    (HERE / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
