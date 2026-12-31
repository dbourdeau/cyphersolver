#!/usr/bin/env python3
"""Decode reports 107-109 with book.tsv + key.txt; writes decryption.txt and prints the coverage. The last count of each line
leaves out repairs, conjectures and book entries that were settled from running text (book.tsv, column status).
Usage: python decode.py            (target)
       python decode.py KEY FILE   (any other file of 4-digit groups, KEY = a name in key.txt)"""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l.split('\t') for l in (H / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
BOOK = {int(r[0]): (r[1], r[2]) for r in rows('book.tsv')[1:]}
KEYS = {r[0]: (r[1], r[2].split(), r[3]) for r in rows('key.txt')}

def index(g, key):
    b, p, c = KEYS[key]
    return b.index(g[0]) * 100 + p.index(g[1:3]) * 10 + c.index(g[3]) if re.fullmatch(r'\d{4}', g) and g[1:3] in p else None

def near(i):
    a = max((k for k in BOOK if k < i), default=None); b = min((k for k in BOOK if k > i), default=None)
    return f"<{i:03d}: {BOOK[a][0] if a is not None else ''}..{BOOK[b][0] if b is not None else ''}>"

def show(g, key, fix=None):
    """returns (text, class); class: firm, repaired, conjecture, unknown, damaged"""
    i = index(fix or g, key)
    if i is None: return f'[{g}]', 'damaged'
    if i not in BOOK: return near(i) + ('{r}' if fix else ''), 'damaged' if fix else 'unknown'
    t, s = BOOK[i]
    if s == 'conjecture': return t + '[?]', 'conjecture'
    return (t + '{r}', 'repaired') if fix else (t, 'firm')

def main():
    if len(sys.argv) == 3:
        for l in open(sys.argv[2], encoding='utf-8'):
            if l.strip() and l[0] not in '#[': print(' | '.join(show(g, sys.argv[1])[0] for g in l.split() if re.fullmatch(r'[\d.?]{3,4}', g)))
        return
    fix = {(r[0], int(r[1])): (r[2], r[3]) for r in rows('repairs.tsv')}
    out = ['# Written by decode.py. {r} = group repaired, see repairs.tsv; [?] = conjecture; <nnn: a..b> = book entry not known,',
           '# with its alphabetical neighbours; [1234] = damaged group, not repaired.', '']
    rep = None; n = 0; tot = {}; gloss = {}
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('['): rep = l[1:4]; n = 0; ln = 0; tot[rep] = {}; gloss[rep] = 0; out.append(f'## report {rep}'); continue
        if not l or l[0] == '#' or rep is None: continue
        gs = [g for g in l.split() if re.fullmatch(r'[\d.]{4}', g)]; ln += 1
        if rep == '107': gs = [g for g in gs if g not in ('.163', '4744')]
        dup = rep == '108' and ln == 8          # first copy of the repeated line
        line = []
        for k, g in enumerate(gs):
            if dup: line.append(show(g, 'feb23-1920')[0]); continue
            if rep == '108' and ln == 9 and k == 3: g = '0975'   # first copy has 0975, second 6975
            n += 1; f = fix.get((rep, n))
            if f: assert f[0] == g, (rep, n, g, f)
            i = index(g, 'feb23-1920'); gloss[rep] += not f and i in BOOK and BOOK[i][1] == 'gloss'
            t, c = show(g, 'feb23-1920', f and f[1]); line.append(t); tot[rep][c] = tot[rep].get(c, 0) + 1
        out += [l, '   ' + ' | '.join(line) + ('   (first copy of the next line, not counted)' if dup else '')]
    out.append('')
    for r, d in tot.items():
        N = sum(d.values()); f = d.get('firm', 0); q = d.get('repaired', 0)
        s = f"report {r}: {N} groups; {f} read from the book ({100*f/N:.0f}%), {q} more after repair ({100*(f+q)/N:.0f}% together), {d.get('conjecture',0)} conjecture, {d.get('unknown',0)} unknown entry, {d.get('damaged',0)} damaged; {gloss[r]} ({100*gloss[r]/N:.0f}%) from the bureau's glosses alone"
        out.append(s); print(s)
    (H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
if __name__ == '__main__': main()
