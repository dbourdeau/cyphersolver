"""Mount transcription, decryption and French reading. Usage: python3 -I -B monter.py WORKDIR TARGETDIR"""
import csv, glob, os, re, sys
W, T = sys.argv[1:3]
sys.path.insert(0, W + '/tools')
from copies import bare
from seq import pages, null
V = W + '/verification'
rd = lambda p: list(csv.reader(open(p, encoding='utf-8'), delimiter='\t'))[1:]
K = {r[0]: (r[1], r[2]) for r in rd(V + '/key-2.tsv')}
for d in ('transcription', 'decryption', 'reading'):
    os.makedirs(f'{T}/{d}', exist_ok=True)


def wr(p, s):
    open(f'{T}/{p}', 'x', encoding='utf-8', newline='\n').write(s)


def words(p):
    out, page = [], None
    for l in open(p, encoding='utf-8'):
        l = l.strip()
        if l.startswith('@'):
            page = l[1:]
        elif l and l[0] != '#':
            out += [(page, e.partition('=')[0].split('+'), e.partition('=')[2]) for e in l.split()]
    return out


def st(n, w):
    g = [K.get(x, K.get('b' + x) if x == '12' else None) for x in n]
    if w == '#':
        return 'other'
    m = g.count(None)
    if w == '-' or m * 2 >= len(g):
        return 'open'
    if m or w.endswith('?'):
        return 'weak'
    return 'sure' if all(e[1] in 'AB' for e in g) else 'probable'


def show(n, w):
    s, x = st(n, w), w.rstrip('?').replace('_', ' ')
    return {'other': '‹*' + '.'.join(n) + '›', 'open': '‹' + '.'.join(n) + '›', 'weak': f'[{x}]', 'sure': x, 'probable': '{' + x + '}'}[s]


HEAD = '''**Bold** = in cipher. {word} = probable: it needs a value found from the sense and the alphabetical order (grade C or D). [word] = weak. ‹numbers› = open; with a star, second code. Clear words as the copy has them; cancelled words left out. Accents and u/v in cipher words are ours. Made by program from verification/words.txt and the copies.
'''
total = {}
for name, copies, wf, title in (('drafts', 'nouvelles', 'words.txt', 'pages read before, copied again'), ('control-pages', 'inedites-A', 'words-new.txt', 'pages not copied before')):
    pg = pages(f'{W}/copies/{copies}')
    ws = words(f'{V}/{wf}')
    md = [f'# BayHStA, Gesandtschaft Wien 215, 226 and 227, French drafts of Mörmann, 1733-1734: {title}\n', HEAD]
    it = iter(ws)
    left, cur, dec = [], None, {}
    vol = None
    for p, l in pg.items():
        if p[:3] != vol and copies == 'nouvelles':
            left, vol = [], p[:3]
        if not any(a == 'C' and not null(bare(x)) for a, x in l):
            continue
        md.append(f'\n## Wien {p[:3]}, image {p[4:].replace(" L", ", left").replace(" R", ", right")}\n')
        line, raw = [], []
        for a, x in l:
            if a == 'T':
                line.append(('T', x))
                raw.append('"' + x + '"')
                continue
            b = bare(x)
            if null(b):
                continue
            e = K.get(b, K.get('b12') if b == '12' else None)
            v = e[0].split(' (')[0] if e else None
            raw.append(f'<{x}>' if not e else '{' + v + '}' if e[1] == 'C' else f'[{v}]' if e[1] == 'D' else v)
            if not left:
                _, n, w = next(it)
                left = list(n)
                line.append(('C', show(n, w)))
            if left.pop(0) != b:
                sys.exit(f'order lost at {p} {x}')
        out = []
        for a, x in line:
            if out and out[-1][0] == a:
                out[-1][1].append(x)
            else:
                out.append((a, [x]))
        md.append(' '.join('**' + ' '.join(x) + '**' if a == 'C' else ' '.join(x) for a, x in out).replace("' ", "'") + '\n')
        dec.setdefault('wien' + p[:7], []).append(f'# {p}\n' + ' '.join(raw) + '\n')
    if next(it, None):
        sys.exit('words left')
    wr(f'reading/{name}.md', '\n'.join(md))
    for d, s in dec.items():
        wr(f'decryption/{d}.txt', '# Unedited output of key.tsv. {value} grade C, [value] grade D, <number> without value; nulls left out; "clear text"\n' + ''.join(s))
    for f in sorted(glob.glob(f'{W}/copies/{copies}/*.txt')):
        if 'wien' + os.path.basename(f)[:-4] in dec:
            wr('transcription/wien' + os.path.basename(f), open(f, encoding='utf-8').read())
    c = {}
    for _, n, w in ws:
        c[st(n, w)] = c.get(st(n, w), 0) + 1
    print(name, len(dec), c)
