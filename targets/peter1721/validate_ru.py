"""Statistical validation of the Reval letter with the repository validator and the Russian count model of
targets/sirius1921 (DVP VI), plus a check of the four context-only sign values.

    python targets/peter1721/validate_ru.py            validation (add --write to record it, --control for the control)
    python targets/peter1721/validate_ru.py --context  score every letter for each context-only sign
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "sirius1921"))
sys.path.insert(0, str(ROOT.parents[1] / "docs"))
import _validate as v
from validate_ru import ALPH, Russian

CONTEXT = "Xap2"


class Reval(Russian):
    """The count model has no hard sign: score it as the soft sign."""

    def enc(self, value):
        return super().enc(value.replace("ъ", "ь"))


def context_test():
    head, toks, vals = v.read_pairs(ROOT / "validation.tsv")
    sc = Reval("ru-dvp-vi")

    def score(sign, letter):
        text = [letter if t == sign else x for t, x in zip(toks, vals)]
        return sc.per_char([None if x == "?" else sc.enc(x) for x in text])[0]

    for sign in CONTEXT:
        adopted = next(x for t, x in zip(toks, vals) if t == sign)
        ranked = sorted(ALPH[:-1], key=lambda c: -score(sign, c))
        print(sign, toks.count(sign), "adopted", adopted, "rank", ranked.index(adopted) + 1, "of", len(ranked),
              " ".join(f"{c}={score(sign, c):.4f}" for c in ranked[:3]))


if __name__ == "__main__":
    if "--context" in sys.argv:
        context_test()
    else:
        v.Scorer = Reval
        control = "--control" in sys.argv
        result = v.validate("peter1721", seed=1, control=control)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        if "--write" in sys.argv and not control:
            v.record("peter1721", result)
        if "error" in result or (result.get("verdict") == "pass") == control:
            sys.exit(1)
