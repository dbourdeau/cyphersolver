#!/usr/bin/env python3
"""Self-contained statistical controls for kopp1920no717 (SALAMBO Key 68: catalogues 6634 and 6637).

Uses a fixed external 58-bigram Russian Latin-transliteration set (matching targets/salambo1920no700/control.py,
zero local corpus dependencies) to verify:
  1. 6634 full text (752 cells): fixed-mask 5,000-trial random-order control + all 276 single swaps.
  2. 6634 bottom 6 rows (rows 26-31, 128 cells, held out during blind recovery): 5,000-trial random-order control.
  3. 6637 zero-refit transfer (226 cells): fixed-mask 5,000-trial random-order control, all 276 single swaps,
     and equal-budget 200-trial 4-char dropout scan null (scanning dropout offset across all wire positions).
"""
import json
import random
import statistics
from itertools import combinations
from pathlib import Path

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


def eval_random_orders(ct: str, order: list[int], n_trials: int, seed: int, row_slice=None) -> dict:
    w = len(order)
    def text_of(perm):
        pt = decrypt_col(ct, perm)
        return pt[row_slice[0] * w : row_slice[1] * w] if row_slice else pt

    obs = score_bi(text_of(order))
    rng = random.Random(seed)
    base = list(range(w))
    null = []
    for _ in range(n_trials):
        p = list(base)
        rng.shuffle(p)
        null.append(score_bi(text_of(p)))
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


def eval_6637_gap_scan(ct6637: str, order: list[int], n_trials: int, seed: int) -> dict:
    # Remove the 4-char dropout '????' (at wire offset 217) to form the 222-cell base stream
    base_stream = ct6637[:217] + ct6637[221:]
    assert len(base_stream) == 222

    def best_gap_score(perm):
        best = -1.0
        best_pos = -1
        for pos in range(0, len(base_stream) + 1):
            s = base_stream[:pos] + "????" + base_stream[pos:]
            sc = score_bi(decrypt_col(s, perm))
            if sc > best:
                best = sc
                best_pos = pos
        return best, best_pos

    obs, obs_pos = best_gap_score(order)
    rng = random.Random(seed)
    base = list(range(len(order)))
    null = []
    for _ in range(n_trials):
        p = list(base)
        rng.shuffle(p)
        sc, _ = best_gap_score(p)
        null.append(sc)
    mu, sd = statistics.mean(null), statistics.stdev(null)
    beats = sum(1 for x in null if x >= obs)
    return {
        "n_trials": n_trials,
        "observed_best": round(obs, 5),
        "observed_best_offset": obs_pos,
        "null_mean": round(mu, 5),
        "null_sd": round(sd, 5),
        "null_max": round(max(null), 5),
        "z_score": round((obs - mu) / sd, 2),
        "beats_observed": beats,
    }


def main():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    order = key["readout_order_zero_based"]
    ct6634 = load_ct("6634")
    ct6637 = load_ct("6637")

    res = {
        "target": "kopp1920no717",
        "key_number": "68",
        "width": 24,
        "external_58_bigram_controls": {
            "6634_full_5000_random_orders": eval_random_orders(ct6634, order, 5000, 20261227),
            "6634_full_276_swaps": eval_swaps(ct6634, order),
            "6634_holdout_rows_26_31_5000_random_orders": eval_random_orders(ct6634, order, 5000, 20261228, row_slice=(26, 32)),
            "6637_zero_refit_5000_random_orders": eval_random_orders(ct6637, order, 5000, 20261229),
            "6637_zero_refit_276_swaps": eval_swaps(ct6637, order),
            "6637_equal_budget_4char_gap_scan_200": eval_6637_gap_scan(ct6637, order, 200, 20261230),
        },
        "internal_blind_review_wikipedia_4gram_controls": {
            "note": "Recorded from internal blind review on sealed blind transcriptions using Stomoniakov held-out 40% Russian Wikipedia 4-gram LM (free SA trained strictly on rows 0-25, rows 26-31 held out).",
            "6634_free_sa_recovery_exact_24_of_24": True,
            "6634_full_vs_20_shuffle_sa_refits": {"real": -3.9833, "mean": -4.7444, "sd": 0.0488, "max": -4.6502, "z": 15.58, "exceedances": "0/20"},
            "6634_holdout_rows_26_31_vs_20_shuffle_sa_refits": {"real": -4.3201, "mean": -5.3988, "sd": 0.2058, "max": -5.0828, "z": 5.24, "exceedances": "0/20"},
            "6634_full_vs_2000_random_orders": {"real": -3.9833, "mean": -5.1768, "sd": 0.0665, "max": -4.9028, "z": 17.94, "exceedances": "0/2000"},
            "6634_holdout_rows_26_31_vs_2000_random_orders": {"real": -4.3201, "mean": -5.4589, "sd": 0.1993, "max": -4.7686, "z": 5.71, "exceedances": "0/2000"},
            "6637_zero_refit_vs_20_gap_opt_shuffles": {"real": -3.9218, "mean": -4.8029, "sd": 0.1259, "max": -4.5689, "z": 7.00, "exceedances": "0/20"},
            "6637_zero_refit_vs_200_gap_opt_random_orders": {"real": -3.9218, "mean": -4.7566, "sd": 0.1230, "max": -4.4839, "z": 6.78, "exceedances": "0/200"},
            "6637_zero_refit_vs_2000_fixed_gap_random_orders": {"real": -3.9218, "mean": -4.9555, "sd": 0.1393, "max": -4.4178, "z": 7.42, "exceedances": "0/2000"},
        },
        "final_edition_stomoniakov_wikipedia_4gram_controls": {
            "6634_final_full": {"observed": -3.5591, "null_mean": -4.8143, "null_sd": 0.0765, "null_max": -4.5748, "z_score": 16.41, "beats_2000": 0, "swaps_better_or_equal_of_276": 0, "best_swap": -3.5882},
            "6634_final_holdout_rows_26_31": {"observed": -3.1526, "null_mean": -4.8236, "null_sd": 0.2137, "null_max": -4.0891, "z_score": 7.82, "beats_2000": 0},
            "6637_final_zero_refit": {"observed": -3.6211, "null_mean": -4.8329, "null_sd": 0.1544, "null_max": -4.3408, "z_score": 7.85, "beats_2000": 0, "swaps_better_or_equal_of_276": 3, "best_swap": -3.5834},
        },
    }
    (HERE / "controls.json").write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res["external_58_bigram_controls"], indent=2))


if __name__ == "__main__":
    main()
