"""Controls for the key of catalogue 7064: does the key's decryption stand out from other column orders?

    python3 targets/rakovsky1919/controls.py            recompute and compare with controls.json
    python3 targets/rakovsky1919/controls.py --write    recompute and write controls.json

Uses the repository's language model (lang/, model MODEL, order 4, no spaces; its corpus is fetched by lang/ on first
use) and word list (lang/lexicons/LANG.json.gz). Nothing from the reading is used: the decryption is the key's raw
output (no corrections), with '?' cells as breaks.

  lm4      mean log-probability per letter of the decryption under the 4-letter model, over the stretches between
           '?' cells.
  cover    (only when USE_COVER) cells of the decryption that lie inside a word of the word list of WORD_MIN letters or
           more, found as a substring (an umlaut written as a vowel + e is also tried without the e, as the word list
           has no accents). On here: the German word list in lang/lexicons has 129,075 words.
  random   the same two measures for RANDOM column orders drawn with a fixed seed.
  local    the same for every order one step from the key: two columns swapped, one column moved, a block of
           columns moved, or the order rotated. Counts how many score at least as high as the key.
  other    the keys of George Lasry's soviet1919 target (indicators 27001 and 27003), applied to these cells with that
           target's own decrypt() (targets/soviet1919/decrypt.py).
"""
import gzip
import json
import random
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from lang import lm  # noqa: E402
import replay  # noqa: E402

MODEL, LANG, FOLD_AFTER = "de-modern", "de", "aou"
USE_COVER = True
WORD_MIN, WORD_MAX = 6, 16
RANDOM, SEED = 2000, 7064


def load():
    model = lm.load(MODEL, order=4, spaces=False)
    words = json.load(gzip.open(ROOT / "lang" / "lexicons" / f"{LANG}.json.gz", "rt", encoding="utf-8"))
    lex = {w for w in words if WORD_MIN <= len(w) <= WORD_MAX and w.isalpha() and w.isascii()}
    return model, lex


def lm4(model, plain):
    total = n = 0
    for seg in plain.split("?"):
        x = model.encode(seg)
        if len(x) >= model.order:
            total += model.score_idx(x)
            n += len(x) - model.order + 1
    return total / n


def cover(lex, plain):
    covered = set()
    for start, seg in ((m.start(), m.group()) for m in re.finditer(r"[a-z]+", plain)):
        folded, where = [], []
        for i, c in enumerate(seg):
            if c == "e" and i and seg[i - 1] in FOLD_AFTER:
                continue
            folded.append(c)
            where.append(i)
        for s, pos in ((seg, list(range(len(seg)))), ("".join(folded), where)):
            for a in range(len(s)):
                for b in range(a + WORD_MIN, min(len(s), a + WORD_MAX) + 1):
                    if s[a:b] in lex:
                        covered.update(start + p for p in range(pos[a], pos[b - 1] + 1))
    return len(covered)


def neighbours(order):
    n, seen = len(order), set()
    for i in range(n):
        for j in range(i + 1, n):
            o = order[:]
            o[i], o[j] = o[j], o[i]
            seen.add(tuple(o))
    for a in range(n):
        for b in range(a + 1, n + 1):
            block, rest = order[a:b], order[:a] + order[b:]
            for c in range(len(rest) + 1):
                seen.add(tuple(rest[:c] + block + rest[c:]))
    for r in range(1, n):
        seen.add(tuple(order[r:] + order[:r]))
    seen.discard(tuple(order))
    return [list(o) for o in sorted(seen)]


def run():
    model, lex = load()
    k = replay.key()
    stream = "".join(c for c, _, _ in replay.cells())

    def measures(order):
        plain = replay.decrypt(stream, dict(k, order=order))
        return lm4(model, plain), (cover(lex, plain) if USE_COVER else 0)
    key_lm, key_cover = measures(k["order"])
    rng = random.Random(SEED)
    rand = []
    for _ in range(RANDOM):
        o = list(range(k["width"]))
        rng.shuffle(o)
        rand.append(measures(o))
    near = [measures(o) for o in neighbours(k["order"])]

    def stats(vals, key_val):
        mu, sd = statistics.mean(vals), statistics.pstdev(vals)
        return {"mean": round(mu, 4), "sd": round(sd, 4), "max": round(max(vals), 4),
                "z": round((key_val - mu) / sd, 2) if sd else None, "at_least_key": sum(v >= key_val for v in vals)}
    out = {
        "document": replay.DOC, "model": f"{MODEL}, order 4, no spaces",
        "cells": len(stream), "cells_without_letter": stream.count("?"),
        "key": {"lm4": round(key_lm, 4)},
        "random_orders": {"n": RANDOM, "seed": SEED, "lm4": stats([a for a, _ in rand], key_lm)},
        "one_step_orders": {"n": len(near), "lm4": stats([a for a, _ in near], key_lm)},
    }
    other = ROOT / "targets" / "soviet1919" / "decrypt.py"
    if other.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("soviet1919_decrypt", other)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out["other_keys"] = {f"soviet1919 {name} ({len(key)} columns)": round(lm4(model, mod.decrypt(stream, key)), 4)
                             for name, key in sorted(mod.KEYS.items())}
    if USE_COVER:
        out["lexicon"] = f"lang/lexicons/{LANG}.json.gz, words of {WORD_MIN}-{WORD_MAX} letters"
        out["key"]["cover"] = key_cover
        out["random_orders"]["cover"] = stats([b for _, b in rand], key_cover)
        out["one_step_orders"]["cover"] = stats([b for _, b in near], key_cover)
    return out


if __name__ == "__main__":
    got = run()
    path = HERE / "controls.json"
    if "--write" in sys.argv[1:]:
        path.write_text(json.dumps(got, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(json.dumps(got, indent=1))
    else:
        saved = json.loads(path.read_text(encoding="utf-8"))
        print(json.dumps(got, indent=1))
        print("controls.json reproduced" if saved == got else "DIFFERS from controls.json")
        sys.exit(0 if saved == got else 1)
