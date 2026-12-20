# python3 -I build_key.py <cle_dir>  -> CLE-1908.tsv (code_norm, clear, pages, kind)
# kind: code (code != clear), plain (code == clear after normalisation), multi (several code words on one line)
import sys, os, re, unicodedata, glob
d = sys.argv[1]
def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', w)
def clean(s):
    return re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', s).replace('?', ' ')
entries = {}
for f in sorted(glob.glob(os.path.join(d, 'raw-p*.tsv'))):
    swap = False
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('#list'):
            # only raw-p0001-0045 kept the page order: swap those marked "inversées"
            swap = ('inversées' in line) and 'permut' not in line.lower()
            continue
        if line.startswith('#') or not line.strip():
            continue
        p = line.split('\t')
        if len(p) != 3:
            continue
        page, code, clear = p
        if swap:
            code, clear = clear, code
        toks = [norm(t) for t in clean(code).split()]
        toks = [t for t in toks if t]
        if not toks:
            continue
        clr = clean(clear).strip()
        if len(toks) == 1:
            kind = 'plain' if norm(clr.replace(' ', '')) == toks[0] else 'code'
            vals = [(toks[0], clr, kind)]
        else:
            ctoks = [norm(t) for t in clr.split()]
            vals = [(t, clr, 'plain' if t in ctoks else 'multi') for t in toks]
        for t, v, k in vals:
            e = entries.setdefault(t, {'clear': {}, 'pages': set(), 'kind': set()})
            e['clear'][v] = e['clear'].get(v, 0) + 1
            e['pages'].add(page); e['kind'].add(k)
out = os.path.join(d, 'CLE-1908.tsv')
with open(out, 'w', encoding='utf-8') as o:
    o.write('#code_norm\tclear(s)\tpages\tkind\n')
    for t in sorted(entries):
        e = entries[t]
        cl = ' | '.join(f'{v}×{n}' for v, n in sorted(e['clear'].items(), key=lambda x: -x[1]))
        o.write(f"{t}\t{cl}\t{','.join(sorted(e['pages'], key=int))}\t{'/'.join(sorted(e['kind']))}\n")
print(len(entries), 'entries ->', out)
