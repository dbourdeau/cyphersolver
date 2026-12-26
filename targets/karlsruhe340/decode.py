"""Rebuild the alphabet from the Vienna openings (cribs.txt), add the values found from context, and read p. 110.
python decode.py          print the alphabet, the reading and the counts
python decode.py --write  also write decryption.txt
"""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).parent
rows = lambda f: [l for l in (H / f).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
key, clash = {}, []
for l in rows('cribs.txt'):
    leaf, signs, plain, _ = [x.strip() for x in l.split('|')]
    signs = signs.split()
    assert len(signs) == len(plain), (leaf, len(signs), len(plain))
    for s, p in zip(signs, plain):
        if key.setdefault(s, p) != p: clash.append((leaf, s, key[s], p))
context = {'Z': 'u', 'LB': 'l', 'SG': 's', 'OO': 'u', 'TZ': 'b', 'RO': 'r', 'TE': 'e', 'DC': 'd', 'NO': 'o', 'TA': 't', 'FM': 'm'}
first = {(0, 3): 't'}                       # the first SG stands where the word needs t; see NOTES
print('from Vienna:', key, '| clashes:', clash)
out, n, fixed = [], 0, 0
for r, l in enumerate(rows('transcription.txt')):
    line, i = '', 0
    for t in l.split():
        if t == '.': line += '.'; continue
        s = t.rstrip('-')
        line += first.get((r, i)) or key.get(s) or context[s]
        line += '-' if t.endswith('-') else ''
        n += 1; fixed += s in key; i += 1
    out.append(line)
print('\n'.join(out)); print(f'{n} signs, {fixed} with a value fixed by the Vienna text, {n - fixed} from context')
if '--write' in sys.argv: (H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
