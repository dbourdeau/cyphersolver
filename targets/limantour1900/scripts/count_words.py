"""Check texts/words_new.txt against transcription.txt and the FROZEN key; count words. A word outside { } must come out of the frozen key as written."""
import pathlib, re, unicodedata
T = pathlib.Path(__file__).resolve().parent.parent
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum() and c.isascii())
key = {p[0]: p[1] for p in (l.split('\t') for l in (T / 'verification/frozen/final/cle-Z.tsv').read_text(encoding='utf-8').splitlines()[1:])}
G, d = {}, None
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('@'): d = l[1:6]; G[d] = []
    elif d and not l.startswith(('/', '#')): G[d] += [t.replace('(?)', '') for t in re.sub(r'"[^"]*"', ' ', l).split()]
tot = [0, 0, 0, 0]; res = {}
for l in (T / 'texts/words_new.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#'): continue
    if l.startswith('@'):
        d = l[1:6]; res[d] = [0, 0, 0]; g = G[d]
        if d == '15127': s = ' '.join(key.get(x, '.') for x in g).split(); i = next(k for k in range(len(s)) if s[k:k+4] == ['porque', 'ho', 'm', 'bre']); g = g[i:]
        i = 0; continue
    for t in l.split():
        w, n = t.rsplit(':', 1); n = int(n); raw = fold(''.join(key.get(x, '.') for x in g[i:i+n]))
        if w == '[...]': res[d][2] += 1
        elif w[0] == '{': res[d][1] += 1; print(f'  {d} {w}: {"-".join(g[i:i+n])} = {" ".join(key.get(x, "?") for x in g[i:i+n])}')
        else: assert raw == fold(w), (d, w, g[i:i+n], raw); res[d][0] += 1
        i += n
    if d != '15127': end = i
for d, (a, b, c) in res.items(): print(f'{d}: {a} clean, {b} not sure, {c} not read, of {a+b+c}: {a/(a+b+c):.3f}')
a, b, c = map(sum, zip(*res.values())); print(f'all: {a} clean, {b} not sure, {c} not read, of {a+b+c}: {a/(a+b+c):.3f}')
for d in ('15106', '15125'): print(d, 'groups', len(G[d]))
