"""Apply key.tsv to cipher.txt and numeral_key.tsv to numeral.txt; print or write decrypt.txt (--write)."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
def key(f): return {a: b for a, b, *_ in (l.split('\t') for l in rows(f))}
def decode(text, k):
    out = []
    for l in rows(text):
        ref, *g = l.split()
        out.append(ref + ' ' + ''.join(x if x[0] == '{' else k.get(x, '?') for x in g))
    return out
if __name__ == '__main__':
    t = ['# right-hand block, invented signs (key.tsv)'] + decode('cipher.txt', key('key.tsv')) + ['# left-hand block, numeral cipher (numeral_key.tsv)'] + decode('numeral.txt', key('numeral_key.tsv'))
    s = '\n'.join(t) + '\n'
    if '--write' in sys.argv: (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
    print(s)
    toks = [x for l in rows('cipher.txt') for x in l.split()[1:]]
    print('right block:', len(toks), 'signs,', sum(x != '?' for x in toks), 'identified,', len({x for x in toks if x != '?'}), 'kinds')
    n = [x for l in rows('numeral.txt') for x in l.split()[1:] if x[0] != '{']
    print('left block:', len(n), 'letters')
