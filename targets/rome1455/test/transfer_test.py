"""Frozen transfer test: Prabal Gupta's R5523 key (as a shape key, shape_key_R5523.tsv) applied unchanged to the
settled transcriptions of R5535 and R5537. See PROTOCOL.md. Run:  python3 -I transfer_test.py  (from work/).
Deterministic: seed 20261209."""
import re, csv, math, random, json, unicodedata, collections, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = [os.path.join(HERE, "corpus", "morosini1588_plain.txt"),  # shipped copy: lines 7-8 differ from the frozen file
          os.path.join(HERE, "corpus", "manzoni_promessi_sposi.txt")]  # (local absolute paths there); see test/README.md
VARIANTS_B = {"mi": "m", "mb": "m", "piu": "pi", "btu": "bt", "3du": "3d", "eqd": "dvt", "q^": "q", "eq2d": "dvt"}


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = t.replace("j", "i").replace("v", "u").replace("y", "i").replace("k", "c").replace("w", "u")
    return re.sub("[^a-z]", "", t)


def build_lm(n=4):
    c = collections.Counter(); c3 = collections.Counter()
    for f in CORPUS:
        s = norm(open(f, encoding="utf8", errors="ignore").read())
        for i in range(len(s) - n + 1):
            c[s[i:i + n]] += 1; c3[s[i:i + n - 1]] += 1
    return c, c3


def make_scorer(c, c3, alpha=0.01, V=23):
    def lp(g):
        return math.log((c[g] + alpha) / (c3[g[:-1]] + alpha * V))
    def score(text):
        # mean conditional log prob per letter over runs of known letters (runs broken by '?')
        tot = n = 0
        for run in text.split("?"):
            for i in range(3, len(run)):
                tot += lp(run[i - 3:i + 1]); n += 1
        return tot / n if n else float("nan"), n
    return score


def load_key(path):
    return {r["shape"]: r["value_majority"] for r in csv.DictReader(open(path), delimiter="\t")}


def load_tokens(path, drop=("sl",)):
    toks = []
    for ln in open(path):
        if not ln.startswith("L"):
            continue
        rest = re.sub(r"\{[^}]*\}", "", ln.split(" ", 1)[1])
        for x in rest.split():
            if x == "|":
                continue
            x = x.rstrip("?") if x != "?" else x
            if x in drop:
                continue
            toks.append(x)
    return toks


def decode(toks, key, variants=None):
    out = []
    for t in toks:
        if variants and t in variants:
            t = variants[t]
        v = key.get(t, "?")
        out.append(v if v not in ("·", "?", "") else "?")
    return "".join(out)


def main():
    os.chdir(HERE)
    random.seed(20261209)
    c, c3 = build_lm(); score = make_scorer(c, c3)
    key = load_key("shape_key_R5523.tsv")
    shapes = sorted(key); vals = [key[s] for s in shapes]
    res = {"key_sha_source": "shape_key_R5523.tsv"}
    letters = {"R5523_control": "blind/R5523_blind.txt", "R5535": "R5535_settled.txt", "R5537": "R5537_settled.txt"}
    for rule, var in (("A", None), ("B", VARIANTS_B)):
        for name, path in letters.items():
            toks = load_tokens(path)
            dec = decode(toks, key, var)
            s, n = score(dec)
            nulls = []
            for _ in range(1000):
                v2 = vals[:]; random.shuffle(v2)
                k2 = dict(zip(shapes, v2))
                nulls.append(score(decode(toks, k2, var))[0])
            nulls.sort()
            mean = sum(nulls) / len(nulls); sd = (sum((x - mean) ** 2 for x in nulls) / len(nulls)) ** 0.5
            res[f"{rule}:{name}"] = {"signs": len(toks), "known_share": round(1 - dec.count("?") / len(dec), 3),
                                    "score": round(s, 4), "scored_letters": n, "null_max": round(nulls[-1], 4),
                                    "null_mean": round(mean, 4), "null_sd": round(sd, 4),
                                    "z": round((s - mean) / sd, 2), "rank_above": sum(1 for x in nulls if s > x)}
            with open(f"decode_{rule}_{name}.txt", "w") as f:
                f.write(dec + "\n")
    ctl = res["A:R5523_control"]
    for name in ("R5535", "R5537"):
        r = res[f"A:{name}"]
        half = r["null_mean"] + 0.5 * (ctl["score"] - ctl["null_mean"])
        r["pass_beats_all_1000"] = r["rank_above"] == 1000
        r["pass_half_control_gap"] = r["score"] >= half
        r["half_gap_mark"] = round(half, 4)
        r["statistical_pass"] = r["pass_beats_all_1000"] and r["pass_half_control_gap"]
    json.dump(res, open("RESULT_v1.json", "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
