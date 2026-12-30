"""Non-circular 5,000-trial statistical control using the repository's general order-4 character LMs.

Null model: for each notice, keep the exact cipher tokens (same length and character multiset)
and randomly flip each word forward or backward (p = 0.5) and shuffle word order.
Compare the observed mechanically decoded text (ij-digraph-preserving reversal, no corrections)
against 5,000 null draws.

Run from repository root:
    python3 targets/<slug>/control.py
"""
import importlib.util
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

_spec = importlib.util.spec_from_file_location("target_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

DOC_MODELS = {
    "1893-06-10": "nl-modern",
    "1893-07-26": "nl-modern",
    "1893-08-04": "nl-modern",
    "1893-08-22a": "en-modern",
    "1893-08-22b": "nl-modern",
    "1893-09-18": "nl-modern",
    "1893-10-26a": "fr-modern",
    "1893-10-26b": "nl-modern"
}
SEED = 18930822


def score_words(model, scheme, words):
    s = lm.norm(" ".join(words), scheme, spaces=False)
    arr = model.encode(s)
    k = len(arr) - 3
    return float(model.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    reg = lm.registry()[0]
    cache = {}
    docs_data = []
    for doc_id, model_name in DOC_MODELS.items():
        if model_name not in cache:
            cache[model_name] = (lm.load(model_name, order=4, spaces=False), reg[model_name]["norm"])
        m, scheme = cache[model_name]
        items = _d.parse_transcription(HERE / f"transcription_{doc_id}.txt")
        cwords = [it[2] for it in items if it[0] == "cipher"]
        pwords = [_d.reverse_word(w, preserve_ij=True) for w in cwords]
        docs_data.append((doc_id, model_name, m, scheme, cwords, pwords, sum(len(w) for w in pwords)))

    total_chars = sum(x[6] for x in docs_data)
    obs_weighted = sum(score_words(m, sc, pw) * n for _, _, m, sc, _, pw, n in docs_data) / total_chars

    rng = random.Random(SEED)
    N = 5000
    null_vals = []
    per_doc_null = {x[0]: [] for x in docs_data}
    for _ in range(N):
        w_sum = 0.0
        for doc_id, _mn, m, sc, cw, _pw, n in docs_data:
            perm = list(cw)
            rng.shuffle(perm)
            perm = [w if rng.random() < 0.5 else w[::-1] for w in perm]
            s = score_words(m, sc, perm)
            per_doc_null[doc_id].append(s)
            w_sum += s * n
        null_vals.append(w_sum / total_chars)

    mean = sum(null_vals) / N
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_vals) / N)
    z = (obs_weighted - mean) / sd
    p = sum(1 for x in null_vals if x >= obs_weighted) / N

    per_doc = {}
    for doc_id, mn, m, sc, cw, pw, n in docs_data:
        o = score_words(m, sc, pw)
        nv = per_doc_null[doc_id]
        mu = sum(nv) / N
        sdev = math.sqrt(sum((x - mu) ** 2 for x in nv) / N)
        per_doc[doc_id] = {
            "model": mn,
            "words": len(pw),
            "chars": n,
            "obs": round(o, 5),
            "null_mean": round(mu, 5),
            "null_sd": round(sdev, 5),
            "z": round((o - mu) / sdev, 2),
            "p": sum(1 for x in nv if x >= o) / N,
        }

    res = {
        "n_trials": N,
        "total_words": sum(len(x[5]) for x in docs_data),
        "total_chars": total_chars,
        "obs_weighted": round(obs_weighted, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "z": round(z, 2),
        "p": p,
        "per_doc": per_doc,
    }
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
