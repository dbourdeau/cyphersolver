#!/usr/bin/env python3
"""Reproduce structural statistics, verbatim holdout v1 summary, post-hoc key-permutation baseline (n_perm=1000),
and genuine equal-effort shuffled-ciphertext refit controls (n_ctrl=20) for nauplion1825 (#11882).
Pure Python stdlib; reads only relative bundled files; zero disk writes unless --out-json is passed.
"""
import argparse
import collections
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))


def load_transcription():
    words = []
    carry = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            _, rest = line.split(": ", 1)
            for grp in rest.split("|"):
                grp = grp.strip()
                if not grp or grp.startswith("{"):
                    continue
                wrap = grp.endswith(" -")
                core = grp[:-2].strip() if wrap else grp
                toks = core.split()
                if toks == ["PI3"]:
                    continue
                if carry:
                    toks = carry + toks
                    carry = []
                if wrap:
                    carry = toks
                else:
                    words.append(toks)
    if carry:
        words.append(carry)
    return words


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("token\t"):
                continue
            tok, gr, asc, st, _ = line.split("\t")
            key[tok] = asc
    return key


def load_lexicon():
    lex = set()
    p = os.path.join(HERE, "verification", "lexicon_v1.txt")
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            w = line.strip()
            if w and not w.startswith("#"):
                lex.add(w)
    return lex


def build_bigram_lm(lex):
    bg = collections.Counter()
    for w in lex:
        s = " " + w + " "
        for i in range(len(s) - 1):
            bg[s[i:i + 2]] += 1
    tot = sum(bg.values()) + 0.5 * 700
    logbg = {k: math.log((v + 0.5) / tot) for k, v in bg.items()}
    floor = math.log(0.5 / tot)
    return logbg, floor


def lex_hits(words, key, lex):
    hits = 0
    for w in words:
        dec = "".join(key.get(t, "") for t in w if key.get(t) not in ("?", "-", None))
        if len(dec) >= 2 and dec in lex:
            hits += 1
    return hits


def fit_stream(words, single_toks, single_vals, fixed_map, lex, logbg, floor, rng, restarts=3, steps=900):
    """Equal-effort simulated-annealing refit on a word stream (identical budget for real & shuffled streams)."""
    n_tok = len(single_toks)
    best_lex_hits = 0

    def obj(mp):
        sc = 0.0
        lh = 0
        for w in words:
            dec = "".join(mp[t] for t in w)
            if len(dec) >= 2 and dec in lex:
                sc += 4.0 * len(dec)
                lh += 1
            s = " " + dec + " "
            for i in range(len(s) - 1):
                sc += logbg.get(s[i:i + 2], floor)
        return sc, lh

    for _ in range(restarts):
        vals = single_vals[:]
        rng.shuffle(vals)
        mp = dict(fixed_map)
        for t, v in zip(single_toks, vals):
            mp[t] = v
        cur_sc, cur_lh = obj(mp)
        if cur_lh > best_lex_hits:
            best_lex_hits = cur_lh
        for st in range(steps):
            T = 4.0 * ((0.08 / 4.0) ** (st / steps))
            i, j = rng.sample(range(n_tok), 2)
            t1, t2 = single_toks[i], single_toks[j]
            mp[t1], mp[t2] = mp[t2], mp[t1]
            new_sc, new_lh = obj(mp)
            if new_sc >= cur_sc or rng.random() < math.exp((new_sc - cur_sc) / T):
                cur_sc, cur_lh = new_sc, new_lh
                if cur_lh > best_lex_hits:
                    best_lex_hits = cur_lh
            else:
                mp[t1], mp[t2] = mp[t2], mp[t1]
    return best_lex_hits / len(words) if words else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--out-json", default=None)
    args = ap.parse_args()

    words = load_transcription()
    key = load_key()
    lex = load_lexicon()
    all_toks = [t for w in words for t in w]
    cnt = collections.Counter(all_toks)
    n = len(all_toks)
    ic = sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1)) if n > 1 else 0.0

    # (a) Post-hoc random key-permutation baseline (n_perm=1000)
    real_hits = lex_hits(words, key, lex)
    real_rate = real_hits / len(words)
    rng_perm = random.Random(11882)
    n_perm = 1000
    letter_toks = [t for t, v in key.items() if v not in ("?", "-")]
    letter_vals = [key[t] for t in letter_toks]
    perm_scores = []
    for _ in range(n_perm):
        p = letter_vals[:]
        rng_perm.shuffle(p)
        ck = dict(zip(letter_toks, p))
        ck["PI3"] = "-"
        perm_scores.append(lex_hits(words, ck, lex) / len(words))
    p_mean = sum(perm_scores) / n_perm
    p_sd = math.sqrt(sum((x - p_mean) ** 2 for x in perm_scores) / n_perm) or 1e-9
    p_at_or_above = sum(1 for x in perm_scores if x >= real_rate)

    # (b) Genuine equal-effort shuffled-ciphertext refit control (n_ctrl=20)
    logbg, floor = build_bigram_lm(lex)
    single_toks = [t for t, v in key.items() if len(v) == 1 and v not in ("?", "-")]
    single_vals = [key[t] for t in single_toks]
    fixed_map = {t: v for t, v in key.items() if t not in single_toks}
    rng_fit = random.Random(11882)
    fit_real = fit_stream(words, single_toks, single_vals, fixed_map, lex, logbg, floor, rng_fit)
    n_ctrl = 20
    fit_ctrls = []
    word_lens = [len(w) for w in words]
    for _ in range(n_ctrl):
        shuf = all_toks[:]
        rng_fit.shuffle(shuf)
        cwords, pos = [], 0
        for wl in word_lens:
            cwords.append(shuf[pos:pos + wl])
            pos += wl
        fit_ctrls.append(fit_stream(cwords, single_toks, single_vals, fixed_map, lex, logbg, floor, rng_fit))
    f_mean = sum(fit_ctrls) / n_ctrl
    f_sd = math.sqrt(sum((x - f_mean) ** 2 for x in fit_ctrls) / n_ctrl) or 1e-9
    f_at_or_above = sum(1 for x in fit_ctrls if x >= fit_real)

    res_v1 = json.load(open(os.path.join(HERE, "verification", "RESULT_v1.json"), encoding="utf-8"))
    summary = {
        "target": "nauplion1825",
        "catalogue_id": 11882,
        "cipher_words": len(words),
        "letter_tokens": n,
        "unigram_ic": round(ic, 4),
        "post_hoc_key_permutation_baseline": {
            "n_perm": n_perm,
            "real_lex_hits": real_hits,
            "cipher_words": len(words),
            "real_lex_rate": round(real_rate, 4),
            "perm_mean": round(p_mean, 4),
            "perm_sd": round(p_sd, 4),
            "perm_max": round(max(perm_scores), 4),
            "at_or_above_real": p_at_or_above,
        },
        "equal_effort_shuffled_refit": {
            "n_ctrl": n_ctrl,
            "restarts": 3,
            "steps": 900,
            "fit_real_lex": round(fit_real, 4),
            "fit_ctrl_mean": round(f_mean, 4),
            "fit_ctrl_sd": round(f_sd, 4),
            "fit_ctrl_max": round(max(fit_ctrls), 4),
            "at_or_above_fit": f_at_or_above,
        },
        "holdout_v1": {
            "verdict": res_v1.get("verdict"),
            "score": res_v1.get("score"),
            "z": res_v1.get("z"),
            "p_empirical": res_v1.get("p_empirical"),
        },
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    if args.out_json:
        with open(args.out_json, "w", encoding="utf-8", newline="\n") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
            f.write("\n")
    if args.verify:
        assert p_at_or_above == 0, f"Post-hoc permutation baseline failed: {p_at_or_above}"
        assert fit_real > f_mean, f"Equal-effort refit did not beat control mean: {fit_real} <= {f_mean}"
        assert res_v1.get("verdict") == "NOT VALIDATED"
        assert res_v1.get("z") == 4.16
        print("VERIFY: OK")


if __name__ == "__main__":
    main()
