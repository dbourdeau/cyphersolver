#!/usr/bin/env python3
"""Deterministic replay and matched-control verification for targets/wrangel1648."""
from __future__ import annotations

import gzip
import json
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    kv: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            kv[parts[0].strip()] = parts[1].strip()
    return kv


def load_de_lexicon() -> set[str]:
    p = ROOT / "lang" / "lexicons" / "de.json.gz"
    raw = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    words = raw.keys() if isinstance(raw, dict) else raw
    return {w.lower() for w in words if isinstance(w, str) and len(w) >= 4}


def word_hit_share(text: str, lex: set[str]) -> float:
    s = re.sub(r"[^a-zäöüß]", "", text.lower())
    n = len(s)
    if n < 10:
        return 0.0
    covered = bytearray(n)
    for l in range(4, min(14, n + 1)):
        for i in range(0, n - l + 1):
            if s[i : i + l] in lex:
                for p in range(i, i + l):
                    covered[p] = 1
    return sum(covered) / n


def main() -> int:
    kv = load_key(HERE / "key.tsv")
    lines = [ln for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    toks_all: list[str] = []
    mapped = 0
    out_lines = ["# Deterministic mechanical decryption of transcription.txt using key.tsv", ""]
    for ln in lines:
        lid, body = ln.split("\t", 1)
        toks = body.split()
        dec = []
        for t in toks:
            toks_all.append(t)
            if t in kv:
                mapped += 1
                dec.append(kv[t])
            else:
                dec.append(f"[{t}]")
        out_lines.append(f"{lid}\t{''.join(dec)}")
    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    uniq = sorted(set(toks_all))
    print(f"Key codes: {len(kv)} | Tokens: {mapped}/{len(toks_all)} ({mapped/len(toks_all):.2%}) mapped | Distinct in blocks: {len(uniq)}")
    assert len(kv) == 352
    assert mapped == 256 and len(toks_all) == 256

    # Matched-control lexical check against repo lang/lexicons/de.json.gz
    lex = load_de_lexicon()
    real_s = "".join(kv[t] for t in toks_all if t in kv)
    real_cov = word_hit_share(real_s, lex)
    u_map = [t for t in uniq if t in kv]
    vals = [kv[t] for t in u_map]
    rng = random.Random(1648)
    ctrls = []
    for _ in range(200):
        sh = list(vals)
        rng.shuffle(sh)
        mp = dict(zip(u_map, sh))
        s = "".join(mp[t] for t in toks_all if t in mp)
        ctrls.append(word_hit_share(s, lex))
    mean_c = statistics.mean(ctrls)
    sd_c = max(1e-6, statistics.stdev(ctrls))
    z = (real_cov - mean_c) / sd_c
    ge = sum(1 for x in ctrls if x >= real_cov)
    print(f"DE LEXICON COVERAGE ({mapped} mapped tokens, {len(real_s)} chars): real={real_cov:.4f} vs 200 shuffled controls mean={mean_c:.4f} sd={sd_c:.4f} max={max(ctrls):.4f} ({ge}/200 >= real, z=+{z:.2f})")
    assert real_cov >= 0.70 and ge == 0
    print("verify_replay.py: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
