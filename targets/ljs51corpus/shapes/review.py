"""Write a local review page for the shape groups of docs/ljs51-signs/shapes.html.

python targets/ljs51corpus/shapes/review.py

Writes output/ljs51/shapes/review/index.html (git-ignored), a standalone page with the data inline: every shape of
shapes.json with the same numbers as the site, each sign shown with the occurrence image the site uses (from
output/ljs51/shapes/occ/, crop.py). Click a sign to mark it as not belonging to its shape, and optionally give the
shape it should move to. Marks stay in the browser (localStorage) and are exported as review.json for
review_apply.py (to come). Each sign also shows its fit to the rest of its shape (cosine to the mean of the others),
so the weakest members can be put first.
"""
import collections, json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from features import OUT, sign_key

DOCS = HERE.parents[2] / 'docs'


def main():
    data = json.loads((DOCS / 'ljs51-signs/shapes.json').read_text(encoding='utf-8'))
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    signs = json.loads((DOCS / 'ljs51-book/signs.json').read_text(encoding='utf-8'))
    F = np.load(OUT / 'feat_cnn.npy')
    start = {}
    for img, lines in signs.items():
        t = 0
        for row in lines:
            start[(img, row[0])] = t
            t += len(row[3])
    tile_occ, rows = {}, collections.defaultdict(list)
    for i, o in enumerate(occ):
        tile_occ[(o['image'], start[(o['image'], o['line'])] + o['k'])] = i
        rows[sign_key(o)].append(i)
    proto = {k: (F[v].mean(0) / np.linalg.norm(F[v].mean(0))) for k, v in rows.items()}
    groups = []
    for g in data['groups']:
        items = []
        keys = []
        for c, l, let, n, img, t in g['signs']:
            i = tile_occ[(img, t)]
            k = sign_key(occ[i])
            keys.append(k)
            items.append({'c': c, 'l': l, 'let': let, 'n': n, 'f': occ[i]['file'], 'k': list(k)})
        P = np.stack([proto[k] for k in keys])
        for j, it in enumerate(items):
            rest = np.delete(P, j, axis=0).mean(0)
            it['fit'] = round(float(P[j] @ rest / (np.linalg.norm(rest) + 1e-9)), 3)
        groups.append({'id': g['id'], 'ciphers': g['ciphers'], 'family': g['family'], 'signs': items})
    page = (HERE / 'review_template.html').read_text(encoding='utf-8')
    page = page.replace('/*DATA*/null', json.dumps({'groups': groups, 'families': data['families'], 'stamp': __import__('datetime').datetime.now().strftime('%Y%m%d-%H%M%S')},
                                                    ensure_ascii=False, separators=(',', ':')))
    (OUT / 'review').mkdir(exist_ok=True)
    (OUT / 'review' / 'index.html').write_text(page, encoding='utf-8')
    print(OUT / 'review' / 'index.html', len(groups), 'shapes', sum(len(g['signs']) for g in groups), 'signs')


if __name__ == '__main__':
    main()
