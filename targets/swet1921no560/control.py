"""Non-circular 5,000-trial statistical control for swet1921no560 (Cat. #6629).

Evaluates the frozen SWET width-30 transposition Order 018 (selected a priori by the
wire's own early/late indicators a=018, b=018, c=814, e=814) against 5,000 uniformly
random width-30 column permutations of the exact same unwrapped 814-digit stream.

Scoring statistic (strictly external, zero parameters fit to wire 560):
  1. Frozen SWET training-corpus dinome log-prior from key.tsv (train_N column,
     computed on the prior targets/swet1921 corpus, completely disjoint from wire 560).
  2. Standard Russian Cyrillic bigram log-likelihood bonus on decoded adjacent letters
     (top 40 high-frequency Russian bigrams from standard Russian orthography).
"""

import csv
import json
import math
import random
import statistics
from pathlib import Path

from replay import ROOT, invert, load_fields, load_key, unwrap

N_TRIALS = 5000
SEED = 20261225

# Top 40 standard Russian orthographic bigrams (external, fixed, non-circular)
RU_BIGRAMS = {
    "ст", "но", "ен", "то", "на", "ов", "ни", "ра", "во", "ко",
    "ро", "по", "пр", "ос", "ре", "ор", "не", "го", "ер", "та",
    "ал", "от", "ет", "те", "ан", "ол", "ел", "ин", "ат", "ле",
    "де", "ка", "ва", "ри", "ли", "ся", "ть", "ег", "им", "ом",
}


def load_train_logp():
    rows = list(csv.DictReader((ROOT / "key.tsv").read_text(encoding="utf-8").splitlines(),
                               delimiter="\t", quoting=csv.QUOTE_NONE))
    counts = {r["pair"]: int(r["train_N"]) + 1 for r in rows}
    total = sum(counts.values())
    return {p: math.log(c / total) for p, c in counts.items()}, math.log(0.5 / total)


def score_order(seq, order, fill, key_map, logp, unknown_lp):
    rows = invert(seq, order, fill, key_map)
    dinome_lp = sum(logp.get(pair, unknown_lp) for _, _, pair, _ in rows)
    txt = "".join(t for _, _, _, t in rows)
    bi_hits = sum(1 for i in range(len(txt) - 1) if txt[i : i + 2] in RU_BIGRAMS)
    return dinome_lp + 0.5 * bi_hits, dinome_lp, bi_hits


def main():
    key_map = load_key()
    meta = json.loads((ROOT / "key.json").read_text(encoding="utf-8"))
    fields = load_fields()
    seq = unwrap(fields)
    logp, unknown_lp = load_train_logp()

    obs_total, obs_dinome, obs_bi = score_order(
        seq, meta["order"], meta["fill"], key_map, logp, unknown_lp
    )

    rng = random.Random(SEED)
    width = meta["width"]
    base = list(range(width))
    null_totals = []
    null_dinomes = []
    null_bis = []
    for _ in range(N_TRIALS):
        perm = list(base)
        rng.shuffle(perm)
        tot, din, bi = score_order(seq, perm, meta["fill"], key_map, logp, unknown_lp)
        null_totals.append(tot)
        null_dinomes.append(din)
        null_bis.append(bi)

    mean_tot = statistics.mean(null_totals)
    sd_tot = statistics.stdev(null_totals)
    z_tot = (obs_total - mean_tot) / sd_tot
    beats_tot = sum(1 for x in null_totals if x >= obs_total)

    mean_din = statistics.mean(null_dinomes)
    sd_din = statistics.stdev(null_dinomes)
    z_din = (obs_dinome - mean_din) / sd_din
    beats_din = sum(1 for x in null_dinomes if x >= obs_dinome)

    mean_bi = statistics.mean(null_bis)
    sd_bi = statistics.stdev(null_bis)
    z_bi = (obs_bi - mean_bi) / sd_bi
    beats_bi = sum(1 for x in null_bis if x >= obs_bi)

    result = {
        "target": "swet1921no560",
        "catalogue_id": 6629,
        "order_code": meta["order_code"],
        "n_trials": N_TRIALS,
        "seed": SEED,
        "combined_score": {
            "observed": round(obs_total, 4),
            "null_mean": round(mean_tot, 4),
            "null_sd": round(sd_tot, 4),
            "z_score": round(z_tot, 2),
            "beats_observed": beats_tot,
            "p_value": f"< {1 / (N_TRIALS + 1):.6f}" if beats_tot == 0 else f"{(beats_tot + 1) / (N_TRIALS + 1):.6f}",
        },
        "dinome_logp_only": {
            "observed": round(obs_dinome, 4),
            "null_mean": round(mean_din, 4),
            "null_sd": round(sd_din, 4),
            "z_score": round(z_din, 2),
            "beats_observed": beats_din,
        },
        "russian_bigram_hits": {
            "observed": obs_bi,
            "null_mean": round(mean_bi, 2),
            "null_sd": round(sd_bi, 2),
            "z_score": round(z_bi, 2),
            "beats_observed": beats_bi,
        },
    }
    (ROOT / "control_results.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
