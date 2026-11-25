#!/usr/bin/env python3
"""Reproducible statistical validation of the 1633 Salvius-Oxenstierna two-digit key on R4339.

Uses ONLY files committed in the CypherSolver repository:
  - lang/lexicons/la.json.gz  (Latin lexicon)
  - lang/lexicons/sv.json.gz  (Swedish lexicon)
  - targets/oxenstierna1633/key.tsv
  - targets/oxenstierna1633/transcription_r4339.txt

Two tests on all 15 two-digit alphabetical cipher runs in unglossed R4339 against
1,000 exact letter-permutation nulls (seed 1633, preserving homophone blocks and nulls):
  1. Interpolated character 4-gram log-likelihood built from the distinct word types
     of lang/lexicons/la.json.gz (each lexicon type counted once to avoid Gutenberg
     header frequency skew).
  2. Exact dictionary word-match count against lang/lexicons/la.json.gz U sv.json.gz
     (normalised j->i, v/w->u).

Evaluated under both:
  A. AUTO-BLIND key: built strictly from grade=glossed rows of key.tsv (R4338+R4340 only,
     zero R4339 input) plus the deterministic rule: codes 84-99 = null, unglossed codes
     10-83 = nearest glossed neighbor within +/-2 (unassigned if none).
  B. FULL 1633 key: all letter and null rows of key.tsv (glossed + block-inferred).
"""
from __future__ import annotations

import collections
import csv
import gzip
import json
import math
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
ROOT = TARGET.parent.parent
KEY_PATH = TARGET / "key.tsv"
TX_PATH = TARGET / "transcription_r4339.txt"
LA_LEX = ROOT / "lang" / "lexicons" / "la.json.gz"
SV_LEX = ROOT / "lang" / "lexicons" / "sv.json.gz"

RUN_RE = re.compile(r"^\d{2}(?:\.\d{2})+$")
WRAP_RE = re.compile(r"<<([^>\n]+)-\n([A-Z0-9_]+\s+)-([^>\n]+)>>")
GROUP_RE = re.compile(r"<<([^>\n]+)>>")


def norm_early(word: str) -> str:
    w = word.lower().replace("j", "i").replace("v", "u").replace("w", "u")
    return re.sub(r"[^a-z]", "", w)


def extract_runs() -> list[tuple[str, list[int]]]:
    raw_tx = TX_PATH.read_text(encoding="utf-8")

    def _join_wrap(m: re.Match[str]) -> str:
        return f"<<{m.group(1).rstrip('.')}.{m.group(3).lstrip('.')}>>\n{m.group(2)}"

    joined = WRAP_RE.sub(_join_wrap, raw_tx)
    runs: list[tuple[str, list[int]]] = []
    for line in joined.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "==")):
            continue
        parts = line.split(None, 1)
        lid = parts[0]
        body = parts[1] if len(parts) > 1 else ""
        for m in GROUP_RE.finditer(body):
            g = m.group(1)
            if RUN_RE.match(g):
                runs.append((lid, [int(x) for x in g.split(".")]))
    return runs


def load_keys() -> tuple[dict[int, str], dict[int, str], dict[int, str]]:
    glossed: dict[int, str] = {}
    full: dict[int, str] = {}
    with KEY_PATH.open(encoding="utf-8") as fh:
        rows = (line for line in fh if line.strip() and not line.lstrip().startswith("#"))
        for row in csv.DictReader(rows, delimiter="\t"):
            kind = row["kind"].strip()
            if kind not in ("letter", "null"):
                continue
            code = int(row["code"].strip())
            val = "" if kind == "null" else row["value"].strip().split("/")[0]
            full[code] = val
            if row["grade"].strip() == "glossed":
                glossed[code] = val

    # Deterministic auto-blind rule from glossed rows only (zero R4339 input).
    auto_blind: dict[int, str] = dict(glossed)
    for code in range(10, 100):
        if code in auto_blind:
            continue
        if code >= 84:
            auto_blind[code] = ""
        else:
            for d in (1, 2):
                if (code - d) in glossed and glossed[code - d]:
                    auto_blind[code] = glossed[code - d]
                    break
                if (code + d) in glossed and glossed[code + d]:
                    auto_blind[code] = glossed[code + d]
                    break
    return glossed, auto_blind, full


class Char4GramLM:
    """Interpolated character 4-gram LM trained on distinct types of lang/lexicons/la.json.gz."""

    def __init__(self, lex_path: pathlib.Path) -> None:
        raw = json.load(gzip.open(lex_path, "rt", encoding="utf-8"))
        words = [norm_early(w) for w in raw if len(norm_early(w)) >= 4]
        self.c1: collections.Counter[str] = collections.Counter()
        self.c2: collections.Counter[str] = collections.Counter()
        self.c3: collections.Counter[str] = collections.Counter()
        self.c4: collections.Counter[str] = collections.Counter()
        self.n_types = len(words)
        for w in words:
            for i in range(len(w)):
                self.c1[w[i]] += 1
                if i >= 1:
                    self.c2[w[i - 1 : i + 1]] += 1
                if i >= 2:
                    self.c3[w[i - 2 : i + 1]] += 1
                if i >= 3:
                    self.c4[w[i - 3 : i + 1]] += 1
        self.n_chars = sum(self.c1.values())

    def score_word(self, word: str) -> tuple[float, int]:
        w = norm_early(word)
        if len(w) < 4:
            return 0.0, 0
        tot = 0.0
        n = 0
        for i in range(3, len(w)):
            p1 = (self.c1[w[i]] + 0.5) / (self.n_chars + 12.0)
            p2 = (self.c2[w[i - 1 : i + 1]] + 0.2) / (self.c1[w[i - 1]] + 4.8) if self.c1[w[i - 1]] else p1
            p3 = (self.c3[w[i - 2 : i + 1]] + 0.1) / (self.c2[w[i - 2 : i]] + 2.4) if self.c2[w[i - 2 : i]] else p2
            p4 = (self.c4[w[i - 3 : i + 1]] + 0.05) / (self.c3[w[i - 3 : i]] + 1.2) if self.c3[w[i - 3 : i]] else p3
            tot += math.log(0.55 * p4 + 0.25 * p3 + 0.15 * p2 + 0.05 * p1)
            n += 1
        return tot, n


def eval_key(
    kmap: dict[int, str],
    runs: list[tuple[str, list[int]]],
    lm: Char4GramLM,
    lex_union: set[str],
    drop_unmapped: bool,
) -> tuple[float, int, int]:
    tot_lp = 0.0
    tot_n = 0
    hits = 0
    for _, seq in runs:
        if drop_unmapped:
            cur: list[str] = []
            for x in seq:
                if x in kmap:
                    if kmap[x]:
                        cur.append(kmap[x])
                else:
                    if len(cur) >= 4:
                        lp, n = lm.score_word("".join(cur))
                        tot_lp += lp
                        tot_n += n
                    cur = []
            if len(cur) >= 4:
                lp, n = lm.score_word("".join(cur))
                tot_lp += lp
                tot_n += n
            if all(x in kmap for x in seq):
                w = norm_early("".join(kmap[x] for x in seq))
                if w in lex_union:
                    hits += 1
        else:
            # Break n-grams at any unmapped token so unvalued codes (e.g. 18) never span across a gap.
            cur = []
            all_mapped = True
            for x in seq:
                if x in kmap:
                    if kmap[x]:
                        cur.append(kmap[x])
                else:
                    all_mapped = False
                    if len(cur) >= 4:
                        lp, n = lm.score_word("".join(cur))
                        tot_lp += lp
                        tot_n += n
                    cur = []
            if len(cur) >= 4:
                lp, n = lm.score_word("".join(cur))
                tot_lp += lp
                tot_n += n
            if all_mapped:
                w = norm_early("".join(kmap[x] for x in seq))
                if w in lex_union:
                    hits += 1
    return tot_lp / max(tot_n, 1), tot_n, hits


def main() -> int:
    runs = extract_runs()
    glossed, auto_blind, full = load_keys()
    lm = Char4GramLM(LA_LEX)
    la_words = {norm_early(w) for w in json.load(gzip.open(LA_LEX, "rt", encoding="utf-8"))}
    sv_words = {norm_early(w) for w in json.load(gzip.open(SV_LEX, "rt", encoding="utf-8"))}
    lex_union = la_words | sv_words

    tot_toks = sum(len(seq) for _, seq in runs)
    gl_toks = sum(1 for _, seq in runs for x in seq if x in glossed)

    print(f"Training lexicon : {LA_LEX.relative_to(ROOT)} ({lm.n_types} distinct word types >= 4 chars)")
    print(f"Word-match union : la.json.gz ({len(la_words)}) U sv.json.gz ({len(sv_words)})")
    print(f"R4339 runs       : {len(runs)} runs, {tot_toks} two-digit tokens")
    print(f"Direct gloss cov : {gl_toks}/{tot_toks} tokens ({100 * gl_toks / tot_toks:.1f}%) from R4338+R4340 alone")

    real_b, n_b, hits_b = eval_key(auto_blind, runs, lm, lex_union, drop_unmapped=True)
    real_f, n_f, hits_f = eval_key(full, runs, lm, lex_union, drop_unmapped=False)

    rng = random.Random(1633)
    letters = sorted({v for v in full.values() if v})
    null_b, null_f = [], []
    null_hits_b, null_hits_f = [], []
    n_perm = 1000
    for _ in range(n_perm):
        perm = letters[:]
        rng.shuffle(perm)
        pmap = dict(zip(letters, perm))
        nk_b = {k: (pmap[v] if v in pmap else "") for k, v in auto_blind.items()}
        nk_f = {k: (pmap[v] if v else "") for k, v in full.items()}
        sb, _, hb = eval_key(nk_b, runs, lm, lex_union, drop_unmapped=True)
        sf, _, hf = eval_key(nk_f, runs, lm, lex_union, drop_unmapped=False)
        null_b.append(sb)
        null_f.append(sf)
        null_hits_b.append(hb)
        null_hits_f.append(hf)

    for label, real_sc, n_g, real_h, nlist, hlist in [
        ("AUTO-BLIND (R4338+R4340 glosses + +/-2 rule, 0 R4339 input)", real_b, n_b, hits_b, null_b, null_hits_b),
        ("FULL 1633 KEY (glossed + block-inferred, all 15 runs)", real_f, n_f, hits_f, null_f, null_hits_f),
    ]:
        mu = sum(nlist) / len(nlist)
        sd = math.sqrt(sum((x - mu) ** 2 for x in nlist) / (len(nlist) - 1))
        z = (real_sc - mu) / sd
        beats = sum(1 for x in nlist if real_sc > x)
        p = (sum(1 for x in nlist if x >= real_sc) + 1) / (len(nlist) + 1)
        print(f"\n[{label}]")
        print(f"  4-grams scored : {n_g}")
        print(f"  Real 4-gram LM : {real_sc:.4f}")
        print(f"  Null mean +/-  : {mu:.4f} +/- {sd:.4f} (max {max(nlist):.4f})")
        print(f"  Z-score        : +{z:.2f} sigma (beats {beats}/{n_perm} nulls, p = {p:.4f})")
        print(f"  Lexicon hits   : {real_h}/{len(runs)} exact matches (null mean {sum(hlist)/len(hlist):.3f}, max {max(hlist)})")

    print("\nPer-run lexicon check under FULL 1633 key:")
    for lid, seq in runs:
        if all(x in full for x in seq):
            dec = "".join(full[x] for x in seq)
            nrm = norm_early(dec)
            in_la = nrm in la_words
            in_sv = nrm in sv_words
            tag = "/".join([x for x, b in (("la", in_la), ("sv", in_sv)) if b]) or "none"
        else:
            dec = "".join(full[x] if x in full else f"[?{x}]" for x in seq)
            tag = "incomplete"
        print(f"  {lid:8s} {dec:18s} lex={tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
