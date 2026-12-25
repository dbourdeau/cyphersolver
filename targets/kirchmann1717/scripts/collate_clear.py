"""collate_clear.py A_DIR B_DIR OUT_DIR: collate the two clear-text readings of N1 under RULE_N1_CLEAR.md (point 3).
Writes OUT_DIR/PLACES.tsv (unequal stretches) and OUT_DIR/MERGED_<page>.tsv (A's text with places as @D###@). Claude Opus 5.5, 21 Dec 2026."""
import sys, re, unicodedata, difflib, csv
from pathlib import Path
A, B, O = map(Path, sys.argv[1:4]); O.mkdir(parents=True, exist_ok=True)
def norm(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn').replace('ſ', 's')
    w = re.sub(r"[^\w#\[\]?:]", '', w).replace('v', 'u').replace('j', 'i')
    return w
def toks(path):
    out = []
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') and '\t' not in l: continue
        f = l.rstrip('\n').split('\t')
        if len(f) < 3 or not f[1].strip().lstrip('-').isdigit(): continue
        ws = f[2].split()
        # join a word cut at the line end with its continuation
        for w in ws: out.append([f[1], w])
    j = []
    for ln, w in out:
        if j and j[-1][1].endswith('-') and len(j[-1][1]) > 1 and j[-1][0] != ln:
            j[-1][1] = j[-1][1][:-1] + w; continue
        j.append([ln, w])
    return [(ln, w, norm(w)) for ln, w in j if norm(w)]
places = []; n = 0
for fa in sorted(A.glob('*.tsv')):
    page = fa.stem; fb = B / fa.name
    ta, tb = toks(fa), toks(fb) if fb.exists() else []
    sm = difflib.SequenceMatcher(a=[x[2] for x in ta], b=[x[2] for x in tb], autojunk=False)
    merged = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            merged += [(ta[i][0], ta[i][1]) for i in range(i1, i2)]; continue
        n += 1; pid = f'D{n:03d}'
        a = ' '.join(x[1] for x in ta[i1:i2]); b = ' '.join(x[1] for x in tb[j1:j2])
        line = ta[i1][0] if i1 < len(ta) else (ta[-1][0] if ta else '?')
        before = ' '.join(x[1] for x in ta[max(0, i1 - 4):i1]); after = ' '.join(x[1] for x in ta[i2:i2 + 4])
        places.append((pid, page, line, before, a, b, after))
        merged.append((line, f'@{pid}@'))
    with open(O / f'MERGED_{page}.tsv', 'w', encoding='utf-8') as f:
        f.write('line\ttoken\n'); [f.write(f'{l}\t{w}\n') for l, w in merged]
with open(O / 'PLACES.tsv', 'w', encoding='utf-8') as f:
    f.write('id\tpage\tline_A\tbefore\tA\tB\tafter\n'); [f.write('\t'.join(p) + '\n') for p in places]
print(len(places), 'places')
