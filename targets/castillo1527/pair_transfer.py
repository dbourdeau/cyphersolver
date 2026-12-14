"""Fit one or two letters on one face, test fixed alternatives on the other."""
from itertools import combinations
from math import exp, log
from pathlib import Path
import sys

from loop_check import lm, pattern_at, rows, sign_evidence


def contexts(model, signs, words, label):
    training = [w for w in words if label not in signs[int(w["first"])-1:int(w["last"])]]
    text, _ = pattern_at(signs, sign_evidence(signs, training), 1, len(signs))
    for lower, upper in ((0, 365), (365, len(signs))):
        scores = {}
        for i in range(lower, upper):
            if signs[i] != label:
                continue
            windows = []
            for j in range(max(i-4, lower), min(upper-5, i)+1):
                w = text[j:i] + "_" + text[i+1:j+5]
                if "?" not in w:
                    windows.append(w)
            if label == "24" and i+1 in (202, 431, 547):
                print("windows", i+1, windows)
            if windows:
                scores[i+1] = {c: sum(model.score(w.replace("_", c)) for w in windows)
                               for c in model.alpha}
        yield scores


def mixture(scores, pair):
    x, y = (scores[c] for c in pair)
    return max(x, y) + log((1 + exp(-abs(x-y))) / 2)


def fit(scores, alpha):
    single = {c: sum(s[c] for s in scores.values()) for c in alpha}
    pairs = {a+b: sum(mixture(s, a+b) for s in scores.values())
             for a, b in combinations(alpha, 2)}
    def winners(d):
        best = max(d.values())
        return [c for c, v in d.items() if v == best]

    return winners(single), winners(pairs)


def compare(model, separate):
    print("context key", "training face only" if separate else "both faces")
    signs = [s for row in rows("decipherment.tsv") for s in row["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    assert next(int(w["first"]) for w in words if w["from"].startswith("179v")) == 366
    results = {}
    agreement = []
    for label in sorted(set(signs[:365]) & set(signs[365:])):
        trials = []
        for side, face in enumerate(("179r", "179v")):
            source = [w for w in words if not separate or
                      all(w[k].startswith(face) for k in ("from", "to"))]
            if label == "24":
                print("context source", face if separate else "both", "fit", face)
            seq = list(contexts(model, signs, source, label))
            trials.append((seq[side], seq[1-side]))
        if any(not train or not test for train, test in trials):
            print(label, "no usable windows on one face")
            continue
        fits = [fit(train, model.alpha) for train, _ in trials]
        if any(len(winners) != 1 for f in fits for winners in f):
            print(label, "tie")
            continue
        gains = []
        for side, ((single, pair), (_, test)) in enumerate(zip(fits, trials)):
            a, ab = single[0], pair[0]
            delta = {i: mixture(s, ab) - s[a] for i, s in test.items()}
            gains.append(sum(delta.values()))
            if label == "24":
                for i in (202, 431, 547):
                    if i in test:
                        print(i, "selected", max(ab, key=test[i].get),
                              "unrestricted", max(test[i], key=test[i].get))
                print("testing", "verso" if side == 0 else "recto", a, ab,
                      {i: round(v, 3) for i, v in delta.items()})
        results[label] = gains
        if min(gains) > 0 and fits[0][1] == fits[1][1]:
            agreement.append(label)
        print(label, [len(test) for _, test in trials], fits, *(round(x, 3) for x in gains))
    print("same pair and positive both", agreement)
    print("evaluated", len(results), "positive both",
          [k for k, v in results.items() if min(v) > 0])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        text = lm.norm(Path(sys.argv[1]).read_text(encoding="utf-8"), "early", False)
        model = lm.DenseLM.build(text, 5, lm.alphabet("early", False))
    else:
        model = lm.load("es-golden-age-nospace", order=5)
    for separate in (False, True):
        compare(model, separate)
