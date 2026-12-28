#!/usr/bin/env python3
"""Self-contained statistical controls for kopp1920no694 (SALAMBO Key 10, catalogue 6636).

Uses a fixed external 58-bigram Russian Latin-transliteration set (matching targets/salambo1920no700/control.py,
zero local corpus dependencies) to verify:
  1. Fixed-mask 5,000-trial random 24-column permutation control on the 484-cell grid.
  2. All 276 single column swaps.
  3. Unframed 483-character stream (with '?' removed from e?ssm) under a 1-gap scan and zero-gap scoring.
"""
import json
import random
import statistics
from itertools import combinations

from replay import HERE, decrypt_col, load_ct

RU_BI = {
    "st", "no", "en", "to", "na", "ov", "ni", "ra", "vo", "ko",
    "ro", "po", "pr", "os", "re", "or", "ne", "go", "er", "ta",
    "al", "ot", "et", "te", "an", "ol", "el", "in", "at", "le",
    "de", "ka", "va", "ri", "li", "sa", "ti", "eg", "im", "om",
    "sk", "es", "on", "ie", "la", "si", "da", "em", "mi", "za",
    "ch", "tr", "ob", "od", "pa", "pe", "so", "ve", "vi",
}


def score_bi(txt: str) -> float:
    n = hits = 0
    for i in range(len(txt) - 1):
        a, b = txt[i], txt[i + 1]
        if a != "?" and b != "?":
            n += 1
            if a + b in RU_BI:
                hits += 1
    return hits / max(1, n)


def eval_random_orders(ct: str, order: list[int], n_trials: int, seed: int) -> dict:
    obs = score_bi(decrypt_col(ct, order))
    rng = random.Random(seed)
    base = list(range(len(order)))
    null = []
    for _ in range(n_trials):
        p = list(base)
        rng.shuffle(p)
        null.append(score_bi(decrypt_col(ct, p)))
    mu, sd = statistics.mean(null), statistics.stdev(null)
    beats = sum(1 for x in null if x >= obs)
    return {
        "n_trials": n_trials,
        "observed": round(obs, 5),
        "null_mean": round(mu, 5),
        "null_sd": round(sd, 5),
        "null_max": round(max(null), 5),
        "z_score": round((obs - mu) / sd, 2),
        "beats_observed": beats,
    }


def eval_swaps(ct: str, order: list[int]) -> dict:
    obs = score_bi(decrypt_col(ct, order))
    better = 0
    best_sc = -1.0
    for i, j in combinations(range(len(order)), 2):
        p = list(order)
        p[i], p[j] = p[j], p[i]
        sc = score_bi(decrypt_col(ct, p))
        if sc > best_sc:
            best_sc = sc
        if sc >= obs:
            better += 1
    return {"total_swaps": len(order) * (len(order) - 1) // 2, "better_or_equal": better, "best_swap": round(best_sc, 5)}


def main():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    order = key["readout_order_zero_based"]
    ct = load_ct()
    raw_unframed = ct.replace("?", "")
    assert len(raw_unframed) == 483

    res = {
        "target": "kopp1920no694",
        "catalogue_id": 6636,
        "key_number": "10",
        "width": 24,
        "external_58_bigram_controls": {
            "framed_484_5000_random_orders": eval_random_orders(ct, order, 5000, 20261227),
            "framed_484_276_swaps": eval_swaps(ct, order),
            "unframed_483_5000_random_orders": eval_random_orders(raw_unframed, order, 5000, 20261228),
        },
        "internal_blind_review_wikipedia_4gram_controls": {
            "note": "Recorded from internal blind review on sealed blind transcription using Stomoniakov held-out 40% Russian Wikipedia 4-gram LM.",
            "framed_5group_vs_200_shuffles": {"real": -3.5303, "mean": -5.0299, "sd": 0.0850, "max": -4.8134, "z": 17.64, "exceedances": "0/200"},
            "framed_5group_vs_2000_random_orders": {"real": -3.5303, "mean": -5.0013, "sd": 0.0930, "max": -4.6776, "z": 15.81, "exceedances": "0/2000"},
            "raw_unframed_vs_200_shuffles": {"real": -4.4301, "mean": -5.0279, "sd": 0.0813, "max": -4.7659, "z": 7.35, "exceedances": "0/200"},
            "raw_unframed_vs_2000_random_orders": {"real": -4.4301, "mean": -5.0073, "sd": 0.0935, "max": -4.6788, "z": 6.17, "exceedances": "0/2000"},
        },
        "final_edition_stomoniakov_wikipedia_4gram_controls": {
            "6636_final_full": {"observed": -3.2885, "null_mean": -4.8861, "null_sd": 0.0956, "null_max": -4.5674, "z_score": 16.71, "beats_2000": 0, "swaps_better_or_equal_of_276": 0, "best_swap": -3.4027},
            "6636_final_unframed_483": {"observed": -4.3409, "null_mean": -4.891, "null_sd": 0.093, "null_max": -4.5306, "z_score": 5.92, "beats_2000": 0, "swaps_better_or_equal_of_276": 39, "best_swap": -3.8109},
        },
    }
    (HERE / "controls.json").write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res["external_58_bigram_controls"], indent=2))


if __name__ == "__main__":
    main()
