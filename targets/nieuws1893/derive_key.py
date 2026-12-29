"""Non-circular ciphertext-only recovery of the word-reversal rule using lang/lm.py.

Compares three candidate rules on the raw cipher words (no corrections):
  1. forward (identity)
  2. naive letter-by-letter reversal
  3. ij-digraph-preserving word reversal

Run from repository root:
    python3 targets/<slug>/derive_key.py [--check]
"""
import importlib.util
import json
import pathlib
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


def score_words(model, scheme, words):
    s = lm.norm(" ".join(words), scheme, spaces=False)
    arr = model.encode(s)
    k = len(arr) - 3
    return float(model.score_idx(arr)) / k if k > 0 else float("-inf")


def main():
    check = "--check" in sys.argv
    reg = lm.registry()[0]
    cache = {}
    totals = {"forward": 0.0, "reverse_plain": 0.0, "reverse_ij": 0.0}
    total_chars = 0
    per_doc = {}

    for doc_id, model_name in DOC_MODELS.items():
        if model_name not in cache:
            cache[model_name] = (lm.load(model_name, order=4, spaces=False), reg[model_name]["norm"])
        m, scheme = cache[model_name]
        items = _d.parse_transcription(HERE / f"transcription_{doc_id}.txt")
        cwords = [it[2] for it in items if it[0] == "cipher"]
        cand = {
            "forward": cwords,
            "reverse_plain": [_d.reverse_word(w, preserve_ij=False) for w in cwords],
            "reverse_ij": [_d.reverse_word(w, preserve_ij=True) for w in cwords],
        }
        sc = {k: score_words(m, scheme, v) for k, v in cand.items()}
        n_ch = sum(len(w) for w in cwords)
        total_chars += n_ch
        for k in totals:
            totals[k] += sc[k] * n_ch
        per_doc[doc_id] = {"model": model_name, "words": len(cwords), **{k: round(v, 5) for k, v in sc.items()}}

    avg = {k: round(v / total_chars, 5) for k, v in totals.items()}
    best = max(avg, key=avg.get)
    res = {"weighted_avg_nats_per_char": avg, "best_rule": best, "per_doc": per_doc}
    print(json.dumps(res, indent=2))
    if check:
        assert best == "reverse_ij", f"Expected reverse_ij to win, got {best}"
        assert avg["reverse_ij"] > avg["reverse_plain"], "ij-preserving reversal must beat naive reversal"
        assert avg["reverse_ij"] > avg["forward"] + 1.0, "reversal must beat forward by >1 nat/char"


if __name__ == "__main__":
    main()
