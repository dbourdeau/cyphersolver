"""Prepare build/data.json (boxes, letters, trees) and build/atlas.png (every lettered sign of the book, 40 px cells)."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).parent; ROOT = HERE.parents[1]; B = HERE / 'build'; B.mkdir(exist_ok=True)
LIB = ROOT / 'docs/library'
sg = json.load(open(LIB / 'signs.json', encoding='utf8')); dc = json.load(open(LIB / 'decipher.json', encoding='utf8'))['pages']
pid = lambda f: f'0084_{6 + 2 * (int(f[:-1]) - 1) + (f[-1] == "v"):04d}'
FOL = '63v 12v 30v 4r 3v 49r 88v 89r 98v 1r 57v 39r 102v 50r'.split()
pages = {}
for f in FOL:
    p = pid(f); ls = []
    for n, kind, box, bx in sg[p]:
        lab = dc.get(p, {}).get('lines', {}).get(str(n), [])
        ls.append(dict(n=n, kind=kind, box=box, signs=[dict(b=b, c=(l or [None])[0], s=(l or [0, None])[1], l=(l or [0, 0, None])[2]) for b, l in zip(bx, lab + [None] * (len(bx) - len(lab)))]))
    pages[f] = dict(img=f'/docs/library/detail/{p}.jpg', lines=ls)
trees = [dict(L=t['left_branches'], R=t['right_branches'], c=t['tree_text_letter']) for t in json.load(open(ROOT / 'targets/ljs51corpus/keys_eye/63v.trees.json', encoding='utf8'))['trees']]
C = 40; COLS = 102
def cells(p):
    out = []; im = None
    for n, kind, box, bx in sg[p]:
        lab = dc.get(p, {}).get('lines', {}).get(str(n), [])
        for b, l in zip(bx, lab):
            if not l or not l[2]: continue
            if im is None: im = Image.open(LIB / f'detail/{p}.jpg').convert('L'); w, h = im.size
            g = im.crop((int(b[0]*w), int(b[1]*h), int(b[2]*w) + 1, int(b[3]*h) + 1)); g.thumbnail((C - 4, C - 4), Image.LANCZOS)
            a = np.asarray(g, np.float32); bg = np.percentile(a, 85); lo = min(np.percentile(a, 3), bg - 40)
            al = np.clip((bg - 18 - a) / max(20, (bg - 18 - lo) * .7), 0, 1) * 255
            c = np.zeros((C, C), np.uint8); y, x = (C - al.shape[0]) // 2, (C - al.shape[1]) // 2
            c[y:y + al.shape[0], x:x + al.shape[1]] = al; out.append((l[0], c))
    return out
with ThreadPoolExecutor(8) as ex: allc = [x for r in ex.map(cells, sorted(sg)) for x in r]
chains = {}; group = []
for ch, _ in allc: group.append(chains.setdefault(ch, len(chains)))
rows = -(-len(allc) // COLS); at = np.zeros((rows * C, COLS * C), np.uint8)
for i, (_, c) in enumerate(allc): r, q = divmod(i, COLS); at[r*C:r*C + C, q*C:q*C + C] = c
Image.fromarray(at).save(B / 'atlas.png')
json.dump(dict(pages=pages, trees=trees, atlas=dict(n=len(allc), cols=COLS, rows=rows, group=group, groups=list(chains))), open(B / 'data.json', 'w', encoding='utf8'), ensure_ascii=False)
print(len(allc), 'signs', len(chains), 'ciphers', at.shape, [len(x['signs']) for x in pages['63v']['lines']])
# lines of verse from the book's own plaintexts, streamed behind the pattern search
V = []
for f in sorted((ROOT / 'targets/ljs51corpus/keys_eye').glob('*.json')):
    d = json.load(open(f, encoding='utf8')); w = d.get('plaintext_words') if isinstance(d, dict) else None
    if isinstance(w, list) and 6 <= len(w) <= 24 and '63v' not in f.name: V.append(' '.join(w[:9]))
json.dump(V, open(B / 'verses.json', 'w', encoding='utf8'), ensure_ascii=False); print(len(V), 'verses')
