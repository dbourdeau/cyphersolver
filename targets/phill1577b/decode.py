"""Apply key.tsv to cipher.txt sign by sign, nothing corrected. Run from this folder: python3 decode.py [--write]"""
import collections, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in rows('key.tsv')}
LINES = [(l.split()[0], l.split()[1:]) for l in rows('cipher.txt')]
SIGNS = {ref: [t for t in toks if t[0] != '<' and t not in ('--', '·')] for ref, toks in LINES}
VOWELS = ['η', 'θι', "[O']", '[OU]', '[ZI]']
if __name__ == '__main__':
    out = ['# Unedited output of the key: key.tsv applied to cipher.txt sign by sign (decode.py). < > = in clear; · = the writer\'s point.']
    for ref, toks in LINES:
        s = ''.join('' if t == '--' else ' ' + t + ' ' if t[0] in '<·' else KEY.get(t, t) for t in toks)
        out.append(ref + ' ' + ' '.join(s.split()))
    if '--write' in sys.argv: open(H/'decrypt.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('\n'.join(out))
    c = collections.Counter(t for s in SIGNS.values() for t in s)
    print(sum(c.values()), 'signs, of which', sum(c[v] for v in VOWELS), 'vowel signs:', ' '.join(f'{v}={c[v]}' for v in VOWELS), '; kinds', len(c))
