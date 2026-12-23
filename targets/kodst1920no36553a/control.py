#!/usr/bin/env python3
"""5,000-trial statistical controls for kodst1920no36553a (Catalogue #6562)."""
import gzip
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO))
from lang import lm  # noqa: E402


def load_disjoint_pl_lexicon():
    lex_path = REPO / "lang" / "lexicons" / "pl.json.gz"
    with gzip.open(lex_path, "rt", encoding="utf-8") as fh:
        pl_lex = json.load(fh)
    tot = sum(pl_lex.values()) or 1
    log_pl = {w: math.log(cnt / tot) for w, cnt in pl_lex.items()}
    return len(pl_lex), log_pl


def load_confirmed_kodst_ab():
    ab_vals = {}
    ab_cuts = {}
    disputed = {"9588", "1016", "5763", "4683"}
    with open(REPO / "targets" / "kodst1920" / "key.tsv", encoding="utf-8") as fh:
        header = None
        for line in fh:
            if line.startswith("#"):
                continue
            ps = line.rstrip("\n").split("\t")
            if header is None:
                header = ps
                continue
            u = ps[0].strip()
            v = ps[1].strip() if len(ps) > 1 else ""
            g = ps[2].strip() if len(ps) > 2 else ""
            if len(u) == 4 and u.isdigit() and v and g in ("A", "B") and u not in disputed:
                if v.startswith("^") and v[1:].isdigit():
                    ab_cuts[u] = int(v[1:])
                else:
                    ab_vals[u] = v
    return ab_vals, ab_cuts


def viterbi_matched_chars(raw_text: str, log_pl: dict) -> int:
    normed = lm.norm(raw_text, "early")
    joined = "".join(r for r in normed.split() if r)
    if not joined:
        return 0
    n = len(joined)
    best = [0.0] + [-1e18] * n
    matched = [0] * (n + 1)
    for i in range(1, n + 1):
        if best[i - 1] - 11.5 > best[i]:
            best[i] = best[i - 1] - 11.5
            matched[i] = matched[i - 1]
        for j in range(max(0, i - 18), i):
            w = joined[j:i]
            if w in log_pl and len(w) >= 2:
                sc = best[j] + log_pl[w] + 2.5 * len(w)
                if sc > best[i]:
                    best[i] = sc
                    matched[i] = matched[j] + len(w)
    return matched[n]


def decode_with_perms(seg_perms, ab_vals, ab_cuts) -> str:
    pieces = []
    for p_arr, units in seg_perms:
        for cu in units:
            if "?" in cu or len(cu) != 4:
                pieces.append(" ")
                continue
            mu = f"{p_arr[int(cu[0])]}{p_arr[int(cu[1])]}{p_arr[int(cu[2])]}{p_arr[int(cu[3])]}"
            if mu in ab_cuts:
                cut_n = ab_cuts[mu]
                if pieces and pieces[-1].strip() and any(c.isalpha() for c in pieces[-1]):
                    pieces[-1] = pieces[-1][:cut_n]
            elif mu in ab_vals:
                pieces.append(ab_vals[mu])
            else:
                pieces.append(" ")
    return "".join(pieces)


def main():
    n_lex, log_pl = load_disjoint_pl_lexicon()
    ab_vals, ab_cuts = load_confirmed_kodst_ab()
    meta = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    toks = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())

    packing = meta.get("packing", "4digit")
    seg_perms = []
    for seg_info in meta["segments"]:
        pa = [int(x) for x in seg_info["perm"]]
        rseg = toks[seg_info["token_start"] : seg_info["token_end"]]
        if packing == "5digit":
            norm_seg = [("?" + g if len(g) == 4 and "?" not in g and gi < len(rseg) - 1 else g) for gi, g in enumerate(rseg)]
            stream = "".join(norm_seg)
            r4 = [stream[i : i + 4] for i in range(0, len(stream) - 3, 4)]
        else:
            r4 = rseg
        seg_perms.append((pa, r4))

    real_score = viterbi_matched_chars(decode_with_perms(seg_perms, ab_vals, ab_cuts), log_pl)

    rng = random.Random(20261223 + 6562)
    digits10 = list(range(10))

    # Control 1: 5,000 random 10-digit substitution permutations
    null1 = []
    exc1 = 0
    for _ in range(5000):
        tsp = []
        for pa, us in seg_perms:
            rp = digits10[:]
            rng.shuffle(rp)
            if rp == pa:
                rp[0], rp[1] = rp[1], rp[0]
            tsp.append((rp, us))
        mc = viterbi_matched_chars(decode_with_perms(tsp, ab_vals, ab_cuts), log_pl)
        null1.append(mc)
        if mc >= real_score:
            exc1 += 1
    m1 = sum(null1) / len(null1)
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in null1) / len(null1)) or 1e-9
    z1 = (real_score - m1) / sd1

    # Control 2: 5,000 random digit-stream shuffles under recovered permutation(s)
    null2 = []
    exc2 = 0
    for _ in range(5000):
        tsp = []
        for pa, us in seg_perms:
            clean_us = [u for u in us if "?" not in u and len(u) == 4]
            chars = list("".join(clean_us))
            rng.shuffle(chars)
            shuf_us = ["".join(chars[i : i + 4]) for i in range(0, len(chars), 4)]
            tsp.append((pa, shuf_us))
        mc = viterbi_matched_chars(decode_with_perms(tsp, ab_vals, ab_cuts), log_pl)
        null2.append(mc)
        if mc >= real_score:
            exc2 += 1
    m2 = sum(null2) / len(null2)
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in null2) / len(null2)) or 1e-9
    z2 = (real_score - m2) / sd2

    print(f"kodst1920no36553a (cat #6562) 5,000-trial controls against disjoint lang/lexicons/pl.json.gz ({n_lex} words):")
    print(f"  Real matched Polish lexicon chars (Grade A/B only): {real_score}")
    print(f"  Control 1 (5,000 random 10-digit keys): mean={m1:.2f}, sd={sd1:.2f}, z={z1:.2f}, exceedances={exc1}/5000")
    print(f"  Control 2 (5,000 random digit shuffles): mean={m2:.2f}, sd={sd2:.2f}, z={z2:.2f}, exceedances={exc2}/5000")
    if exc1 > 0 or exc2 > 0 or z1 < 3.5 or z2 < 3.5:
        print("  verdict: FAIL")
        sys.exit(1)
    print("  verdict: PASS")


if __name__ == "__main__":
    main()
