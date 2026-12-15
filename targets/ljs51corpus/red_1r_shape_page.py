"""Write a local page for checking the shape groups of 1r.2 (f. 1r) by the reader's tracings, outliers first.

python targets/ljs51corpus/red_1r_shape_page.py <proposal_groups.json> <transcription.tsv>

Reads the per-sign pictures of red_1r_group_page.py (output/ljs51/red_1r/group/img: <id>_t tracing, <id>_s ink) and
the colour-separated crops of red_1r_gloss_page.py (gloss/img/<id>_dc). Distances between signs are chamfer
distances between the tracings (untraced signs use their ink). Each group lists its signs worst fit first (fit = mean
distance to the group's other signs); a sign far above the group's spread is marked as a likely outlier. Signs in no
group are listed with the three nearest groups. The reader flags outliers and says where each goes; saved in the
browser, exported as ljs51-1r2-shapes.json. Page: output/ljs51/red_1r/shapes/index.html.
"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

HERE = Path(__file__).resolve().parent
OUTD = Path(r'C:/Users/dbour/cypher/output/ljs51/red_1r')


def mask(sid):
    t = OUTD / 'group/img' / f'{sid}_t.png'
    if t.exists():
        return np.asarray(Image.open(t).convert('L')) < 128, True
    a = np.asarray(Image.open(OUTD / 'group/img' / f'{sid}_s.png').convert('L').resize((100, 100)))
    return a < np.percentile(a, 12), False


def cham(a, b):
    if not a.any() or not b.any():
        return 99.0
    da, db = distance_transform_edt(~a), distance_transform_edt(~b)
    return float((da[b].mean() + db[a].mean()) / 2)


def main():
    prop = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    rows = [r for r in csv.DictReader((l for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    letter = {}
    for r in rows:
        sid = r['sign'].rstrip('ab')
        if r['conf'] == 'sure' and r['gloss'] not in ('', '?'):
            letter[sid] = (letter.get(sid, '') + r['gloss']) if r['sign'].endswith(('a', 'b')) else r['gloss']
    ids = sorted({p.stem.rsplit('_', 1)[0] for p in (OUTD / 'group/img').glob('*_s.png')},
                 key=lambda s: (int(s.split('.')[0]), int(s.split('.')[1])))
    M = {s: mask(s) for s in ids}
    n = len(ids); D = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            D[i, j] = D[j, i] = cham(M[ids[i]][0], M[ids[j]][0])
    ix = {s: i for i, s in enumerate(ids)}
    groups = []
    member = {}
    for gi, (name, mem) in enumerate(prop.items()):
        mem = [s for s in mem if s in ix]
        for s in mem:
            member[s] = gi
        fits = {}
        for s in mem:
            others = [ix[o] for o in mem if o != s]
            fits[s] = round(float(np.mean(D[ix[s], others])), 2) if others else 0.0
        vals = list(fits.values())
        med = float(np.median(vals)) if vals else 0
        spread = float(np.median([abs(v - med) for v in vals])) if vals else 0
        items = [{'id': s, 'fit': fits[s], 'out': len(mem) > 2 and fits[s] > med + max(1.0, 2.5 * spread), 'traced': M[s][1], 'letter': letter.get(s, '')}
                 for s in sorted(mem, key=lambda s: -fits[s])]
        groups.append({'n': gi + 1, 'name': name, 'items': items})
    alone = []
    for s in ids:
        if s in member:
            continue
        near = []
        for g in groups:
            if g['items']:
                near.append((round(float(np.mean([D[ix[s], ix[it['id']]] for it in g['items']])), 2), g['n']))
        near.sort()
        alone.append({'id': s, 'traced': M[s][1], 'letter': letter.get(s, ''), 'near': near[:3]})
    # every sign without a read red letter: the read signs that look most like it (the letter it would take)
    unread = []
    readids = [s for s in ids if letter.get(s)]
    for s in ids:
        if letter.get(s):
            continue
        near = sorted((round(float(D[ix[s], ix[o]]), 2), o) for o in readids if o != s)[:6]
        unread.append({'id': s, 'traced': M[s][1], 'group': member.get(s), 'near': [{'id': o, 'd': d, 'letter': letter[o]} for d, o in near]})
    data = {'groups': groups, 'alone': alone, 'unread': unread}
    data['stamp'] = hashlib.sha1(json.dumps(data, ensure_ascii=False).encode()).hexdigest()[:8]
    out = OUTD / 'shapes'; out.mkdir(exist_ok=True)
    page = (HERE / 'red_1r_shape_template.html').read_text(encoding='utf-8')
    (out / 'index.html').write_text(page.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False)), encoding='utf-8')
    print(out / 'index.html', len(unread), 'unread signs;', len(groups), 'groups', sum(len(g['items']) for g in groups), 'in groups,', len(alone), 'alone',
          sum(it['out'] for g in groups for it in g['items']), 'marked as likely outliers')


if __name__ == '__main__':
    main()
