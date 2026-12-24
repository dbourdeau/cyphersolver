"""Offline zero-crib exact-CSP solver and statistical controls for sloan1883 (cat. 11893).

Tests:
1. Exhaustive zero-crib bijective CSP over the repo English lexicon (lang/lexicons/en.json.gz).
2. Shuffled-ciphertext CSP null (1,000 random token-multiset permutations with identical word lengths
   [4, 5, 7, 3, 5, 10]) measuring how often a random ciphertext of the same shape admits ANY
   exact 6-word English bijective solution.
3. Split-half held-out cross-validation: recover letters from half 1 (ATPW) and test on half 2
   (SAPW), and vice versa.
4. Random-key control (10,000 random 16-letter bijections on the real ciphertext): exact lexicon
   word hits and character-bigram log-likelihood z-score (trained on the repo English lexicon).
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


def load_words() -> list[list[str]]:
    words = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('W') and ':' in line:
            _, rhs = line.split(':', 1)
            words.append(rhs.strip().split())
    return words


def load_key() -> dict[str, str]:
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        if line.strip():
            parts = line.split('\t')
            key[parts[0]] = parts[1]
    return key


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


def pattern(seq) -> tuple[int, ...]:
    mp = {}
    out = []
    for x in seq:
        if x not in mp:
            mp[x] = len(mp)
        out.append(mp[x])
    return tuple(out)


def solve_csp(word_tokens: list[list[str]], by_pat: dict[tuple[int, tuple[int, ...]], list[str]],
              fixed: dict[str, str] | None = None, limit: int = 50) -> list[list[str]]:
    fixed = dict(fixed or {})
    inv_fixed = {v: k for k, v in fixed.items()}
    cands = []
    for toks in word_tokens:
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
    order = sorted(range(len(word_tokens)), key=lambda i: len(cands[i]))
    sols: list[list[str]] = []

    def bt(idx: int, s2p: dict[str, str], p2s: dict[str, str], chosen: dict[int, str]) -> None:
        if len(sols) >= limit:
            return
        if idx == len(order):
            sols.append([chosen[i] for i in range(len(word_tokens))])
            return
        wi = order[idx]
        toks = word_tokens[wi]
        for w in cands[wi]:
            ok = True
            added = []
            for t, ch in zip(toks, w):
                if t in s2p:
                    if s2p[t] != ch:
                        ok = False; break
                else:
                    if ch in p2s:
                        ok = False; break
                    s2p[t] = ch; p2s[ch] = t; added.append((t, ch))
            if ok:
                chosen[wi] = w
                bt(idx + 1, s2p, p2s, chosen)
            for t, ch in added:
                del s2p[t]; del p2s[ch]

    bt(0, dict(fixed), dict(inv_fixed), {})
    return sols


def score_bg(words: list[str], bg_logp: dict[str, float]) -> float:
    s = 0.0
    n = 0
    for w in words:
        padded = f'^{w}$'
        for i in range(len(padded) - 1):
            s += bg_logp[padded[i:i + 2]]
            n += 1
    return s / n


def main() -> None:
    word_tokens = load_words()
    key = load_key()
    lex_set, by_len, bg_logp = load_lexicon()
    real_words = [''.join(key[t] for t in wt) for wt in word_tokens]
    print(f'Lexicon size: {len(lex_set)} English words (lang/lexicons/en.json.gz)')
    print(f'Ciphertext: {len(word_tokens)} words, {sum(len(w) for w in word_tokens)} tokens, {len(key)} distinct signs')
    print(f'Decoded: {" | ".join(real_words)}')

    # 1. Exhaustive zero-crib CSP on real ciphertext
    sols = solve_csp(word_tokens, by_len, limit=50)
    print(f'\n[1] Exhaustive zero-crib CSP on real ciphertext: {len(sols)} solution(s)')
    for s in sols:
        print('    ->', ' | '.join(s))

    # 2. Shuffled-ciphertext CSP null (1,000 shuffles preserving token multiset & word lengths)
    rng = random.Random(20261224)
    flat = [t for wt in word_tokens for t in wt]
    lengths = [len(wt) for wt in word_tokens]
    shuf_hits = 0
    N_SHUF = 1000
    for _ in range(N_SHUF):
        perm = flat[:]
        rng.shuffle(perm)
        pos = 0
        shuf_wt = []
        for L in lengths:
            shuf_wt.append(perm[pos:pos + L])
            pos += L
        if solve_csp(shuf_wt, by_len, limit=1):
            shuf_hits += 1
    print(f'\n[2] Shuffled-ciphertext CSP null ({N_SHUF} shuffles, same lengths & token multiset):')
    print(f'    shuffles admitting ANY 6-word English bijection: {shuf_hits}/{N_SHUF} (p < {(shuf_hits + 1) / (N_SHUF + 1):.4f})')

    # 3. Split-half held-out cross-validation
    half1_keys = {t: key[t] for wt in word_tokens[:3] for t in wt}
    half2_keys = {t: key[t] for wt in word_tokens[3:] for t in wt}
    shared = sorted(set(half1_keys) & set(half2_keys))
    h2_cov = sum(1 for wt in word_tokens[3:] for t in wt if t in half1_keys)
    h1_cov = sum(1 for wt in word_tokens[:3] for t in wt if t in half2_keys)
    h2_from_h1 = solve_csp(word_tokens[3:], by_len, fixed=half1_keys, limit=50)
    h1_from_h2 = solve_csp(word_tokens[:3], by_len, fixed=half2_keys, limit=50)
    print(f'\n[3] Split-half held-out cross-validation:')
    print(f'    Shared sign types: {len(shared)} ({", ".join(f"{t}={key[t]}" for t in shared)})')
    print(f'    Half 1 (ATPW) -> Half 2 (SAPW): covers {h2_cov}/{sum(lengths[3:])} tokens ({100*h2_cov/sum(lengths[3:]):.1f}%), {len(h2_from_h1)} valid lexicon solution(s):')
    for s in h2_from_h1[:5]:
        print('      ', ' '.join(s))
    print(f'    Half 2 (SAPW) -> Half 1 (ATPW): covers {h1_cov}/{sum(lengths[:3])} tokens ({100*h1_cov/sum(lengths[:3]):.1f}%), {len(h1_from_h2)} valid lexicon solution(s):')
    for s in h1_from_h2[:5]:
        print('      ', ' '.join(s))

    # 4. Random-key control (10,000 random 16-letter bijections)
    signs = sorted(key.keys())
    alphabet = list('abcdefghijklmnopqrstuvwxyz')
    real_hits = sum(1 for w in real_words if w in lex_set)
    real_bg = score_bg(real_words, bg_logp)
    N_RAND = 10000
    rand_hits = []
    rand_bgs = []
    for _ in range(N_RAND):
        sample = rng.sample(alphabet, len(signs))
        rmap = dict(zip(signs, sample))
        rwords = [''.join(rmap[t] for t in wt) for wt in word_tokens]
        rand_hits.append(sum(1 for w in rwords if w in lex_set))
        rand_bgs.append(score_bg(rwords, bg_logp))
    mean_h = sum(rand_hits) / N_RAND
    sd_h = math.sqrt(sum((x - mean_h) ** 2 for x in rand_hits) / N_RAND)
    mean_b = sum(rand_bgs) / N_RAND
    sd_b = math.sqrt(sum((x - mean_b) ** 2 for x in rand_bgs) / N_RAND)
    z_h = (real_hits - mean_h) / sd_h if sd_h else 0.0
    z_b = (real_bg - mean_b) / sd_b if sd_b else 0.0
    ge_h = sum(1 for x in rand_hits if x >= real_hits)
    ge_b = sum(1 for x in rand_bgs if x >= real_bg)
    print(f'\n[4] Random-key control ({N_RAND} random bijections on real ciphertext):')
    print(f'    Lexicon word hits: real={real_hits}/6, null mean={mean_h:.4f}, sd={sd_h:.4f}, max={max(rand_hits)}, z={z_h:+.2f}, >=real: {ge_h}/{N_RAND}')
    print(f'    Bigram logp/step:  real={real_bg:.4f}, null mean={mean_b:.4f}, sd={sd_b:.4f}, max={max(rand_bgs):.4f}, z={z_b:+.2f}, >=real: {ge_b}/{N_RAND}')


if __name__ == '__main__':
    main()
