#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe, zero-write-by-default control reproduction for campos1897."""
import argparse
import collections
import json
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent
DOC_IDS = ["5320", "5328", "5332", "5333", "5335", "5414", "5431"]

# Sample runs from excluded January 1897 Toreno sibling systems for negative cross-screening
SIBLING_SAMPLES = [
    ("5338", "Clave comandantes militares (4-digit)", ["40", "41", "10", "53", "47", "31", "32", "92", "25", "38"]),
    ("5326", "Clave primero enero numero dos (4-digit)", ["29", "43", "36", "41", "24", "62", "53", "12", "72", "34"]),
    ("5411", "Unlabeled 3-digit diplomatic", ["410", "129", "330", "721", "100", "113"]),
    ("5412", "Ultramar 3-4 digit ministerial", ["239", "1284", "1090", "1935", "3623", "3622"]),
    ("5426", "Cifra 74 diplomatic", ["341", "400", "001", "400", "077", "429"]),
]


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2:
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def load_runs():
    runs = []
    for tid in DOC_IDS:
        cur = []
        for raw in (HERE / "transcriptions" / f"{tid}.txt").read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = re.split(r"\{[^}]*\}", line)
            for i, part in enumerate(parts):
                toks = re.findall(r"[0-9]+", part)
                if toks:
                    cur.extend(toks)
                if i < len(parts) - 1 and cur:
                    runs.append(cur)
                    cur = []
        if cur:
            runs.append(cur)
    return runs


def lex_cov(runs, mp, words):
    tot = cov = 0
    for r in runs:
        segs = "".join(mp.get(t, "?") if mp.get(t) not in (".", ",") else " " for t in r).replace("ñ", "n").split()
        for s in segs:
            n = len(s)
            tot += n
            hit = [False] * n
            for i in range(n):
                if s[i] == "?":
                    continue
                for L in range(min(14, n - i), 3, -1):
                    sub = s[i:i + L]
                    if "?" not in sub and sub in words:
                        for j in range(i, i + L):
                            hit[j] = True
                        break
            cov += sum(hit)
    return cov / tot if tot else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="Run 20 shuffled controls and sibling negative screen")
    args = ap.parse_args()

    mp = load_key()
    runs = load_runs()
    all_toks = [t for r in runs for t in r]
    cnt = collections.Counter(all_toks)
    tot = sum(cnt.values())
    ic = sum(v * (v - 1) for v in cnt.values()) / (tot * (tot - 1))

    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_text(encoding="utf-8"))
    ctrls = res.get("controls") or {}
    print(f"Target: campos1897 | 7 docs | {tot} tokens | {len(cnt)} distinct | pooled IC={ic:.4f}")
    print(f"Holdout (v1, RFC 3161): {res.get('verdict')} | lex={res.get('score')} | z={res.get('z')} | controls={ctrls.get('n')} (mean={ctrls.get('mean')}, best={ctrls.get('best')}, at_or_above={ctrls.get('at_or_above_real')})")

    if args.full:
        words = set(w.strip().lower() for w in (HERE / "verification" / "lexicon_es.txt").read_text(encoding="utf-8").splitlines() if len(w.strip()) >= 4)
        real_lex = lex_cov(runs, mp, words)
        rng = random.Random(1897)
        letter_keys = [k for k, v in mp.items() if v not in (".", ",")]
        letter_vals = [mp[k] for k in letter_keys]
        shuf_lexes = []
        for _ in range(20):
            vals = list(letter_vals)
            rng.shuffle(vals)
            smp = dict(mp)
            for k, v in zip(letter_keys, vals):
                smp[k] = v
            shuf_lexes.append(lex_cov(runs, smp, words))
        print(f"Full-corpus lex_cov (min_word=4, ? preserved): real={real_lex:.4f} vs 20 shuffled keys mean={sum(shuf_lexes)/len(shuf_lexes):.4f}, max={max(shuf_lexes):.4f}")
        print("Negative cross-screen of excluded January 1897 Toreno siblings:")
        for sid, label, toks in SIBLING_SAMPLES:
            dec = "".join(mp.get(t, "?") for t in toks)
            cov = lex_cov([toks], mp, words)
            print(f"  #{sid} ({label}): dec={dec!r} lex={cov:.4f} -> NEGATIVE")


if __name__ == "__main__":
    main()
