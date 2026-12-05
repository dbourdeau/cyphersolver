#!/usr/bin/env python3
"""Test A: blind statistical test on Brice Dudout's untouched dudout/frozen/R849*_chiffre.tsv.

Uses ONLY committed repository files:
  - lang/lm.py (DenseLM order-5 absolute-discounting model, spaces=False, early-modern 24-letter alphabet)
  - lang/lexicons/en.json.gz (committed English period lexicon, 29,657 types, 3,274,704 tokens)
  - targets/cobham1588/prabal_addendum/key.tsv
  - targets/cobham1588/dudout/frozen/R849*_chiffre.tsv (untouched; first choice taken for every {a|b})

Provenance of the originally frozen key in prabal-rje/branicki-1757:
  - Commit    : b647718bcd3a8b373ccdddecad6a2e6afee02811
  - Timestamp : 2026-11-23T22:19:06-05:00
  - File      : cobham-1588/key.tsv
  - SHA-256   : 01de18106b3c8b1e1897bbebd0f54b3c68b65637c29f68c87f15d57cf0c75d6a

Usage:
    python3 targets/cobham1588/prabal_addendum/scripts/test_a_dudout_frozen.py
"""
import gzip
import hashlib
import json
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
TARGET = ADDENDUM.parent
ROOT = TARGET.parent.parent
FROZEN = TARGET / 'dudout' / 'frozen'
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

RECORDS = ('R8490', 'R8492', 'R8495', 'R8496')
TOKEN_RE = re.compile(r'\{[^}]*\}|·[^·\s]+·|\S+')
BRANICKI_COMMIT = 'b647718bcd3a8b373ccdddecad6a2e6afee02811'
BRANICKI_DATE = '2026-11-23T22:19:06-05:00'
BRANICKI_KEY_SHA256 = '01de18106b3c8b1e1897bbebd0f54b3c68b65637c29f68c87f15d57cf0c75d6a'


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_repo_lm(order=5, sample_words=400000, seed=1588):
    lex = json.load(gzip.open(ROOT / 'lang' / 'lexicons' / 'en.json.gz', 'rt', encoding='utf-8'))
    items = sorted(lex.items())
    vocab = [w for w, _ in items]
    weights = [c for _, c in items]
    rng = random.Random(seed)
    stream = ''.join(rng.choices(vocab, weights=weights, k=sample_words))
    alpha = lm.alphabet('early', spaces=False)
    return lm.DenseLM.build(stream, order=order, alpha=alpha), alpha


def load_key_early(path: pathlib.Path):
    km = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or (line.startswith('#') and '\t' not in line) or line.startswith('sign\t'):
            continue
        cols = line.split('\t')
        sign, _glyph, value = cols[0], cols[1], cols[2]
        if sign.endswith('_code') or value == 'open':
            continue
        vals = []
        for v in value.split(','):
            c = lm.norm(v.strip(), 'early', spaces=False)
            if c and c not in vals:
                vals.append(c)
        if vals:
            km[sign] = vals
    return km


def parse_tokens(path: pathlib.Path, rec: str):
    toks = []
    hdr = None
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):
            continue
        cols = line.split('\t')
        if hdr is None:
            hdr = cols
            ci = hdr.index('chiffre')
            continue
        pid, ch = cols[0], cols[ci]
        for i, t in enumerate(TOKEN_RE.findall(ch)):
            if t in ('|', '·', '◻') or (t.startswith('·') and t.endswith('·')):
                continue
            if t.isdigit() and (len(t) > 1 or (rec == 'R8490' and pid == 'C05' and i == 0 and t == '7')):
                continue
            if t.startswith('{') and t.endswith('}'):
                t = t[1:-1].split('|')[0]
            toks.append(t)
    return toks


def viterbi_order5(toks, key_map, model, beam=48):
    A = model.A
    lp5 = model.lp
    idx = model.index
    cands = []
    for t in toks:
        if t in key_map:
            opts = [idx[c] for c in key_map[t] if c in idx]
            if opts:
                cands.append(opts)
    if len(cands) < 5:
        return -10.0, 0
    states = {(): 0.0}
    for pos in range(4):
        nxt = {}
        for ctx, sc in states.items():
            for ch in cands[pos]:
                nxt[ctx + (ch,)] = sc
        states = dict(list(nxt.items())[:beam]) if len(nxt) > beam else nxt
    for pos in range(4, len(cands)):
        nxt = {}
        opts = cands[pos]
        for ctx, sc in states.items():
            base = (((ctx[0] * A + ctx[1]) * A + ctx[2]) * A + ctx[3]) * A
            for ch in opts:
                nsc = sc + float(lp5[base + ch])
                nctx = (ctx[1], ctx[2], ctx[3], ch)
                if nctx not in nxt or nsc > nxt[nctx]:
                    nxt[nctx] = nsc
        if len(nxt) > beam:
            states = dict(sorted(nxt.items(), key=lambda kv: kv[1], reverse=True)[:beam])
        else:
            states = nxt
    best = max(states.values())
    n5 = len(cands) - 4
    return best / n5, n5


def run_nulls(toks, key_map, model, alpha, n_perm=1000, n_shuf=200, seed=2026):
    rng = random.Random(seed)
    letters = list(alpha)
    perm_scores = []
    for _ in range(n_perm):
        p = letters[:]
        rng.shuffle(p)
        pm = dict(zip(letters, p))
        nk = {k: [pm[c] for c in v] for k, v in key_map.items()}
        sc, _ = viterbi_order5(toks, nk, model, beam=12)
        perm_scores.append(sc)
    shuf_scores = []
    for _ in range(n_shuf):
        st = toks[:]
        rng.shuffle(st)
        sc, _ = viterbi_order5(st, key_map, model, beam=16)
        shuf_scores.append(sc)
    return perm_scores, shuf_scores


def summarize(real, xs):
    mu = sum(xs) / len(xs)
    sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs))
    z = (real - mu) / sd if sd > 0 else 0.0
    beats = sum(1 for x in xs if real > x)
    return mu, sd, max(xs), z, beats, len(xs)


def main():
    key_path = ADDENDUM / 'key.tsv'
    print('=== TEST A: BLIND EVALUATION ON UNTOUCHED dudout/frozen/R849*_chiffre.tsv ===')
    print(f'Original branicki-1757 frozen key : commit {BRANICKI_COMMIT} ({BRANICKI_DATE})')
    print(f'Original branicki-1757 key SHA-256: {BRANICKI_KEY_SHA256}')
    print(f'Addendum key.tsv SHA-256          : {sha256_file(key_path)}')
    print(f'Repo lexicon SHA-256              : {sha256_file(ROOT / "lang" / "lexicons" / "en.json.gz")}')

    model, alpha = build_repo_lm(order=5, sample_words=400000, seed=1588)
    key_strict = load_key_early(key_path)

    # Baseline key before R8493 f.89r T=e and R8495 n=s/t and L=l/p unification
    key_base = dict(key_strict)
    key_base['T'] = ['t']
    key_base['L'] = ['l']
    key_base['r'] = ['a']
    key_base.pop('n', None)

    # Diagnostic key mapping May/June Y -> m (pending @bdudout confirmation of #921 Q1)
    key_y_as_m = dict(key_strict)
    key_y_as_m['Y'] = ['m']

    streams = {}
    all_toks = []
    print('\nPer-letter order-5 log-prob/char (unspaced early-modern English LM from lang/lexicons/en.json.gz):')
    print(f'{"Record":8s} {"5-grams":>7s} {"Baseline":>10s} {"key.tsv(Y=ry)":>14s} {"Gain":>9s} {"key(Y->m)":>11s} {"Gain":>9s}')
    for rec in RECORDS:
        ts = parse_tokens(FROZEN / f'{rec}_chiffre.tsv', rec)
        streams[rec] = ts
        all_toks.extend(ts)
        s_base, n_base = viterbi_order5(ts, key_base, model, beam=48)
        s_str, n_str = viterbi_order5(ts, key_strict, model, beam=48)
        s_ym, _ = viterbi_order5(ts, key_y_as_m, model, beam=48)
        print(f'{rec:8s} {n_str:7d} {s_base:10.4f} {s_str:14.4f} {s_str - s_base:+9.4f} {s_ym:11.4f} {s_ym - s_base:+9.4f}')

    p_base, _ = viterbi_order5(all_toks, key_base, model, beam=48)
    p_str, n_all = viterbi_order5(all_toks, key_strict, model, beam=48)
    p_ym, _ = viterbi_order5(all_toks, key_y_as_m, model, beam=48)
    print(f'{"POOLED":8s} {n_all:7d} {p_base:10.4f} {p_str:14.4f} {p_str - p_base:+9.4f} {p_ym:11.4f} {p_ym - p_base:+9.4f}')

    print('\nMonte Carlo controls (1,000 polyphony-matched alphabet permutations + 200 ciphertext shuffles):')
    for label, score, km in [
        ('key.tsv strictly (Y=r/y kept)', p_str, key_strict),
        ('key.tsv with May/June Y->m', p_ym, key_y_as_m),
    ]:
        perm_s, shuf_s = run_nulls(all_toks, km, model, alpha, n_perm=1000, n_shuf=200, seed=2026)
        pmu, psd, pmax, pz, pbeats, pn = summarize(score, perm_s)
        smu, ssd, smax, sz, sbeats, sn = summarize(score, shuf_s)
        print(f'  [{label}] real = {score:.4f}')
        print(f'    1,000 alphabet permutations: mean {pmu:.4f} +/- {psd:.4f}, max {pmax:.4f}, Z = {pz:+.2f}, beats {pbeats}/{pn}')
        print(f'      200 ciphertext shuffles  : mean {smu:.4f} +/- {ssd:.4f}, max {smax:.4f}, Z = {sz:+.2f}, beats {sbeats}/{sn}')


if __name__ == '__main__':
    main()
