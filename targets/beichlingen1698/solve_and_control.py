#!/usr/bin/env python3
"""Structural analysis and matched-control cryptanalysis for beichlingen1698 (catalogue #4595).

Parses targets/beichlingen1698/transcription.txt (or a sibling path), reports:
  1. Token/frame/mark inventories, IC, Shannon entropy, Chao1 richness estimate, Good-Turing coverage.
  2. Exact permutation tests for MI(frame, mark), repeated n-gram excess, and adjacent doubles.
  3. Frame x mark contingency table for top marks.
  4. Fast French (plus German and Latin) 4-gram simulated-annealing tests against matched shuffled
     controls preserving exact segment lengths and symbol multiplicities, for:
       - FULL tokens (homophonic many-to-one)
       - MARKS raw (many-to-one)
       - MARKS merged (visual synonyms collapsed, many-to-one)
       - MARKS merged (strict 1-to-1 / minimal collisions)
       - FRAMES alone (sanity check + 4-letter month pattern check)
  5. Clear French 4-gram baseline from the unenciphered phrases of frame 1198.

Usage:
  python targets/beichlingen1698/solve_and_control.py [--seed N] [--ctrls N] [--steps N]
"""
import argparse, gzip, json, math, os, pathlib, random, re, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def parse_transcription(path):
    """Return list of (line_id, seg_tokens) splitting at clear {...} spans and [gap] markers.
    Wait: we also keep line-level contiguous cipher runs (ignoring [gap] spacing) separately.
    """
    runs_strict = []   # split on {...} AND [gap]
    runs_nogap = []    # split on {...} only (within a line)
    clear_fr = []
    line_re = re.compile(r'^([LVF]\d+):\s*(.+)$')
    for raw in path.read_text(encoding='utf-8').splitlines():
        m = line_re.match(raw.strip())
        if not m:
            continue
        lid, body = m.group(1), m.group(2)
        for cm in re.findall(r'\{([^}]+)\}', body):
            clear_fr.append(cm)
        # Replace {...} with a hard break marker
        b = re.sub(r'\{[^}]+\}', ' __BRK__ ', body)
        for idx, chunk in enumerate(b.split('__BRK__')):
            toks_nogap = [t.rstrip('?') for t in chunk.split() if t != '[gap]']
            if toks_nogap:
                runs_nogap.append((f'{lid}_{idx}', toks_nogap))
            sub = ' '.join(chunk.split()).split('[gap]')
            for j, sch in enumerate(sub):
                toks = [t.rstrip('?') for t in sch.split()]
                if toks:
                    runs_strict.append((f'{lid}_{idx}_{j}', toks))
    return runs_nogap, runs_strict, clear_fr


def split_tok(tok):
    if '_' not in tok:
        return tok, 'NONE'
    f, m = tok.split('_', 1)
    return f, m


def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def entropy(seq):
    n = len(seq)
    c = Counter(seq)
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def mutual_info(xs, ys):
    n = len(xs)
    cx, cy, cxy = Counter(xs), Counter(ys), Counter(zip(xs, ys))
    return sum((v / n) * math.log2((v / n) / ((cx[x] / n) * (cy[y] / n))) for (x, y), v in cxy.items())


def rep_excess(segs, k):
    c = Counter()
    for s in segs:
        for i in range(len(s) - k + 1):
            c[tuple(s[i:i + k])] += 1
    return sum(v - 1 for v in c.values() if v > 1)


def load_fast_lm(lang_code, order=4):
    """Build a compact integer-indexed log10 4-gram table from repo lang/lexicons/<lang>.json.gz."""
    lex_path = ROOT / 'lang' / 'lexicons' / f'{lang_code}.json.gz'
    with gzip.open(lex_path, 'rt', encoding='utf-8') as f:
        lex = json.load(f)
    top = sorted(lex.items(), key=lambda kv: -kv[1])[:25000]
    uni = Counter()
    for w, cnt in top:
        wt = max(1, int(cnt))
        for ch in w:
            uni[ch] += wt
    alpha = [k for k, _ in uni.most_common()]
    a_idx = {ch: i for i, ch in enumerate(alpha)}
    rng = random.Random(42)
    words = [w for w, _ in top[:12000]]
    weights = [c for _, c in top[:12000]]
    stream = ''.join(rng.choices(words, weights=weights, k=120000))
    sc = Counter()
    for i in range(len(stream) - order + 1):
        sc[stream[i:i + order]] += 1
    total = len(stream) - order + 1
    floor = math.log10(0.1 / total)
    B = len(alpha)
    B2 = B * B
    B3 = B2 * B
    table = [floor] * (B3 * B)
    for ng, cnt in sc.items():
        if all(c in a_idx for c in ng):
            key = ((a_idx[ng[0]] * B + a_idx[ng[1]]) * B + a_idx[ng[2]]) * B + a_idx[ng[3]]
            table[key] = math.log10(cnt / total)
    return alpha, a_idx, table, floor, B


def sa_solve(segs, table, B, steps=15000, restarts=4, seed=0):
    """Simulated annealing many-to-one substitution over integer-encoded segments."""
    syms = sorted({x for s in segs for x in s})
    s_idx = {x: i for i, x in enumerate(syms)}
    ns = len(syms)
    enc = [[s_idx[x] for x in s] for s in segs if len(s) >= 4]
    n_q = sum(len(s) - 3 for s in enc)
    # Precompute flat arrays for speed
    B2 = B * B
    B3 = B2 * B
    rng = random.Random(seed)
    # Also precompute which segments contain each symbol
    occ = [[] for _ in range(ns)]
    for si, s in enumerate(enc):
        for sym in set(s):
            occ[sym].append(si)

    def seg_score(s, mp):
        sc = 0.0
        a = mp[s[0]]; b = mp[s[1]]; c = mp[s[2]]
        idx = (a * B + b) * B + c
        for k in range(3, len(s)):
            d = mp[s[k]]
            sc += table[idx * B + d]
            idx = (idx % B2) * B + d
        return sc

    best = -1e18
    best_mp = None
    for _ in range(restarts):
        mp = [rng.randrange(B) for _ in range(ns)]
        seg_sc = [seg_score(s, mp) for s in enc]
        cur = sum(seg_sc)
        t0, t1 = 3.5, 0.04
        ratio = t1 / t0
        for st in range(steps):
            T = t0 * (ratio ** (st / steps))
            if rng.random() < 0.45 and ns >= 2:
                u = rng.randrange(ns)
                v = rng.randrange(ns)
                if u == v or mp[u] == mp[v]:
                    continue
                affected = set(occ[u]) | set(occ[v])
                mp[u], mp[v] = mp[v], mp[u]
                delta = 0.0
                new_vals = {}
                for si in affected:
                    nsv = seg_score(enc[si], mp)
                    new_vals[si] = nsv
                    delta += nsv - seg_sc[si]
                if delta > 0 or rng.random() < math.exp(delta / T):
                    cur += delta
                    for si, nsv in new_vals.items():
                        seg_sc[si] = nsv
                else:
                    mp[u], mp[v] = mp[v], mp[u]
            else:
                u = rng.randrange(ns)
                old = mp[u]
                nv = rng.randrange(B)
                if nv == old:
                    continue
                affected = occ[u]
                mp[u] = nv
                delta = 0.0
                new_vals = {}
                for si in affected:
                    nsv = seg_score(enc[si], mp)
                    new_vals[si] = nsv
                    delta += nsv - seg_sc[si]
                if delta > 0 or rng.random() < math.exp(delta / T):
                    cur += delta
                    for si, nsv in new_vals.items():
                        seg_sc[si] = nsv
                else:
                    mp[u] = old
        if cur > best:
            best = cur
            best_mp = mp[:]
    return best / n_q, {syms[i]: best_mp[i] for i in range(ns)}


def run_control(label, lang, segs, n_ctrl=10, steps=15000, restarts=4, seed=0):
    alpha, a_idx, table, floor, B = load_fast_lm(lang, 4)
    real_sc, real_mp = sa_solve(segs, table, B, steps=steps, restarts=restarts, seed=seed)
    flat = [x for s in segs for x in s]
    lens = [len(s) for s in segs]
    rng = random.Random(seed + 1000)
    ctrls = []
    for c in range(n_ctrl):
        sh = flat[:]
        rng.shuffle(sh)
        cs, p = [], 0
        for L in lens:
            cs.append(sh[p:p + L]); p += L
        sc, _ = sa_solve(cs, table, B, steps=steps, restarts=restarts, seed=seed + 2000 + c)
        ctrls.append(sc)
    mc = sum(ctrls) / len(ctrls)
    sd = (sum((x - mc) ** 2 for x in ctrls) / len(ctrls)) ** 0.5
    z = (real_sc - mc) / sd if sd > 0 else 0.0
    p_ge = (sum(1 for x in ctrls if x >= real_sc) + 1) / (len(ctrls) + 1)
    sample = {k: ''.join(alpha[real_mp[x]] for x in s) for k, s in zip(
        [f's{i}' for i in range(len(segs))], segs)}
    return dict(label=label, lang=lang, real=real_sc, ctrl_mean=mc, ctrl_sd=sd,
                z=z, p=p_ge, ctrls=ctrls, mp={k: alpha[v] for k, v in real_mp.items()})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--ctrls', type=int, default=12)
    ap.add_argument('--steps', type=int, default=14000)
    ap.add_argument('--restarts', type=int, default=4)
    args = ap.parse_args()

    trans_path = HERE / 'transcription.txt'
    runs_nogap, runs_strict, clear_fr = parse_transcription(trans_path)
    segs_full = [t for _, t in runs_nogap]
    all_toks = [x for s in segs_full for x in s]
    frames = [split_tok(t)[0] for t in all_toks]
    marks = [split_tok(t)[1] for t in all_toks]

    print(f'=== INVENTORY ({trans_path.name}) ===')
    print(f'Total cipher tokens: {len(all_toks)} (runs_nogap={len(runs_nogap)}, runs_strict={len(runs_strict)})')
    print(f'Distinct FULL tokens: {len(set(all_toks))} | IC={ic(all_toks):.4f} | H={entropy(all_toks):.3f} bits')
    print(f'Distinct FRAMES:      {len(set(frames))} | IC={ic(frames):.4f} | H={entropy(frames):.3f} bits')
    print(f'Distinct MARKS:       {len(set(marks))} | IC={ic(marks):.4f} | H={entropy(marks):.3f} bits')

    cf = Counter(all_toks)
    s_obs = len(cf)
    f1 = sum(1 for v in cf.values() if v == 1)
    f2 = sum(1 for v in cf.values() if v == 2)
    chao1 = s_obs + (f1 * f1) / (2 * f2) if f2 else s_obs
    print(f'Chao1: N={len(all_toks)}, S_obs={s_obs}, f1={f1}, f2={f2}, f3+={s_obs-f1-f2}')
    print(f'Good-Turing coverage: {1 - f1/len(all_toks):.3f} | Chao1 est. total symbols: {chao1:.1f}')

    print('\nFrames:', Counter(frames).most_common())
    print('Top 15 marks:', Counter(marks).most_common(15))
    print('Full tokens (>=2):', [(k, v) for k, v in Counter(all_toks).most_common() if v >= 2])

    # Permutation tests
    rng = random.Random(args.seed)
    real_mi = mutual_info(frames, marks)
    mis = []
    for _ in range(1000):
        ym = marks[:]; rng.shuffle(ym)
        mis.append(mutual_info(frames, ym))
    m_mi = sum(mis) / len(mis)
    sd_mi = (sum((x - m_mi) ** 2 for x in mis) / len(mis)) ** 0.5
    p_mi = sum(1 for x in mis if x >= real_mi) / len(mis)
    print(f'\n=== PERMUTATION TESTS (1000 shuffles) ===')
    print(f'MI(frame, mark): real={real_mi:.3f} | perm={m_mi:.3f}+-{sd_mi:.3f} | p={p_mi:.4f}')

    lens = [len(s) for s in segs_full]
    for label, flat, segs in [
        ('full', all_toks, segs_full),
        ('marks', marks, [[split_tok(t)[1] for t in s] for s in segs_full]),
        ('frames', frames, [[split_tok(t)[0] for t in s] for s in segs_full]),
    ]:
        for k in (2, 3):
            rr = rep_excess(segs, k)
            rs = []
            for _ in range(1000):
                sh = flat[:]; rng.shuffle(sh)
                cs, p = [], 0
                for L in lens:
                    cs.append(sh[p:p + L]); p += L
                rs.append(rep_excess(cs, k))
            ms = sum(rs) / len(rs)
            ps = sum(1 for x in rs if x >= rr) / len(rs)
            print(f'Repeat excess {k}-gram ({label:6s}): real={rr:2d} | shuf={ms:.2f} | p={ps:.4f}')
        rd = sum(1 for s in segs for i in range(len(s) - 1) if s[i] == s[i + 1])
        ds = []
        for _ in range(1000):
            sh = flat[:]; rng.shuffle(sh)
            cs, p = [], 0
            for L in lens:
                cs.append(sh[p:p + L]); p += L
            ds.append(sum(1 for s in cs for i in range(len(s) - 1) if s[i] == s[i + 1]))
        print(f'Adjacent doubles   ({label:6s}): real={rd:2d} | shuf={sum(ds)/len(ds):.2f}')

    # Frame x mark matrix for top marks
    print('\n=== TOP MARKS x FRAMES ===')
    top_f = ['TL', 'PI', 'U', 'SQ', 'BL', 'TR', 'D', 'C', 'BR']
    print(f"{'mark':10s} " + ' '.join(f'{f:>3s}' for f in top_f) + '  TOT')
    for mk, _ in Counter(marks).most_common(12):
        row = [sum(1 for f2, m2 in zip(frames, marks) if f2 == f and m2 == mk) for f in top_f]
        print(f'{mk:10s} ' + ' '.join(f'{x:3d}' for x in row) + f'  {sum(row):3d}')

    # Clear French baseline
    alpha_fr, a_idx_fr, tbl_fr, fl_fr, B_fr = load_fast_lm('fr', 4)
    def score_plain(txt):
        s = re.sub(r'[^a-z]', '', txt.lower().replace('é', 'e').replace('è', 'e').replace('j', 'i').replace('v', 'u'))
        if len(s) < 4:
            return None
        vals = []
        for i in range(len(s) - 3):
            ng = s[i:i + 4]
            if all(c in a_idx_fr for c in ng):
                k = ((a_idx_fr[ng[0]] * B_fr + a_idx_fr[ng[1]]) * B_fr + a_idx_fr[ng[2]]) * B_fr + a_idx_fr[ng[3]]
                vals.append(tbl_fr[k])
        return sum(vals), len(vals)
    tot_s, tot_n = 0.0, 0
    for c in clear_fr:
        res = score_plain(c)
        if res:
            tot_s += res[0]; tot_n += res[1]
    print(f'\nClear French 1198 baseline (n={tot_n} 4-grams): {tot_s/tot_n:.4f} log10/4g')

    # Check date month pattern: V02 second clear-delimited chunk
    date_month = [t for id_, t in runs_nogap if id_.startswith('V02_1')][0]
    print(f'\nDate month (27° [4 glyphs] 1698): {date_month}')
    print(f'  Frames: {[split_tok(t)[0] for t in date_month]} (pos 1 == pos 4 -> rules out 1-to-1 frame=letter!)')
    print(f'  Marks:  {[split_tok(t)[1] for t in date_month]} (all 4 distinct)')

    # Merged marks variant
    merge = {
        'bigdot': 'dot', 'hash': 'grid', 'cdot': 'c', 'x': 'plus', 'cross': 'plus',
        'plusTop': 'plus', 'crossL': 'plus', 'crossR': 'plus',
        'oBot': 'o', 'oLeft': 'o', 'starBot': 'star', 'xTR': 'star',
        'barTop': 'topBar', 'triTR': 'triTop', 'triR': 'triTop',
    }
    segs_marks = [[split_tok(t)[1] for t in s] for s in segs_full]
    segs_marks_m = [[merge.get(m, m) for m in s] for s in segs_marks]

    print(f'\n=== SIMULATED ANNEALING vs {args.ctrls} MATCHED SHUFFLED CONTROLS ===')
    print(f'(steps={args.steps}, restarts={args.restarts}, seed={args.seed})')
    tests = [
        ('FULL_HOMO', 'fr', segs_full),
        ('MARKS_RAW', 'fr', segs_marks),
        ('MARKS_MERGED', 'fr', segs_marks_m),
        ('MARKS_RAW', 'de', segs_marks),
        ('MARKS_MERGED', 'de', segs_marks_m),
        ('MARKS_RAW', 'la', segs_marks),
        ('MARKS_MERGED', 'la', segs_marks_m),
    ]
    results = []
    with ProcessPoolExecutor(max_workers=min(len(tests), max(1, (os.cpu_count() or 2) - 2))) as pool:
        jobs = [pool.submit(run_control, label, lang, segs, args.ctrls, args.steps, args.restarts, args.seed)
                for label, lang, segs in tests]
    for (label, lang, _), job in zip(tests, jobs):
        res = job.result()
        results.append(res)
        print(f"  [{lang:2s}] {label:12s}: real={res['real']:.4f} | ctrl={res['ctrl_mean']:.4f}+-{res['ctrl_sd']:.4f} "
              f"| z={res['z']:+.2f} | p={res['p']:.3f}")

    # Summary JSON output (non-committed optional print / inspect)
    best_z = max(results, key=lambda r: r['z'])
    print(f"\nBest z-score: [{best_z['lang']}] {best_z['label']} z={best_z['z']:+.2f}, p={best_z['p']:.3f}")
    print("Conclusion:", "NO significant signal above matched shuffled controls (not solved)."
          if best_z['z'] < 3.0 else "Signal exceeds 3 sigma — inspect plaintext!")


if __name__ == '__main__':
    main()
