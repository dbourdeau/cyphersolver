"""Offline zero-crib exact-CSP solver and statistical controls for wells1871 (cat. 11890).

Tests on the 7 distinct core dictionary words (>=3 letters: W1 sister, W3 sealed, W5/W8 she,
W6 her, W7 health, W10 entire, W11 secret; 36 unique-word tokens, 11 distinct cipher signs):
1. Exhaustive zero-crib bijective CSP over lang/lexicons/en.json.gz (29,657 words).
2. Shuffled-ciphertext CSP null (1,000 random token-multiset permutations preserving word lengths).
3. Split-half held-out cross-validation: Page 2 core (W1, W3) vs Page 3 core (W5, W6, W7, W10, W11).
4. Random-key control (10,000 random 11-letter bijections on the 7 core words): exact lexicon word
   hits and character-bigram log-probability z-scores.
"""
from __future__ import annotations

import gzip
import json
import math
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPO = HERE.parent.parent


def load_words() -> dict[str, list[str]]:
    out = {}
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('W') and ':' in line:
            label, rhs = line.split(':', 1)
            out[label.strip()] = ['X' if t == 'x' else t for t in rhs.strip().split()]
    return out


def load_key() -> dict[str, str]:
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        if line.strip():
            parts = line.split('\t')
            key[parts[0]] = parts[1]
    return key


def pattern(seq) -> tuple[int, ...]:
    mp = {}
    return tuple(mp.setdefault(x, len(mp)) for x in seq)


def load_lexicon() -> tuple[set[str], dict[tuple[int, tuple[int, ...]], list[str]], dict[str, float]]:
    raw = gzip.decompress((REPO / 'lang' / 'lexicons' / 'en.json.gz').read_bytes()).decode('utf-8')
    data = json.loads(raw)
    words = sorted({w.lower() for w in data.keys() if w.isalpha()})
    by_pat: dict[tuple[int, tuple[int, ...]], list[str]] = {}
    bg_counts: Counter[str] = Counter()
    for w in words:
        by_pat.setdefault((len(w), pattern(w)), []).append(w)
        padded = f'^{w}$'
        for i in range(len(padded) - 1):
            bg_counts[padded[i:i + 2]] += 1
    total = sum(bg_counts.values()) + 28 * 28
    bg_logp = {a + b: math.log((bg_counts[a + b] + 1) / total)
               for a in '^abcdefghijklmnopqrstuvwxyz' for b in 'abcdefghijklmnopqrstuvwxyz$'}
    return set(words), by_pat, bg_logp


def solve_csp(wt: list[list[str]], by_pat: dict[tuple[int, tuple[int, ...]], list[str]],
              fixed: dict[str, str] | None = None, limit: int = 50) -> list[list[str]]:
    fixed = dict(fixed or {})
    inv_fixed = {v: k for k, v in fixed.items()}
    cands = []
    for toks in wt:
        base = by_pat.get((len(toks), pattern(toks)), ())
        if not fixed:
            cands.append(base)
        else:
            wlist = []
            for w in base:
                ok = True
                for t, ch in zip(toks, w):
                    if t in fixed and fixed[t] != ch:
                        ok = False; break
                    if ch in inv_fixed and inv_fixed[ch] != t:
                        ok = False; break
                if ok:
                    wlist.append(w)
            cands.append(wlist)
    if any(len(c) == 0 for c in cands):
        return []
    order = sorted(range(len(wt)), key=lambda i: len(cands[i]))
    sols: list[list[str]] = []

    def bt(idx: int, s2p: dict[str, str], p2s: dict[str, str], ch: dict[int, str]) -> None:
        if len(sols) >= limit:
            return
        if idx == len(order):
            sols.append([ch[i] for i in range(len(wt))])
            return
        wi = order[idx]
        toks = wt[wi]
        for w in cands[wi]:
            ok = True; add = []
            for t, c in zip(toks, w):
                if t in s2p:
                    if s2p[t] != c:
                        ok = False; break
                else:
                    if c in p2s:
                        ok = False; break
                    s2p[t] = c; p2s[c] = t; add.append((t, c))
            if ok:
                ch[wi] = w
                bt(idx + 1, s2p, p2s, ch)
            for t, c in add:
                del s2p[t]; del p2s[c]

    bt(0, dict(fixed), dict(inv_fixed), {})
    return sols


def score_bg(words: list[str], bg_logp: dict[str, float]) -> float:
    s = 0.0; n = 0
    for w in words:
        padded = f'^{w}$'
        for i in range(len(padded) - 1):
            s += bg_logp[padded[i:i + 2]]
            n += 1
    return s / n


def main() -> None:
    all_w = load_words()
    key = load_key()
    lex_set, by_pat, bg_logp = load_lexicon()
    core_ids = ['W1', 'W3', 'W5', 'W6', 'W7', 'W10', 'W11']
    core_wt = [all_w[k] for k in core_ids]
    core_signs = sorted({t for wt in core_wt for t in wt})
    real_core = [''.join(key[t] for t in wt) for wt in core_wt]

    print(f'Lexicon: {len(lex_set)} English words (lang/lexicons/en.json.gz)')
    print(f'Core set ({len(core_wt)} distinct words, {sum(len(w) for w in core_wt)} tokens, {len(core_signs)} signs):')
    print('  Decoded:', ' | '.join(real_core))

    # 1. Exhaustive zero-crib CSP
    sols = solve_csp(core_wt, by_pat, limit=50)
    print(f'\n[1] Exhaustive zero-crib CSP on 7 core words: {len(sols)} solution(s)')
    for s in sols:
        print('    ->', ' | '.join(s))

    # 2. Shuffled-ciphertext CSP null
    rng = random.Random(20261224)
    flat = [t for wt in core_wt for t in wt]
    lens = [len(wt) for wt in core_wt]
    N_SHUF = 1000
    shuf_hits = 0
    for _ in range(N_SHUF):
        perm = flat[:]; rng.shuffle(perm)
        pos = 0; swt = []
        for L in lens:
            swt.append(perm[pos:pos + L]); pos += L
        if solve_csp(swt, by_pat, limit=1):
            shuf_hits += 1
    print(f'\n[2] Shuffled-ciphertext CSP null ({N_SHUF} shuffles, same lengths & token multiset):')
    print(f'    shuffles admitting ANY 7-word English bijection: {shuf_hits}/{N_SHUF} (p < {(shuf_hits + 1)/(N_SHUF + 1):.4f})')

    # 3. Held-out cross-page validation: Page 2 core (W1 sister, W3 sealed) -> Page 3 core (W5, W6, W7, W10, W11)
    p2_keys = {t: key[t] for k in ('W1', 'W3') for t in all_w[k]}
    p3_wt = [all_w[k] for k in ('W5', 'W6', 'W7', 'W10', 'W11')]
    p3_cov = sum(1 for wt in p3_wt for t in wt if t in p2_keys)
    p3_tot = sum(len(wt) for wt in p3_wt)
    p3_sols = solve_csp(p3_wt, by_pat, fixed=p2_keys, limit=50)
    print(f'\n[3] Held-out cross-page test (Page 2 W1+W3 -> Page 3 W5,W6,W7,W10,W11):')
    print(f'    Page 2 keys ({len(p2_keys)} signs) cover {p3_cov}/{p3_tot} tokens ({100*p3_cov/p3_tot:.1f}%) of Page 3 core:')
    print(f'    Valid lexicon completions on Page 3: {len(p3_sols)}')
    for s in p3_sols[:5]:
        print('      ', ' | '.join(s))

    # 4. Random-key control (10,000 random 11-letter bijections on core words)
    alphabet = list('abcdefghijklmnopqrstuvwxyz')
    real_hits = sum(1 for w in real_core if w in lex_set)
    real_bg = score_bg(real_core, bg_logp)
    N_RAND = 10000
    rand_hits = []; rand_bgs = []
    for _ in range(N_RAND):
        rmap = dict(zip(core_signs, rng.sample(alphabet, len(core_signs))))
        rwords = [''.join(rmap[t] for t in wt) for wt in core_wt]
        rand_hits.append(sum(1 for w in rwords if w in lex_set))
        rand_bgs.append(score_bg(rwords, bg_logp))
    mh = sum(rand_hits) / N_RAND
    sh = math.sqrt(sum((x - mh) ** 2 for x in rand_hits) / N_RAND)
    mb = sum(rand_bgs) / N_RAND
    sb = math.sqrt(sum((x - mb) ** 2 for x in rand_bgs) / N_RAND)
    zh = (real_hits - mh) / sh if sh else 0.0
    zb = (real_bg - mb) / sb if sb else 0.0
    print(f'\n[4] Random-key control ({N_RAND} random 11-letter bijections on 7 core words):')
    print(f'    Lexicon word hits: real={real_hits}/7, null mean={mh:.4f}, sd={sh:.4f}, max={max(rand_hits)}, z={zh:+.2f}, >=real: {sum(x >= real_hits for x in rand_hits)}/{N_RAND}')
    print(f'    Bigram logp/step:  real={real_bg:.4f}, null mean={mb:.4f}, sd={sb:.4f}, max={max(rand_bgs):.4f}, z={zb:+.2f}, >=real: {sum(x >= real_bg for x in rand_bgs)}/{N_RAND}')


if __name__ == '__main__':
    main()
