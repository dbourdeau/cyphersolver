"""Apply key.tsv to cipher.txt sign by sign; print, or write decrypt.txt and validation.tsv (--write)."""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and not l.startswith('#')]
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
def lines():
    for l in rows('cipher.txt'):
        ref, *g = l.split()
        yield ref, [x for x in g if x not in ('+', ',', '/')]
if __name__ == '__main__':
    out = ['# Mechanical decode: key.tsv applied to cipher.txt sign by sign, nothing corrected. ? = a sign without a value.']
    out += [r + ' ' + ' '.join(KEY.get(c, '?') for c in g) for r, g in lines()]
    t = [c for _, g in lines() for c in g]
    if '--write' in sys.argv:
        (H/'decrypt.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
        (H/'validation.tsv').write_text('# model: el-phonetic\n# source: cipher.txt with key.tsv (decode.py)\n' + ''.join(f'{c}\t{KEY.get(c, "?")}\n' for c in t), encoding='utf8', newline='\n')
    print('\n'.join(out)); u = [c for c in t if KEY.get(c, '?') == '?']
    print(len(t), 'signs,', len(set(t)), 'kinds,', len(u), 'without a value:', sorted(set(u)))
