"""Apply key.tsv to cipher.txt; print or write decrypt.txt and validation.tsv (--write).
A slash divides words where the reading divides them (the stone divides only by lines and two gaps)."""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
KEY = {a: b for a, b, *_ in (l.split('\t') for l in rows('key.tsv'))}
enciphered = lambda x: True
value = lambda x: KEY.get(x, '?')
def lines():
    for l in rows('cipher.txt'):
        ref, *g = l.split()
        yield ref, g
def decode():
    return [ref + ' ' + ''.join(' ' if x == '/' else value(x) for x in g) for ref, g in lines()]
if __name__ == '__main__':
    s = '# Mechanical decode: key.tsv applied to cipher.txt, nothing corrected.\n' + '\n'.join(decode()) + '\n'
    t = [x for _, g in lines() for x in g if x != '/' and enciphered(x)]
    if '--write' in sys.argv:
        (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
        v = '# model: el-phonetic\n# source: cipher.txt with key.tsv (decode.py)\n' + '\n'.join(x + '\t' + value(x) for x in t) + '\n'
        (H/'validation.tsv').write_text(v, encoding='utf8', newline='\n')
    print(s)
    print(len(t), 'enciphered signs,', len(set(t)), 'kinds')
