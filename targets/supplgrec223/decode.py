"""Apply key.tsv to cipher.txt; print or write decrypt.txt (--write). Groups are kept apart by spaces, as in cipher.txt."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
KEY = {a: b for a, b, *_ in (l.split('\t') for l in rows('key.tsv'))}
def lines():
    for l in rows('cipher.txt'):
        ref, *g = l.split()
        yield ref, [[(s.rstrip('?'), s.endswith('?')) for s in x.split('+')] if x not in '.:' else x for x in g]
def decode():
    return [ref + ' ' + ' '.join(g if isinstance(g, str) else ''.join(KEY.get(s, '?') for s, _ in g) for g in gs) for ref, gs in lines()]
if __name__ == '__main__':
    s = '# Mechanical decode: key.tsv applied to cipher.txt, one group = one group of signs.\n' + '\n'.join(decode()) + '\n'
    if '--write' in sys.argv: (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
    print(s)
    t = [s for _, gs in lines() for g in gs if not isinstance(g, str) for s in g]
    print(len(t), 'signs,', len({a for a, _ in t}), 'kinds,', sum(q for _, q in t), 'marked doubtful')
