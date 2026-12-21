#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe, zero-write-by-default control reproduction for ronquillo1645 (#6184)."""
import argparse
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path):
    mp = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2:
            mp[p[0].strip()] = p[1].strip()
    return mp


def load_lex(path):
    return {w.strip().lower() for w in path.read_text(encoding="utf-8").splitlines() if len(w.strip()) >= 4}


def load_tokens(path):
    runs = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        ln = raw.strip()
        if not ln or ln.startswith("#"):
            continue
        for part in re.split(r"\{[^}]*\}", ln):
            toks = [t for t in part.split() if t]
            if toks:
                runs.append(toks)
    return runs


def lex_cov(runs, mp, lex, min_w=4, min_groups=2):
    total_ch = 0
    cov_ch = 0
    for toks in runs:
        # Preserve ? gaps as hard breaks and track token index per character
        segs = []
        cur_chars = []
        cur_tidx = []
        for idx, t in enumerate(toks):
            v = mp.get(t)
            if v is None or "?" in t:
                if cur_chars:
                    segs.append(("".join(cur_chars), cur_tidx))
                    cur_chars, cur_tidx = [], []
            else:
                cl = re.sub(r"[^a-z]", "", v.lower())
                for ch in cl:
                    cur_chars.append(ch)
                    cur_tidx.append(idx)
        if cur_chars:
            segs.append(("".join(cur_chars), cur_tidx))
        for s, tidx in segs:
            n = len(s)
            if n == 0:
                continue
            total_ch += n
            mask = [False] * n
            for i in range(n):
                for j in range(i + min_w, min(n, i + 16) + 1):
                    if s[i:j] in lex and len(set(tidx[i:j])) >= min_groups:
                        for k in range(i, j):
                            mask[k] = True
            cov_ch += sum(mask)
    return cov_ch / total_ch if total_ch else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="Run 200 shuffled-key controls (default 50)")
    args = ap.parse_args()
    n_ctrl = 200 if args.full else 50
    mp = load_key(HERE / "key.tsv")
    lex = load_lex(HERE / "verification" / "lexicon_es.txt")
    runs = load_tokens(HERE / "transcriptions" / "6184.txt")
    used = sorted({t for r in runs for t in r if t in mp})
    vals = [mp[t] for t in used]
    real = lex_cov(runs, mp, lex)
    rng = random.Random(20261221)
    ctrls = []
    for _ in range(n_ctrl):
        sh = vals[:]
        rng.shuffle(sh)
        ctrls.append(lex_cov(runs, dict(zip(used, sh)), lex))
    mean = statistics.mean(ctrls)
    sd = statistics.stdev(ctrls) if len(ctrls) > 1 else 0.0
    best = max(ctrls)
    z = (real - mean) / sd if sd > 0 else 0.0
    above = sum(1 for c in ctrls if c >= real)
    print(f"ronquillo1645 controls (n={n_ctrl}): real lex_cov={real:.4f} | ctrl mean={mean:.4f}, best={best:.4f}, z={z:.2f}, above={above}/{n_ctrl}")
    assert real > best and above == 0, "Real score did not beat all shuffled controls"


if __name__ == "__main__":
    main()
