"""Write docs/ljs51-signs/shapes.json, the data of shapes.html (the signs of LJS 51 grouped by shape across ciphers).

python targets/ljs51corpus/shapes/page.py [--feat cnn]

Reads output/ljs51/shapes/clusters_<feat>.json (cluster.py) and occ.json, the site's catalogue and signs.json (for the
glyph-sprite tile of each sign). For each group shared by two or more ciphers: its signs (cipher, label, letter,
occurrences, sprite tile), its letters, folio range, and a shape family from the median loop / junction / dot counts of
its occurrences. Prints the headline figures used on the page.
"""
import json, re, sys, collections
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from features import OUT, topo_one, sign_key

DOCS = HERE.parents[2] / 'docs'


def folio_key(c):
    m = re.match(r'(\d+)([rv])', c)
    return int(m.group(1)) * 2 + (m.group(2) == 'v') if m else 999


def shape_counts(x):
    """[closed loops, stroke ends, junctions, dots] of one 64-px crop; junctions counted as clusters, spurs ignored"""
    from scipy import ndimage
    from skimage.morphology import skeletonize
    m = ndimage.binary_closing(x > 0.35, iterations=1)
    lab, n = ndimage.label(m)
    if not n:
        return [0, 0, 0, 0]
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    dots = int(((sizes < 0.12 * sizes.max()) & (sizes >= 4)).sum())
    body = np.isin(lab, [i + 1 for i in range(n) if sizes[i] >= 0.12 * sizes.max()])
    hl, nh = ndimage.label(~body)
    border = set(np.unique(np.concatenate([hl[0], hl[-1], hl[:, 0], hl[:, -1]])))
    hs = ndimage.sum(~body, hl, range(1, nh + 1)) if nh else []
    loops = sum(1 for i, s in enumerate(hs, 1) if i not in border and s >= 8)
    sk = skeletonize(body)
    k3 = np.ones((3, 3), int)

    def nbr(s):
        return ndimage.convolve(s.astype(int), k3, mode='constant') - 1
    # prune spurs: peel endpoints about two stroke widths (corner forks of a thick pen vanish, real strokes only shorten)
    width = 2 * float(np.median(ndimage.distance_transform_edt(body)[sk])) if sk.any() else 2
    p = sk.copy()
    for _ in range(int(round(2.2 * width)) + 2):
        e = (nbr(p) == 1) & p
        if not e.any():
            break
        p &= ~e
    nb = nbr(p)
    _, junc = ndimage.label(ndimage.binary_dilation((nb >= 3) & p, iterations=2))
    ends = int(((nb == 1) & p).sum())
    return [loops, ends, int(junc), dots]


def family(t):
    loops, ends, junc, dots = t
    if dots >= 1:
        return 'dots'
    if loops >= 2:
        return 'loops2'
    if loops == 1:
        return 'loop'
    if ends >= 3:                     # stroke ends after pruning: an open stroke has 2, a T or Y 3, an X or H 4
        return 'crossed'
    return 'open'


FAMILIES = {'loops2': 'two or more closed loops', 'loop': 'one closed loop', 'crossed': 'crossed and branched strokes',
            'open': 'open strokes, hooks and bends', 'dots': 'with dots'}


def main():
    feat = sys.argv[sys.argv.index('--feat') + 1] if '--feat' in sys.argv else 'cnn'
    cl = json.loads((OUT / f'clusters_{feat}.json').read_text(encoding='utf-8'))
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    F = np.load(OUT / f'feat_{feat}.npy')
    signs = json.loads((DOCS / 'ljs51-book/signs.json').read_text(encoding='utf-8'))
    rows = collections.defaultdict(list)
    for i, o in enumerate(occ):
        rows[sign_key(o)].append(i)
    start = {}
    for img, lines in signs.items():
        t = 0
        for row in lines:
            start[(img, row[0])] = t
            t += len(row[3])
    out = []
    for g in cl['groups']:
        if g['ciphers'] < 2:
            continue
        items, topo = [], []
        for c, l in g['signs']:
            ids = rows[(c, l)]
            # the tile: the occurrence nearest the sign's average (the first one is sometimes stained or broken)
            m = F[ids].mean(0)
            o = occ[ids[int(np.argmax(F[ids] @ m))]]
            lt = collections.Counter(occ[i]['letter'] for i in ids if occ[i]['letter'])
            # link to the catalogue row of that occurrence (a pooled 47r.1 label may have no row under 20r.8+47r.1)
            items.append([o['cipher'], o['label'], lt.most_common(1)[0][0] if lt else '', len(ids), o['image'], start[(o['image'], o['line'])] + o['k']])
            for i in ids[:6]:
                topo.append(shape_counts(np.asarray(Image.open(OUT / "occ" / occ[i]["file"]), np.float32) / 255))
        items.sort(key=lambda x: (folio_key(x[0]), x[0]))
        t = np.median(np.array(topo), axis=0)
        letters = collections.Counter()
        for it in items:
            if it[2]:
                letters[it[2]] += 1          # one vote per cipher sign, not per occurrence
        lettered = sum(letters.values())
        out.append({'signs': items, 'ciphers': g['ciphers'], 'occ': g['occurrences'],
                    'letters': letters.most_common(), 'loyal': round(letters.most_common(1)[0][1] / lettered, 2) if lettered else 0,
                    'first': min(folio_key(x[0]) for x in items), 'last': max(folio_key(x[0]) for x in items),
                    'family': family(t), 'cohesion': round(g['cohesion'], 3)})
    out.sort(key=lambda r: (-r['ciphers'], -r['occ']))
    for i, r in enumerate(out):
        r['id'] = i + 1
    listed = sum(len(v) for v in json.loads((DOCS / 'ljs51-signs/catalogue.json').read_text(encoding='utf-8'))['chains'].values())
    nsigns = len(rows)          # the sign list's rows, with the 20r.8 / 47r.1 halves of one cipher pooled (features.sign_key)
    data = {'note': 'Signs of Penn LJS 51 grouped by shape across ciphers (targets/ljs51corpus/shapes). signs: [cipher, label, letter, occurrences, image, sprite tile].',
            'families': FAMILIES, 'total_signs': nsigns, 'listed_signs': listed, 'groups': out}
    (DOCS / 'ljs51-signs/shapes.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    # every sign-list row (cipher/label) that belongs to a shape of 2+ ciphers -> [shape id, ciphers]: read by the key
    # surfaces (cipher-page key tables, sign list, 3D book, visual keys) to link each sign to its shape
    gid = {}
    for r in out:
        for c, l, *_ in r['signs']:
            gid[sign_key({'cipher': c, 'label': l})] = (r['id'], r['ciphers'])
    shape_of = {}
    for o in occ:
        k = sign_key(o)
        if k in gid:
            shape_of[f"{o['cipher']}/{o['label']}"] = list(gid[k])
    (DOCS / 'ljs51-signs/shape_of.json').write_text(json.dumps({'note': 'cipher/label -> [shape id on shapes.html, ciphers in that shape] (targets/ljs51corpus/shapes/page.py)', 'shapes': shape_of}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    big = [r for r in out if r['ciphers'] >= 3]
    print('groups 2+:', len(out), ' 3+:', len(big), ' 10+:', sum(r['ciphers'] >= 10 for r in out), ' 30+:', sum(r['ciphers'] >= 30 for r in out))
    print('signs in 3+ groups:', sum(len(r['signs']) for r in big), 'of', nsigns)
    print('families:', collections.Counter(r['family'] for r in big))
    loyal = sorted([r for r in big if r['ciphers'] >= 5], key=lambda r: -r['loyal'])[:8]
    for r in loyal:
        print('loyal', r['id'], r['ciphers'], r['loyal'], r['letters'][:3])
    span = sorted(big, key=lambda r: r['last'] - r['first'])[:8]
    for r in span:
        print('narrow', r['id'], r['ciphers'], r['first'] // 2, r['last'] // 2, r['letters'][:2])
    for r in out[:6]:
        print('top', r['id'], r['ciphers'], r['family'], r['letters'][:5], len(r['letters']))


if __name__ == '__main__':
    main()
