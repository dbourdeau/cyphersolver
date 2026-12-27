"""Apply key.tsv to cipher.txt; print or write decrypt.txt (--write)."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
KEY = {a: b for a, b, *_ in (l.split('\t') for l in rows('key.tsv'))}
def lines():
    for l in rows('cipher.txt'):
        ref, *g = l.split()
        yield ref, g
def decode():
    return [ref + ' ' + ''.join(' ' if x == '/' else KEY.get(x, '?') for x in g) for ref, g in lines()]
if __name__ == '__main__':
    s = '# Mechanical decode: key.tsv applied to cipher.txt.\n' + '\n'.join(decode()) + '\n'
    if '--write' in sys.argv: (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
    print(s)
    t = [x for _, g in lines() for x in g if x != '/']
    print(len(t), 'letters,', len(set(t)), 'kinds')
