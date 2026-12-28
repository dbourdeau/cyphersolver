"""Apply key.tsv to cipher.txt sign by sign, nothing corrected. Run from this folder: python3 decode.py [--write]"""
import collections, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
LINES = [(l.split()[0], l.split()[1:]) for l in rows('cipher.txt')]
SIGNS = {ref: [t.rstrip('~') for t in toks if t[0] != '<'] for ref, toks in LINES}
if __name__ == '__main__':
    out = ['# Unedited output of the key: key.tsv applied to cipher.txt sign by sign (decode.py). < > = in clear.']
    for ref, toks in LINES:
        s = ''.join(' ' + t + ' ' if t[0] == '<' else KEY[t.rstrip('~')] for t in toks)
        out.append(ref + ' ' + ' '.join(s.split()))
    if '--write' in sys.argv: open(H/'decrypt.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('\n'.join(out))
    c = collections.Counter(t for s in SIGNS.values() for t in s)
    print(sum(c.values()), 'signs,', len(c), 'kinds;', ' '.join(f'{KEY[k]}={n}' for k, n in c.most_common()))
