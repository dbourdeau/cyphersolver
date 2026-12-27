"""Reads and counts the enciphered words of the leaf Wien 140/058. Run from this folder: python decode.py
Keys: ../key.tsv (glosses of 1721-1722, grades A and B); ../../dalonne1712keys/tables/scan094.tsv (The Hague, scan 94, same
numbers); ../../torring1718/key.tsv (the older numbering, 27 lower), used for two words only, see OLD. Writes decryption.txt."""
import re, pathlib, collections
H = pathlib.Path(__file__).resolve().parent; T = H.parent.parent
def tab(f, col=1, grades=None):
    d = collections.defaultdict(list)
    for l in f.read_text(encoding='utf-8').splitlines()[1:]:
        p = l.split('\t')
        if p[0].isdigit() and (not grades or p[2][:1] in grades): d[int(p[0])].append(p[col])
    return d
G = tab(H.parent / 'key.tsv', grades='AB'); A = tab(T / 'dalonne1712keys/tables/scan094.tsv'); O = tab(T / 'torring1718/key.tsv', grades='AB')
G[692] = ['un']   # glossed "une" (692.233) on the leaf itself, 058 right, line 12
OLD = {'693', '23'}   # the clerk's older number: 693 deux, 23 a in the letters of 1718; the newer table has 720 and 50
OPEN = {'205': 'a slip for 204, de?', '797': 'a person', '764': 'a person'}
c = collections.Counter(); out = ['# word : value from the glosses / value in the table in The Hague / class']
for w in ' '.join(l[2:] for l in (H / 'words.txt').read_text(encoding='utf-8').splitlines() if l[0] in 'LR').split():
    ns = [int(x) for x in w.split('.')]; v = ' + '.join(f"{'/'.join(G.get(n, ['-']))} | {'/'.join(A.get(n, ['-']))}" for n in ns)
    k = 'open' if w in OPEN else 'older number' if w in OLD else 'gloss' if all(n in G for n in ns) else 'table' if all(n in G or n in A for n in ns) else 'open'
    if w in OLD: v += f' ; older table: {O[ns[0]][0]}'
    if w in OPEN: v += ' ; ' + OPEN[w]
    c[k] += 1; out.append(f'{w} : {v} : {k}')
n = sum(c.values()); r = n - c['open']
s = f"{n} enciphered words without gloss: {c['gloss']} from glossed values, {c['table']} with the table, {c['older number']} by the older number, {c['open']} open (two of them persons). Read: {r} of {n} ({r/n:.3f}); without the older numbers {r-c['older number']} of {n} ({(r-c['older number'])/n:.3f})."
(H / 'decryption.txt').write_text('\n'.join(out + ['', '# ' + s]) + '\n', encoding='utf-8'); print(s)
