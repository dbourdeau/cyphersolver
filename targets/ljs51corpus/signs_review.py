"""Write a local review page for the LJS 51 sign list (docs/ljs51-signs/index.html).

python targets/ljs51corpus/signs_review.py

Writes output/ljs51/sign_review/index.html (git-ignored), with the data inline: every cipher of
docs/ljs51-signs/catalogue.json, one row per sign, every occurrence shown with its crop (output/ljs51/shapes/occ/,
shapes/crop.py). On the page a reader can
  - mark an occurrence that is not its row's sign and say what it is (another sign of the cipher, a new sign, or no
    sign at all: a divider, a fragment, two signs);
  - mark a row as the same sign as another row of the cipher (a merge);
  - open any occurrence on its manuscript line (docs/ljs51-book/detail/, the 1800-px page images) and move, resize,
    split, delete or add sign boxes on that line.
Marks stay in the browser (localStorage, per build) and are exported as ljs51-sign-review.json.
Each row also shows the two rows of the same cipher that look most like it (cosine of the CNN prototypes,
shapes/feat_cnn.npy), as a hint for merges.

The detail images are copied once into output/ljs51/sign_review/detail/. Serve output/ljs51 over http
(python -m http.server 8790 --bind 127.0.0.1 --directory output/ljs51) and open /sign_review/.
"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'shapes'))
from features import OUT  # output/ljs51/shapes

DOCS = HERE.parents[1] / 'docs'
DEST = OUT.parent / 'sign_review'


def main():
    cat = json.loads((DOCS / 'ljs51-signs/catalogue.json').read_text(encoding='utf-8'))['chains']
    signs = json.loads((DOCS / 'ljs51-book/signs.json').read_text(encoding='utf-8'))
    pages = json.loads((DOCS / 'ljs51-book/pages.json').read_text(encoding='utf-8'))
    shape_of = json.loads((DOCS / 'ljs51-signs/shape_of.json').read_text(encoding='utf-8'))['shapes']
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    F = np.load(OUT / 'feat_cnn.npy')
    idx = {(o['image'], o['line'], o['k']): i for i, o in enumerate(occ)}
    folio = {p['id']: p['label'].replace('fol. ', 'f. ') for p in pages}
    chains, used, missing = {}, set(), 0
    for c, labs in cat.items():
        rows, proto = [], {}
        for l, inst in labs.items():
            items = []
            for img, line, k, let, how in inst:
                i = idx.get((img, line, k))
                if i is None:
                    missing += 1
                items.append([img, line, k, let, how, occ[i]['file'] if i is not None else None])
                used.add(img)
            ii = [idx[(x[0], x[1], x[2])] for x in inst if (x[0], x[1], x[2]) in idx]
            if ii:
                v = F[ii].mean(0)
                proto[l] = v / (np.linalg.norm(v) + 1e-9)
            lets = {}
            for x in inst:
                if x[3]:
                    lets[x[3]] = lets.get(x[3], 0) + 1
            sh = shape_of.get(c + '/' + l)
            rows.append({'l': l, 'let': ' / '.join(sorted(lets, key=lambda a: -lets[a])), 'occ': items,
                         'shape': sh[0] if sh else None})
        L = list(proto)
        if len(L) > 1:
            M = np.stack([proto[l] for l in L])
            C = M @ M.T
            np.fill_diagonal(C, -1)
            near = {l: [[L[j], round(float(C[i, j]), 2)] for j in np.argsort(-C[i])[:2]] for i, l in enumerate(L)}
            for r in rows:
                r['near'] = near.get(r['l'], [])
        chains[c] = rows
    # the stamp follows the data, not the clock: rebuilding the page with the same catalogue keeps a reader's marks
    digest = hashlib.sha1(json.dumps([chains, sorted(used)], sort_keys=True).encode()).hexdigest()[:10]
    data = {'stamp': digest, 'chains': chains, 'folio': folio,
            'signs': {img: signs[img] for img in sorted(used) if img in signs}}
    # proposed boxes: f. 1r re-cut from its red glosses (red_recut_1r.py), offered as a starting edit of each line
    rc = OUT.parent / 'red_1r' / 'recut.json'
    if rc.exists():
        R = json.loads(rc.read_text(encoding='utf-8'))
        lines = [r for r in signs[R['image']] if r[1] == 'cipher']
        prop = {}
        for row in R['rows']:
            bx = [x for x in row['signs'] if x.get('box')]
            my = sorted((x['box'][1] + x['box'][3]) / 2 for x in bx)[len(bx) // 2]
            ln = min(lines, key=lambda r: abs((r[2][1] + r[2][3]) / 2 - my))[0]
            prop[f"{R['image']}|{ln}"] = [x['box'] for x in sorted(bx, key=lambda x: -(x['box'][0] + x['box'][2]))]
        data['proposed'] = prop
    det = DEST / 'detail'
    det.mkdir(exist_ok=True)
    for img in sorted(used):
        src = DOCS / 'ljs51-book/detail' / f'{img}.jpg'
        if src.exists() and not (det / src.name).exists():
            shutil.copy2(src, det / src.name)
    page = (HERE / 'signs_review_template.html').read_text(encoding='utf-8')
    page = page.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    (DEST / 'index.html').write_text(page, encoding='utf-8')
    print(DEST / 'index.html', len(chains), 'ciphers', sum(len(r) for r in chains.values()), 'signs',
          'build', data['stamp'], 'occurrences without a crop:', missing)


if __name__ == '__main__':
    main()
