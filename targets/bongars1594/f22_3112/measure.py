"""Decode f. 22 with the published key and measure it against the gloss of f. 21.

  python targets/bongars1594/f22_3112/measure.py

Follows PROTOCOL.md section 3, ADDENDUM-1.md and ADDENDUM-2.md. Writes decoding.txt and
measure.json beside itself.
"""
import csv
import json
import math
import pathlib
import random
import sys
import unicodedata
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from lang import corpora  # noqa: E402

CONS = ["b", "c", "d", "f", "g", "h", "j", "l", "m", "n", "p", "qu", "r", "s", "t", "u"]


def grid():
    g = {}
    for i, c in enumerate(CONS):
        g[str(42 + i)] = c + "a"
        g[f"={57 - i}"] = c + "e"
        g[str(58 + i)] = c + "i"
        g[f"={73 - i}"] = c + "o"
        g[str(74 + i)] = c + "u"
    return g


def tsv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return {r["sign"]: r["value"] for r in csv.DictReader(f, delimiter="\t")}


def rows(path):
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            label, body = line.split("\t", 1)
            out.append((label, body))
    return out


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if c.isalpha() or c == "?")
    return s.replace("j", "i").replace("v", "u")


def fit(dec, ref):
    """Edit distance of dec against its best stretch of ref (free ends in ref)."""
    prev = [0] * (len(ref) + 1)
    for i, c in enumerate(dec, 1):
        cur = [i]
        for j, r in enumerate(ref, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (c != r)))
        prev = cur
    return min(prev)


def agreement(toks, key, ref):
    dec = norm("".join(key.get(t, "?") for t in toks))
    return 1 - fit(dec, ref) / len(dec), dec


class Letters:
    """Order-4 letter model without spaces (Witten-Bell back-off, standard library only), from the
    corpus of the repository's fr-1600-letters model (fr-henri4)."""

    def __init__(self):
        text = "".join(c for c in norm(corpora.text(["fr-henri4"])) if "a" <= c <= "z")
        self.n = [Counter(text[i:i + k] for i in range(len(text) - k + 1)) for k in range(1, 5)]
        self.tot, self.kinds, self.memo = Counter(), Counter(), {}
        for table in self.n:
            for g, v in table.items():
                self.tot[g[:-1]] += v
                self.kinds[g[:-1]] += 1

    def p(self, ctx, c):
        if (ctx, c) not in self.memo:
            low = self.p(ctx[1:], c) if ctx else 1 / 26
            t, k = self.tot[ctx], self.kinds[ctx]
            self.memo[ctx, c] = (self.n[len(ctx)][ctx + c] + k * low) / (t + k) if t else low
        return self.memo[ctx, c]

    def score(self, s):
        return sum(math.log(self.p(s[max(0, i - 3):i], c)) for i, c in enumerate(s))


def shuffled(key, used, rng):
    classes = {}
    for s in used:
        if s in key:
            classes.setdefault(len(norm(key[s])), []).append(s)
    perm = dict(key)
    for signs in classes.values():
        vals = [key[s] for s in signs]
        rng.shuffle(vals)
        perm.update(zip(signs, vals))
    return perm


def main():
    cipher = rows(HERE / "transcription_f22.txt")
    body = [t for lab, b in cipher if lab.startswith("L") for t in b.split()]
    ref = norm("".join(b.replace("q3", "que").replace("[...]", "") for _, b in rows(HERE / "gloss_f21.txt")))
    published = grid()
    published.update(tsv(HERE.parent / "key.tsv"))
    published["60"] = "di"
    extended = {**published, **tsv(HERE / "key_extension_f21.tsv")}
    model = Letters()
    used = sorted(set(body))
    out = {"signs_in_body": len(body), "different_signs": len(used), "reference_letters": len(ref)}
    lines = ["# Mechanical decoding of f. 22. ? = the key gives no value. No correction."]
    for name, key in (("published key", published), ("extended key", extended)):
        acc, dec = agreement(body, key, ref)
        rng = random.Random(7126)
        ctl = [agreement(body, shuffled(key, used, rng), ref)[0] for _ in range(200)]

        def lm_score(k):
            t = norm("".join(k.get(x, "") for x in body))
            return model.score(t) / len(t)
        rng = random.Random(7126)
        real = lm_score(key)
        null = [lm_score(shuffled(key, used, rng)) for _ in range(2000)]
        out[name] = {
            "signs_without_value": sum(t not in key for t in body),
            "letters": len(dec), "agreement": round(acc, 4),
            "best_control": round(max(ctl), 4), "margin": round(acc - max(ctl), 4),
            "pass": bool(acc >= 0.85 and acc >= max(ctl) + 0.30),
            "lm_score": round(real, 4), "lm_control_mean": round(sum(null) / 2000, 4),
            "lm_control_max": round(max(null), 4), "lm_controls_at_or_above": sum(n >= real for n in null)}
        lines.append(f"# {name}")
        lines += [f"{lab}\t" + " ".join(key.get(t, "?") for t in b.split()) for lab, b in cipher]
    (HERE / "decoding.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "measure.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
