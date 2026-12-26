"""Apply key.tsv to cipher.txt sign by sign; print, or write decrypt.txt and validation.tsv (--write). {clear words} are kept as they are."""
import pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and not l.startswith('#')]
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
def lines():
    for l in rows('cipher.txt'):
        ref, t = l.split(' ', 1)
        yield ref, re.findall(r'\{[^}]*\}|[^\s{}]+', t)
def dec(w): return w if w[0] == '{' else ''.join(KEY.get(c, '?') for c in w)
def signs(prefix=''): return [c for r, ws in lines() if r.startswith(prefix) for w in ws if w[0] != '{' for c in w]
if __name__ == '__main__':
    out = ['# Mechanical decode: key.tsv applied to cipher.txt sign by sign, nothing corrected. {..} = ordinary writing in the letter. ? = no value or a blot.']
    out += [r + ' ' + ' '.join(map(dec, ws)) for r, ws in lines()]
    if '--write' in sys.argv:
        (H/'decrypt.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
        (H/'validation.tsv').write_text('# model: es-golden-age\n# source: cipher.txt with key.tsv (decode.py)\n' + ''.join(f'{c}\t{KEY.get(c, "?")}\n' for c in signs()), encoding='utf8', newline='\n')
    print('\n'.join(out))
    for p in ('695r', '712r', '714r', '715', ''): s = signs(p); print(p or 'all', len(s), 'signs,', len(set(s) - {'?'}), 'kinds,', s.count('?'), 'blotted')
