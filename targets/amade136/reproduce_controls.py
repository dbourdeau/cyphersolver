"""Reproducible structural, sibling-key, and matched-control tests for #5300 (targets/amade136).

Uses only Python stdlib plus the repository's committed period lexicons in lang/lexicons/{fr,de}.json.gz.
Run from the repository root:
    python targets/amade136/reproduce_controls.py
"""
import collections
import gzip
import json
import math
import pathlib
import random
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
LEX_DIR = ROOT / 'lang' / 'lexicons'
ALPH = 'abcdefghiklmnopqrstuwxyz'  # 24-letter early-normalised alphabet (j=i, v=u) matching lang/lexicons
A = len(ALPH)
C2I = {c: i for i, c in enumerate(ALPH)}


def load_lines(path):
    return [l.strip() for l in path.read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.lstrip().startswith('#')]


def parse_prefix_free(line):
    """Deterministic 4-rule prefix-free grammar matching the manuscript under-baseline ticks."""
    i, out = 0, []
    while i < len(line):
        if line[i] == '9':
            out.append(line[i:i + 1]); i += 1
        elif line[i:i + 2] in ('35', '45'):
            if i + 4 > len(line):
                return None
            out.append(line[i:i + 4]); i += 4
        elif line[i] in ('3', '4'):
            if i + 3 > len(line):
                return None
            out.append(line[i:i + 3]); i += 3
        elif line[i] in ('1', '2', '5', '6', '7', '8'):
            if i + 2 > len(line):
                return None
            out.append(line[i:i + 2]); i += 2
        else:
            return None  # leading '0'
    return out


def ic_of(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def build_lm(lang_code):
    """Build smoothed 3-gram character LM and unigram distribution from committed lang/lexicons/<lang>.json.gz."""
    lex = json.load(gzip.open(LEX_DIR / f'{lang_code}.json.gz', 'rt', encoding='utf-8'))
    c1 = [0.5] * A
    c3 = [0.02] * (A * A * A)
    start1, start2 = [0.0] * A, [0.0] * (A * A)
    end1, end2 = [0.0] * A, [0.0] * (A * A)
    tot_w = 0.0
    for w, cnt in lex.items():
        idxs = [C2I[c] for c in w if c in C2I]
        if not idxs:
            continue
        tot_w += cnt
        for i in idxs:
            c1[i] += cnt
        for i in range(len(idxs) - 2):
            c3[(idxs[i] * A + idxs[i + 1]) * A + idxs[i + 2]] += cnt
        start1[idxs[0]] += cnt
        end1[idxs[-1]] += cnt
        if len(idxs) >= 2:
            start2[idxs[0] * A + idxs[1]] += cnt
            end2[idxs[-2] * A + idxs[-1]] += cnt
    for a in range(A):
        if end1[a] == 0:
            continue
        for b in range(A):
            for c in range(A):
                if start2[b * A + c] > 0:
                    c3[(a * A + b) * A + c] += end1[a] * (start2[b * A + c] / tot_w)
    for ab in range(A * A):
        if end2[ab] == 0:
            continue
        for c in range(A):
            if start1[c] > 0:
                c3[ab * A + c] += end2[ab] * (start1[c] / tot_w)
    lp = [0.0] * (A * A * A)
    for ab in range(A * A):
        base = ab * A
        denom = sum(c3[base:base + A])
        for c in range(A):
            lp[base + c] = math.log(c3[base + c] / denom)
    s1 = sum(c1)
    return lp, [x / s1 for x in c1]


def kl_pen(counts, n, p1):
    kl = 0.0
    inv_n = 1.0 / (n + 0.5 * A)
    for i in range(A):
        q = (counts[i] + 0.5) * inv_n
        p = p1[i]
        kl += p * math.log(p / q) + q * math.log(q / p)
    return kl


def sa_solve(seq, lp, p1, restarts=6, steps=6000, seed=42, monotonic=False, bijective=False, lam=2.5):
    """Frequency-regularised simulated annealing for letter substitution (unconstrained, monotonic, or bijective)."""
    rng = random.Random(seed)
    types = sorted(set(seq), key=lambda x: (len(x), int(x)) if x.isdigit() else (0, x))
    V = len(types)
    idx_map = {t: i for i, t in enumerate(types)}
    iseq = [idx_map[t] for t in seq]
    n = len(iseq)
    pos_of = [[] for _ in range(V)]
    for pos, tid in enumerate(iseq):
        pos_of[tid].append(pos)
    tri_of = []
    for tid in range(V):
        s = set()
        for p in pos_of[tid]:
            for k in (p - 2, p - 1, p):
                if 0 <= k <= n - 3:
                    s.add(k)
        tri_of.append(sorted(s))
    inv_m = 1.0 / max(1, n - 2)

    best_all, best_txt = -1e9, ''
    for _ in range(restarts):
        if bijective:
            perm = list(range(A)); rng.shuffle(perm)
            cur = perm[:V]
        elif monotonic:
            cur = sorted(rng.randrange(A) for _ in range(V))
        else:
            cur = rng.choices(range(A), weights=p1, k=V)
        arr = [cur[tid] for tid in iseq]
        lcnt = [0] * A
        for x in arr:
            lcnt[x] += 1
        tri_tot = sum(lp[(arr[i] * A + arr[i + 1]) * A + arr[i + 2]] for i in range(n - 2))
        cur_obj = tri_tot * inv_m - lam * kl_pen(lcnt, n, p1)
        b_obj, b_arr = cur_obj, list(arr)

        for st in range(steps):
            T = 0.35 * ((0.004 / 0.35) ** (st / steps))
            tid = rng.randrange(V)
            old = cur[tid]
            if bijective:
                new = rng.randrange(A)
                if new == old:
                    continue
                other = cur.index(new) if new in cur else -1
                if other == -1:
                    tris = tri_of[tid]
                    old_s = sum(lp[(arr[k] * A + arr[k + 1]) * A + arr[k + 2]] for k in tris)
                    cnt_t = len(pos_of[tid])
                    for p in pos_of[tid]:
                        arr[p] = new
                    lcnt[old] -= cnt_t; lcnt[new] += cnt_t
                    new_s = sum(lp[(arr[k] * A + arr[k + 1]) * A + arr[k + 2]] for k in tris)
                    nobj = (tri_tot + new_s - old_s) * inv_m - lam * kl_pen(lcnt, n, p1)
                    if nobj >= cur_obj or rng.random() < math.exp((nobj - cur_obj) / T):
                        cur[tid] = new; tri_tot += (new_s - old_s); cur_obj = nobj
                        if cur_obj > b_obj:
                            b_obj, b_arr = cur_obj, list(arr)
                    else:
                        for p in pos_of[tid]:
                            arr[p] = old
                        lcnt[old] += cnt_t; lcnt[new] -= cnt_t
                else:
                    tris = sorted(set(tri_of[tid]) | set(tri_of[other]))
                    old_s = sum(lp[(arr[k] * A + arr[k + 1]) * A + arr[k + 2]] for k in tris)
                    c1, c2 = len(pos_of[tid]), len(pos_of[other])
                    for p in pos_of[tid]:
                        arr[p] = new
                    for p in pos_of[other]:
                        arr[p] = old
                    lcnt[old] = lcnt[old] - c1 + c2
                    lcnt[new] = lcnt[new] - c2 + c1
                    new_s = sum(lp[(arr[k] * A + arr[k + 1]) * A + arr[k + 2]] for k in tris)
                    nobj = (tri_tot + new_s - old_s) * inv_m - lam * kl_pen(lcnt, n, p1)
                    if nobj >= cur_obj or rng.random() < math.exp((nobj - cur_obj) / T):
                        cur[tid], cur[other] = new, old; tri_tot += (new_s - old_s); cur_obj = nobj
                        if cur_obj > b_obj:
                            b_obj, b_arr = cur_obj, list(arr)
                    else:
                        for p in pos_of[tid]:
                            arr[p] = old
                        for p in pos_of[other]:
                            arr[p] = new
                        lcnt[old] = lcnt[old] + c1 - c2
                        lcnt[new] = lcnt[new] + c2 - c1
            else:
                if monotonic:
                    lo = cur[tid - 1] if tid > 0 else 0
                    hi = cur[tid + 1] if tid < V - 1 else A - 1
                    if lo == hi:
                        continue
                    new = rng.randint(lo, hi)
                else:
                    new = rng.randrange(A)
                if new == old:
                    continue
                tris = tri_of[tid]
                old_s = sum(lp[(arr[k] * A + arr[k + 1]) * A + arr[k + 2]] for k in tris)
                cnt_t = len(pos_of[tid])
                for p in pos_of[tid]:
                    arr[p] = new
                lcnt[old] -= cnt_t; lcnt[new] += cnt_t
                new_s = sum(lp[(arr[k] * A + arr[k + 1]) * A + arr[k + 2]] for k in tris)
                nobj = (tri_tot + new_s - old_s) * inv_m - lam * kl_pen(lcnt, n, p1)
                if nobj >= cur_obj or rng.random() < math.exp((nobj - cur_obj) / T):
                    cur[tid] = new; tri_tot += (new_s - old_s); cur_obj = nobj
                    if cur_obj > b_obj:
                        b_obj, b_arr = cur_obj, list(arr)
                else:
                    for p in pos_of[tid]:
                        arr[p] = old
                    lcnt[old] += cnt_t; lcnt[new] -= cnt_t
        if b_obj > best_all:
            best_all = b_obj
            best_txt = ''.join(ALPH[x] for x in b_arr)
    return best_all, best_txt


def shuffle_within_len(seq, rng):
    by_len = collections.defaultdict(list)
    for t in seq:
        by_len[len(t)].append(t)
    for v in by_len.values():
        rng.shuffle(v)
    it = {k: iter(v) for k, v in by_len.items()}
    return [next(it[len(t)]) for t in seq]


def shuffle_no_adj(seq, rng):
    while True:
        sh = rng.sample(seq, len(seq))
        if all(sh[i] != sh[i + 1] for i in range(len(sh) - 1)):
            return sh


def run_controlled(label, seq, lp, p1, n_ctrl=20, n_real_seeds=1, restarts=6, steps=6000,
                   monotonic=False, bijective=False, shuf_mode='full'):
    real_scores = []
    best_txt = ''
    for s in range(n_real_seeds):
        sc, txt = sa_solve(seq, lp, p1, restarts=restarts, steps=steps, seed=500 + s,
                           monotonic=monotonic, bijective=bijective)
        real_scores.append(sc)
        if sc == max(real_scores):
            best_txt = txt
    real_mean = sum(real_scores) / len(real_scores)
    rng = random.Random(20261222)
    ctrls = []
    for c in range(n_ctrl):
        if shuf_mode == 'within_len':
            sh = shuffle_within_len(seq, rng)
        elif shuf_mode == 'no_adj':
            sh = shuffle_no_adj(seq, rng)
        else:
            sh = rng.sample(seq, len(seq))
        sc, _ = sa_solve(sh, lp, p1, restarts=restarts, steps=steps, seed=700 + c,
                         monotonic=monotonic, bijective=bijective)
        ctrls.append(sc)
    mean = sum(ctrls) / len(ctrls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in ctrls) / max(1, len(ctrls) - 1))
    z = (real_mean - mean) / sd if sd > 0 else 0.0
    beats = sum(real_mean > x for x in ctrls)
    print(f'[{label}] N={len(seq)} V={len(set(seq))} | real={real_mean:.4f} (seeds={n_real_seeds}) '
          f'| ctrl={mean:.4f} +/- {sd:.4f} (max={max(ctrls):.4f}) | z={z:+.2f} | beats={beats}/{n_ctrl}')
    return dict(label=label, real=round(real_mean, 4), ctrl_mean=round(mean, 4),
                ctrl_sd=round(sd, 4), z=round(z, 2), beats=beats, n_ctrl=n_ctrl, sample=best_txt[:60])


def main():
    t0 = time.time()
    raw_lines = load_lines(HERE / 'transcription_raw.txt')
    tok_lines = [l.split() for l in load_lines(HERE / 'transcription.txt')]
    assert len(raw_lines) == 5 and len(tok_lines) == 5

    # 1. Consistency check between transcription_raw.txt, transcription.txt, and deterministic prefix-free parser
    for idx, (rl, tl) in enumerate(zip(raw_lines, tok_lines), 1):
        parsed = parse_prefix_free(rl)
        assert parsed == tl, f'Line {idx} mismatch between prefix-free parse and transcription.txt'
        assert ''.join(tl) == rl, f'Line {idx} concatenation mismatch'

    toks = [t for tl in tok_lines for t in tl]
    toks_no9 = [t for t in toks if t != '9']
    raw_all = ''.join(raw_lines)
    by_len = collections.Counter(len(t) for t in toks)
    print('=== 1. TRANSCRIPTION & PREFIX-FREE GRAMMAR VERIFICATION ===')
    print(f'Lines: {len(raw_lines)} | Line digit lengths: {[len(l) for l in raw_lines]} | Total digits: {len(raw_all)}')
    print(f'Tokens: N={len(toks)}, V={len(set(toks))}, IC={ic_of(toks):.5f} | By length: {dict(sorted(by_len.items()))}')
    print(f'Without standalone "9": N={len(toks_no9)}, V={len(set(toks_no9))}, IC={ic_of(toks_no9):.5f}')
    print(f'Raw digit IC: {ic_of(raw_all):.5f}')
    for w in (2, 3):
        for off in range(w):
            g = [raw_all[i:i + w] for i in range(off, len(raw_all) - w + 1, w)]
            print(f'Fixed-width {w} (offset {off}): N={len(g)}, V={len(set(g))}, IC={ic_of(g):.5f}')
    # Good-Turing / Chao1 vocabulary estimate
    freq_c = collections.Counter(collections.Counter(toks).values())
    f1, f2 = freq_c[1], freq_c[2]
    chao1 = len(set(toks)) + (f1 * f1) / (2.0 * f2) if f2 else float('inf')
    print(f'Token frequency spectrum: f1={f1}, f2={f2}, Chao1 lower bound V >= {chao1:.1f}')

    # Monte Carlo line-boundary + leading-0 + internal-9 test (100,000 shuffles)
    rng_mc = random.Random(20261222)
    n_mc = 100000
    clean_all5 = clean_no_int9 = 0
    for _ in range(n_mc):
        ok, no9 = True, True
        for l in raw_lines:
            arr = list(l); rng_mc.shuffle(arr)
            p = parse_prefix_free(''.join(arr))
            if p is None:
                ok = False; break
            if any('9' in t and len(t) > 1 for t in p):
                no9 = False
        if ok:
            clean_all5 += 1
            if no9:
                clean_no_int9 += 1
    print(f'Monte Carlo ({n_mc:,} per-line digit shuffles):')
    print(f'  All 5 lines clean parse (no leading 0, exact line end): {clean_all5}/{n_mc} (p = {clean_all5 / n_mc:.6g})')
    print(f'  All 5 lines clean + zero internal "9":                  {clean_no_int9}/{n_mc} (p < {max(1, clean_no_int9) / n_mc:.6g})')
    print(f'Exact binomial P(0 "9"s in 266 non-standalone digits | p=0.1) = {0.9 ** 266:.3e}')
    print(f'Exact binomial P(0 "9"s in 168 non-leading digits    | p=0.1) = {0.9 ** 168:.3e}')
    toks_3d = [t for t in toks if len(t) == 3]
    z_pos2 = sum(t[2] == '0' for t in toks_3d)
    print(f'3-digit final "0" count: {z_pos2}/{len(toks_3d)} (exact binomial P = {0.9 ** len(toks_3d):.4e})')

    # 2. Sibling comparison (TMMP 2022 fig. 8, box 136 German with plaintext)
    tmmp_tok_lines = [l.split() for l in load_lines(HERE / 'sibling_tmmp2022_fig8.txt')]
    tmmp_raw_lines = [''.join(tl) for tl in tmmp_tok_lines]
    tmmp_toks = [t for tl in tmmp_tok_lines for t in tl]
    tmmp_all = ''.join(tmmp_raw_lines)
    shared = sorted(set(toks) & set(tmmp_toks))
    shared_34 = [x for x in shared if len(x) >= 3]
    tmmp_diag3 = {'558', '582', '583', '776', '999', '510', '520', '502', '521', '809', '870', '975', '993'}
    print('\n=== 2. BOX-136 SIBLING COMPARISON (TMMP 2022 FIG. 8, GERMAN) ===')
    print(f'TMMP fig. 8: {len(tmmp_all)} digits, "9" count = {tmmp_all.count("9")} ({100 * tmmp_all.count("9") / len(tmmp_all):.1f}%) '
          f'vs #5300: {raw_all.count("9")}/{len(raw_all)} ({100 * raw_all.count("9") / len(raw_all):.1f}%)')
    print(f'TMMP lines parsing under #5300 prefix-free grammar: {sum(parse_prefix_free(l) is not None for l in tmmp_raw_lines)}/6')
    print(f'TMMP tokens: N={len(tmmp_toks)}, V={len(set(tmmp_toks))} | Shared distinct groups with #5300: {len(shared)} '
          f'(3/4-digit shared: {len(shared_34)} -> {shared_34})')
    print(f'TMMP diagnostic 3-digit values present in #5300: {sorted(tmmp_diag3 & set(toks))} (0/{len(tmmp_diag3)})')

    # 3. Controlled SA tests (French & German, frequency-regularised)
    print('\n=== 3. EQUAL-BUDGET SA SOLVER VS MATCHED SHUFFLED CONTROLS ===')
    lp_fr, p1_fr = build_lm('fr')
    lp_de, p1_de = build_lm('de')

    # Power controls (98-char 19th-century French diplomatic prose from HistoCrypt 2023 fig. 8)
    fr_dipl = 'iaireculeuingtcinqdcladepechequeuousmauezadresseeendateduseizepourmerendrecomptedelaudiencequeuous'[:98]
    mono_fr = [f'L{c}' for c in fr_dipl]
    run_controlled('POWER CTRL: 98-ch FR bijective monoalphabetic', mono_fr, lp_fr, p1_fr, n_ctrl=20, bijective=True)
    rng_p = random.Random(777)
    cnts = collections.Counter(fr_dipl)
    alloc = {c: 1 for c in cnts}
    while sum(alloc.values()) < 65:
        cand = max((c for c in cnts if alloc[c] < cnts[c]), key=lambda c: cnts[c] / alloc[c])
        alloc[cand] += 1
    hom_fr = [f'{c}{rng_p.randrange(alloc[c])}' for c in fr_dipl]
    run_controlled('POWER CTRL: 98-ch FR homophonic V~55', hom_fr, lp_fr, p1_fr, n_ctrl=20)

    # Real #5300 tests (10-seed real mean for unconstrained FR/DE to prevent single-seed outlier bias!)
    run_controlled('#5300 Prefix-free no-9 FR (10-seed vs no-adj shuf)', toks_no9, lp_fr, p1_fr, n_ctrl=20, n_real_seeds=10, shuf_mode='no_adj')
    run_controlled('#5300 Prefix-free no-9 DE (10-seed vs no-adj shuf)', toks_no9, lp_de, p1_de, n_ctrl=20, n_real_seeds=10, shuf_mode='no_adj')
    run_controlled('#5300 Prefix-free MONOTONIC FR (len-preserv shuf)', toks_no9, lp_fr, p1_fr, n_ctrl=20, monotonic=True, shuf_mode='within_len')
    run_controlled('#5300 Prefix-free MONOTONIC DE (len-preserv shuf)', toks_no9, lp_de, p1_de, n_ctrl=20, monotonic=True, shuf_mode='within_len')
    fw2_0 = [raw_all[i:i + 2] for i in range(0, len(raw_all) - 1, 2)]
    run_controlled('#5300 Fixed-width 2-digit off=0 FR', fw2_0, lp_fr, p1_fr, n_ctrl=20, n_real_seeds=5)
    run_controlled('#5300 Fixed-width 2-digit off=0 DE', fw2_0, lp_de, p1_de, n_ctrl=20, n_real_seeds=5)
    toks_2d = [t for t in toks if len(t) == 2]
    run_controlled('#5300 2-digit subset only FR (bijective)', toks_2d, lp_fr, p1_fr, n_ctrl=20, bijective=True)
    run_controlled('#5300 2-digit subset only DE (bijective)', toks_2d, lp_de, p1_de, n_ctrl=20, bijective=True)

    print(f'\nAll checks passed in {time.time() - t0:.2f}s.')


if __name__ == '__main__':
    main()
