#!/usr/bin/env python3
"""measure.py — LJS 51 f. 30v.7 free decipherment (PREREG_v1): real block + permuted-sign witnesses, criteria C1-C4.

usage: python3 -I measure.py <solver_bin> <ct.txt> <lm4.bin> <lex.txt> <out.json> [--witnesses N] [--restarts R]
       [--iters I] [--beta B] [--mu U] [--maxhom H] [--seed S] [--jobs J] [--margin-sd K] [--cle CLE.tsv]

Witness w (w = 1..N): the signs of the block permuted at random (python random.Random(seed + w)), group lengths and
group order kept; then the SAME solver, same restarts/iterations/parameters, solver seed = seed + w.
Real block: solver seed = seed.
Criteria (PREREG_v1, fixed before any run on 30v.7):
  C1 meter : M(best key) >= 2 complete wafir hemistichs in one scanned run.
  C2 words : share of decoded word groups of the best key found in the attestation lexicon >= 0.80.
  C3 unique: share of classes on which >= 10 of the R restarts give the best run's letter >= 0.70.
  C4 score : best score >= max(witness best scores) + K * sd(witness best scores), K = --margin-sd.
SUCCESS (exploratory reading admitted to the 95 % reading rule) iff C1 and C2 and C3 and C4.
"""
import sys, json, random, subprocess, statistics, argparse, concurrent.futures, os, hashlib

L28 = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'


def read_ct(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    header = lines[0]
    groups = [[int(t) for t in g.split()] for g in lines[1].split('|')]
    return header, groups


def write_ct(header, groups, path):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(header + '\n' + ' | '.join(' '.join(map(str, g)) for g in groups) + '\n')


def run(args, ct, seed):
    out = subprocess.run([args.solver, ct, args.lm, args.lex, str(seed), str(args.restarts), str(args.iters),
                          str(args.beta), str(args.mu), str(args.maxhom)], capture_output=True, text=True, check=True)
    runs = []
    for l in out.stdout.splitlines():
        if l.startswith('R '):
            head, k = l.split('key:')
            f = head.split()
            runs.append({'restart': int(f[1]), 'score': float(f[2]), 'lm': float(f[3]), 'att': int(f[4]),
                         'nwords': int(f[5]), 'M': int(f[6]), 'key': [int(x) for x in k.split()]})
    return runs


def summarize(runs, groups):
    best = max(runs, key=lambda r: r['score'])
    nc = len(best['key'])
    used = sorted({c for g in groups for c in g})
    conv = sum(1 for c in used if sum(1 for r in runs if r['key'][c] == best['key'][c]) >= 10) / len(used)
    txt = ' '.join(''.join(L28[best['key'][c]] for c in g) for g in groups)
    return {'best_score': best['score'], 'lm': best['lm'], 'M': best['M'], 'att': best['att'],
            'nwords': best['nwords'], 'att_share': best['att'] / best['nwords'], 'convergence': conv,
            'key': best['key'], 'text': txt, 'all_scores': [r['score'] for r in runs]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('solver'); ap.add_argument('ct'); ap.add_argument('lm'); ap.add_argument('lex'); ap.add_argument('out')
    ap.add_argument('--witnesses', type=int, default=200); ap.add_argument('--restarts', type=int, default=20)
    ap.add_argument('--iters', type=int, default=200000); ap.add_argument('--beta', type=float, default=1.0)
    ap.add_argument('--mu', type=float, default=2.0); ap.add_argument('--maxhom', type=int, default=2)
    ap.add_argument('--seed', type=int, default=3007); ap.add_argument('--jobs', type=int, default=7)
    ap.add_argument('--margin-sd', type=float, default=1.0); ap.add_argument('--cle', default=None)
    ap.add_argument('--tmp', default=None)
    args = ap.parse_args()
    if os.path.exists(args.out):
        sys.exit(f'{args.out} exists: one measurement only.')
    header, groups = read_ct(args.ct)
    tmp = args.tmp or os.path.dirname(os.path.abspath(args.out))
    lens = [len(g) for g in groups]
    flat = [c for g in groups for c in g]
    jobs = [(0, args.ct, args.seed)]
    for w in range(1, args.witnesses + 1):
        rnd = random.Random(args.seed + w)
        perm = flat[:]; rnd.shuffle(perm)
        gg, k = [], 0
        for L in lens:
            gg.append(perm[k:k + L]); k += L
        p = os.path.join(tmp, f'_wit_{w:03d}.txt'); write_ct(header, gg, p)
        jobs.append((w, p, args.seed + w))
    res = {}
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as ex:
        futs = {ex.submit(run, args, p, s): (w, p) for w, p, s in jobs}
        for fu in concurrent.futures.as_completed(futs):
            w, p = futs[fu]
            _, g = read_ct(p)
            res[w] = summarize(fu.result(), g)
    real = res[0]
    wit = [res[w]['best_score'] for w in range(1, args.witnesses + 1)]
    out = {'params': vars(args), 'real': real}
    if wit:
        mx, sd, mean = max(wit), statistics.pstdev(wit), statistics.mean(wit)
        rank = 1 + sum(1 for s in wit if s >= real['best_score'])
        out['witnesses'] = {'n': len(wit), 'max': mx, 'mean': mean, 'sd': sd, 'rank_of_real': rank,
                            'z': (real['best_score'] - mean) / sd if sd else None,
                            'max_M': max(res[w]['M'] for w in res if w), 'max_att_share': max(res[w]['att_share'] for w in res if w),
                            'n_M_ge2': sum(1 for w in res if w and res[w]['M'] >= 2),
                            'scores': wit}
        c4 = real['best_score'] >= mx + args.margin_sd * sd
    else:
        c4 = None
    out['criteria'] = {'C1_meter': real['M'] >= 2, 'C2_words': real['att_share'] >= 0.80,
                       'C3_unique': real['convergence'] >= 0.70, 'C4_score': c4}
    out['verdict'] = 'SUCCESS' if all(v is True for v in out['criteria'].values()) else 'FAILURE'
    if args.cle:
        true = {}
        for l in open(args.cle, encoding='utf-8'):
            if l.startswith('#') or not l.strip(): continue
            f = l.rstrip('\n').split('\t'); true[f[0]] = f[1]
        names = [x.split('=')[1] for x in header[len('# classes: '):].split()]
        ok = sum(1 for c in flat if true.get(names[c]) == L28[real['key'][c]])
        out['calibration_sign_accuracy'] = ok / len(flat)
    for w, p, s in jobs[1:]:
        os.remove(p)
    json.dump(out, open(args.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'params'}, ensure_ascii=False)[:3000])


if __name__ == '__main__':
    main()
