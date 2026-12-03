"""Suggest merging small shapes into bigger ones, for approval by eye on a local page.

python targets/ljs51corpus/shapes/merge_suggest.py [--small 5] [--big 6]

Reads the current review page's data (output/ljs51/shapes/review/index.html: shape numbers as on shapes.html) and
feat_cnn.npy. For every shape of at most --small signs, the two bigger shapes (at least --big signs) whose mean is
closest to its mean. A sign of the small shape cannot join a target that already has a sign of its cipher, or that holds
a sign a review put apart from it (review_*.json: a sign taken out of a shape against the signs kept there); such signs
are shown greyed and stay apart. Writes output/ljs51/shapes/merge/index.html; the reviewer's choices are exported as
ljs51-shape-merges.json for merge_apply.py.
"""
import json, sys, datetime
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from features import OUT, prototypes, CIPHER_ALIAS


def arg(name, default):
    return int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def apart_pairs():
    pairs = set()
    for p in sorted(HERE.glob('review_*.json')):
        rv = json.loads(p.read_text(encoding='utf-8'))
        for s in rv.get('shapes', []):
            keep = [tuple(m) for m in s['keep']]
            news = [[tuple(m) for m in n] for n in s['new']]
            inside = set(keep) | {m for n in news for m in n}
            outs = [tuple(m) for m in s['members'] if tuple(m) not in inside]
            if s['how'] in ('dissolve', 'divider'):
                continue
            for o in outs:
                for k in keep:
                    pairs.add(frozenset((o, k)))
            if news and keep:
                for n in news:
                    for a in n:
                        for k in keep:
                            pairs.add(frozenset((a, k)))
    return pairs


def main():
    nsmall, nbig = arg('--small', 5), arg('--big', 6)
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    F = np.load(OUT / 'feat_cnn.npy')
    keys, P, rows = prototypes(occ, F)
    pos = {tuple(k): i for i, k in enumerate(keys)}
    page = (OUT / 'review/index.html').read_text(encoding='utf-8')
    D = json.loads(page.split('const DATA = ')[1].split(';\nconst KEY')[0])
    G = {g['id']: g for g in D['groups']}
    vec = lambda g: P[[pos[tuple(s['k'])] for s in g['signs']]]
    cent = {i: (lambda m: m / np.linalg.norm(m))(vec(g).mean(0)) for i, g in G.items()}
    apart = apart_pairs()
    kept = []                                   # pairs kept apart on an earlier merge page (merge_apply.py)
    for p in sorted(HERE.glob('review_*.json')):
        for ka in json.loads(p.read_text(encoding='utf-8')).get('kept_apart', []):
            kept.append((set(map(tuple, ka['small'])), [set(map(tuple, c)) for c in ka['candidates']]))

    def was_kept_apart(g, b):
        gs, bs = {tuple(s['k']) for s in g['signs']}, {tuple(s['k']) for s in b['signs']}
        return any(len(gs & sm) * 2 > len(gs) and any(len(bs & c) * 2 > len(bs) for c in cs) for sm, cs in kept)
    cipher = lambda k: CIPHER_ALIAS.get(k[0], k[0])
    out = []
    for g in G.values():
        if len(g['signs']) > nsmall:
            continue
        cands = sorted(((float(cent[g['id']] @ cent[b['id']]), b['id']) for b in G.values()
                        if len(b['signs']) >= nbig and len(b['signs']) > len(g['signs']) and not was_kept_apart(g, b)),
                       reverse=True)[:2]
        opts = []
        for sim, bid in cands:
            b = G[bid]
            bc = {cipher(tuple(s['k'])) for s in b['signs']}
            bk = [tuple(s['k']) for s in b['signs']]
            blocked = {}
            for s in g['signs']:
                k = tuple(s['k'])
                if cipher(k) in bc:
                    blocked[s['c'] + '|' + s['l']] = 'its cipher already has a sign in this shape'
                elif any(frozenset((k, x)) in apart for x in bk):
                    blocked[s['c'] + '|' + s['l']] = 'a review put it apart from this shape'
            # show the target's signs nearest the small shape first
            order = np.argsort(-(vec(b) @ cent[g['id']]))
            opts.append({'id': bid, 'sim': round(sim, 3), 'n': len(b['signs']), 'ciphers': b['ciphers'],
                         'signs': [b['signs'][i] for i in order[:18]], 'blocked': blocked})
        if opts:
            out.append({'id': g['id'], 'n': len(g['signs']), 'ciphers': g['ciphers'], 'signs': g['signs'], 'opts': opts})
    out.sort(key=lambda x: -x['opts'][0]['sim'])
    data = {'build': D['stamp'], 'made': datetime.datetime.now().strftime('%Y%m%d-%H%M%S'), 'suggestions': out}
    html = (HERE / 'merge_template.html').read_text(encoding='utf-8').replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    (OUT / 'merge').mkdir(exist_ok=True)
    (OUT / 'merge' / 'index.html').write_text(html, encoding='utf-8')
    print(OUT / 'merge' / 'index.html', len(out), 'small shapes;', sum(1 for x in out if x['opts'][0]['sim'] >= 0.6), 'with a candidate at 0.6 or more')


if __name__ == '__main__':
    main()
