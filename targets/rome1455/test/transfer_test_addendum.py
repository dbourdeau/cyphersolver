"""Addendum 1 test: R5523 key (shape_key_R5523.tsv) on R5520 and R5541; rule A (primary) and rule C (secondary).
Run once from work/: python3 -I transfer_test_addendum.py"""
import os, sys, json, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from transfer_test import build_lm, make_scorer, load_key, load_tokens, decode

RULE_C = {"8": "e", "1": "g", "gl": "r", "gam": "t", "f": "q", "+": "g", "r": "g", "dia": "q"}


def tokens_c(path):
    toks = load_tokens(path)
    out, k = [], 0
    while k < len(toks):
        t = toks[k]
        if t == "2" and k + 1 < len(toks) and toks[k + 1] == "o":
            out.append("2o"); k += 2; continue
        if t == "dot":
            k += 1; continue
        out.append(t); k += 1
    return out


def run(name, toks, key, score, rng):
    shapes = sorted(key); vals = [key[s] for s in shapes]
    dec = decode(toks, key); s, n = score(dec)
    nulls = []
    for _ in range(1000):
        v2 = vals[:]; rng.shuffle(v2)
        nulls.append(score(decode(toks, dict(zip(shapes, v2))))[0])
    nulls.sort(); mean = sum(nulls) / 1000; sd = (sum((x - mean) ** 2 for x in nulls) / 1000) ** .5
    return dec, {"signs": len(toks), "known_share": round(1 - dec.count("?") / max(1, len(dec)), 3), "score": round(s, 4),
                 "scored_letters": n, "null_mean": round(mean, 4), "null_max": round(nulls[-1], 4), "null_sd": round(sd, 4),
                 "z": round((s - mean) / sd, 2), "rank_above": sum(1 for x in nulls if s > x)}


def main():
    os.chdir(HERE)
    rng = random.Random(20261209)
    c, c3 = build_lm(); score = make_scorer(c, c3)
    keyA = load_key("shape_key_R5523.tsv")
    keyC = dict(keyA); keyC.update(RULE_C); keyC["2o"] = "u"
    res = {}
    letters = {"R5523_control": "blind/R5523_blind.txt", "R5520": "R5520_settled.txt", "R5541": "R5541_settled.txt"}
    for rule, key, tk in (("A", keyA, load_tokens), ("C", keyC, tokens_c)):
        for name, path in letters.items():
            dec, r = run(name, tk(path), key, score, rng)
            res[f"{rule}:{name}"] = r
            open(f"decode_{rule}_{name}_add1.txt", "w").write(dec + "\n")
        ctl = res[f"{rule}:R5523_control"]
        for name in ("R5520", "R5541"):
            r = res[f"{rule}:{name}"]
            r["half_gap_mark"] = round(r["null_mean"] + 0.5 * (ctl["score"] - ctl["null_mean"]), 4)
            r["pass_beats_all_1000"] = r["rank_above"] == 1000
            r["pass_half_control_gap"] = r["score"] >= r["half_gap_mark"]
            r["statistical_pass"] = r["pass_beats_all_1000"] and r["pass_half_control_gap"]
    json.dump(res, open("RESULT_add1.json", "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
