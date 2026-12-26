#!/usr/bin/env python3
"""The one measurement of PROTOCOL_clear_v1.md: key_from_clear_v1.tsv on images 53-55 against the clear text."""
import json
import random
import statistics

import align_key as A

HERE = A.HERE


def load_key(name):
    key = {}
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        p = line.split("\t")
        key[p[0]] = (A.norm(p[1]) if len(p) > 1 and p[1] != "?" else ("?" if len(p) > 1 and p[1] == "?" else ""),)
    return key


def main():
    _, _, ref, _ = A.train_split()
    codes = [c for _, c in A.cipher("transcription_f053-f055_heldout.tsv")]
    key = load_key("key_from_clear_v1.tsv")
    dec = A.decode(codes, key)
    real = A.accuracy(dec, ref)
    rng = random.Random(20261226)

    used = sorted(c for c in set(codes) if c in key and key[c][0])
    groups = {}
    for c in used:
        groups.setdefault(min(len(key[c][0]), 2), []).append(c)
    perm = []
    for _ in range(200):
        k = dict(key)
        for g in groups.values():
            vals = [key[c] for c in g]
            rng.shuffle(vals)
            k.update(zip(g, vals))
        perm.append(A.accuracy(A.decode(codes, k), ref))

    _, owner, words = A.clear()
    toks = [A.norm(w) for lid, w in words]
    start = "".join(toks).index("orellana")
    n, first = 0, 0
    while n < start:
        n += len(toks[first])
        first += 1
    held = ["ent", "ditte"] + toks[first:]
    assert "".join(held) == ref
    shuf = []
    for _ in range(200):
        w = held[:]
        rng.shuffle(w)
        shuf.append(A.accuracy(dec, "".join(w)))

    others = {n: round(A.accuracy(A.decode(codes, load_key(n)), ref), 4) for n in ("key_frozen_v1.tsv", "key.tsv")}
    rob = {c: (v,) for c, v in A.robinson_seeds().items()}
    others["seure1558 values alone"] = round(A.accuracy(A.decode(codes, rob), ref), 4)
    best = max(perm + shuf)
    res = {
        "signs": len(codes), "signs_without_value": sum(1 for c in codes if c not in key),
        "clear_letters": len(ref), "decoded_letters": len(dec), "accuracy": round(real, 4),
        "controls_permuted_values": {"n": 200, "mean": round(statistics.mean(perm), 4), "max": round(max(perm), 4)},
        "controls_shuffled_words": {"n": 200, "mean": round(statistics.mean(shuf), 4), "max": round(max(shuf), 4)},
        "same_measure_other_keys": others,
        "criterion_1_accuracy_at_least_0.60": real >= 0.60,
        "criterion_2_best_control_plus_0.30": real >= best + 0.30,
        "criterion_3_above_key_frozen_v1_by_0.02": real >= others["key_frozen_v1.tsv"] + 0.02,
    }
    res["pass"] = all(v for k, v in res.items() if k.startswith("criterion"))
    (HERE / "measure_clear_v1.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
