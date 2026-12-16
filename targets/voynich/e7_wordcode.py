"""e7_wordcode.py -- one-word-per-word codes of real texts: predictability against the manuscript's, within its vocabulary.
e7_PREREG.md.   usage: PYTHONUTF8=1 python e7_wordcode.py   (writes results/e7.json, results/e7.md)
"""
import re, os, sys, glob, json, random, hashlib, collections
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4, b3_bakeoff as b3, d1_wordclass as d1

N = 34774; B = 7685


def texts():
    fs = sorted(glob.glob(os.path.join(_HERE, 'data', 'corpora', 'corp_*.txt')) + glob.glob(os.path.join(_HERE, 'data', 'corpora', 'bible_*.txt')))
    fs.append(os.path.join(_HERE, 'data', 'corpora', 'corpus_it.txt'))
    for f in fs:
        w = re.findall(r'[^\W\d_]+', open(f, encoding='utf-8', errors='replace').read().lower())
        if len(w) < N * 1.3: continue
        s = int(len(w) * 0.2); yield os.path.basename(f)[:-4], w[s:s + N]


def homophones(ws, rng):
    c = collections.Counter(ws); F = B - len(c)
    if F <= 0: return list(ws), len(c)
    tot = sum(c.values()); share = {w: F * n / tot for w, n in c.items()}
    forms = {w: 1 + int(share[w]) for w in c}; left = F - sum(int(v) for v in share.values())
    for w in sorted(c, key=lambda w: share[w] - int(share[w]), reverse=True)[:left]: forms[w] += 1
    out = [f'{w}#{rng.randrange(forms[w])}' for w in ws]
    return out, len(set(out))


def nulls(ws, rng, rate):
    F = B - len(set(ws))
    if F <= 0: return None, None
    out = []; it = iter(ws)
    for _ in range(N):
        out.append(f'~{rng.randrange(F)}' if rng.random() < rate else next(it))
    return out, len(set(out))


def measure(ws, skel):
    pages = a4.pour(ws, skel)
    acc, _ = b3.predictability(pages)
    return {'tok_acc': acc, 'lag1': d1.lag_test(ws)['lags'][1]['excess']}


def main():
    B7 = json.load(open(os.path.join(_HERE, 'results', 'b7.json')))
    real = B7['full']['voynich_ZL']['i_tok_acc']; tol = B7['tol_full']['i_tok_acc']; rl = B7['h6']['voynich_ZL']['h6_lag1']
    zl = b3.load_zl_lang(); skel = a4.skeleton(zl)
    R = {'prereg_sha256': hashlib.sha256(open(os.path.join(_HERE, 'e7_PREREG.md'), 'rb').read()).hexdigest(),
         'real_tok_acc': real, 'tol': tol, 'real_lag1': rl, 'budget': B, 'texts': {}}
    L = ['# e7: one-word-per-word codes of real texts against the manuscript', '',
         f'Manuscript: tok pred {real:.4f} (tolerance {tol:.4f}), lag-1 MI {rl:.3f}, 6,986 types; budget {B} types.', '',
         '| text | types | plain tok pred | homophones: types, tok pred, lag 1 | nulls 25%: tok pred | nulls 50%: tok pred | within tolerance |', '|---|---|---|---|---|---|---|']
    for name, ws in texts():
        rng = random.Random(1); ty = len(set(ws)); r = {'types': ty, 'within_budget': ty <= B}
        r['plain'] = measure(ws, skel)
        h, ht = homophones(ws, rng); r['homophones'] = dict(measure(h, skel), types=ht)
        for rate in (0.25, 0.5):
            x, xt = nulls(ws, rng, rate)
            r[f'nulls{int(rate*100)}'] = dict(measure(x, skel), types=xt) if x else None
        ok = lambda v: v is not None and abs(v['tok_acc'] - real) <= tol
        r['reached'] = {k: bool(ok(r[k])) for k in ('plain', 'homophones', 'nulls25', 'nulls50')}
        R['texts'][name] = r
        nv = lambda k: f"{r[k]['tok_acc']:.3f}" if r[k] else 'over budget'
        L.append(f"| {name} | {ty}{'' if ty <= B else ' (over)'} | {r['plain']['tok_acc']:.3f} | {r['homophones']['types']}, {r['homophones']['tok_acc']:.3f}, {r['homophones']['lag1']:.3f} | "
                 f"{nv('nulls25')} | {nv('nulls50')} | {', '.join(k for k, v in r['reached'].items() if v) or 'none'} |")
        print(L[-1], flush=True)
    inb = [n for n, r in R['texts'].items() if r['within_budget'] and (r['reached']['plain'] or r['reached']['homophones'])]
    R['reading'] = 'S' if inb else 'X'; R['reached_within_budget'] = inb
    L += ['', f"Reading: {R['reading']}" + (f" ({', '.join(inb)})" if inb else '')]
    json.dump(R, open(os.path.join(_HERE, 'results', 'e7.json'), 'w'), indent=1)
    open(os.path.join(_HERE, 'results', 'e7.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(L[-1])


if __name__ == '__main__':
    main()
