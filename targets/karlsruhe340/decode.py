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
context = {'Z': 'a', 'LB': 'g', 'SG': 's', 'OO': 'u', 'TZ': 'b', 'RO': 'r', 'TE': 'e', 'DC': 'u', 'NO': 'o', 'TA': 't'}   # Bischoff 1952; DC doubtful (u or d)
first = {(0, 3): 'n'}                       # the first SG is n, the shape of nun in Clm 14725 f. 20r; see NOTES
print('from Vienna:', key, '| clashes:', clash)
out, n, fixed = [], 0, 0
for r, l in enumerate(rows('transcription.txt')):
    line, i = '', 0
    for t in l.split():
        if t == '.': line += '.'; continue
        s = t.rstrip('-')
        if s == 'FM': continue                  # closing mark, not a letter
        line += first.get((r, i)) or key.get(s) or context[s]
        line += '-' if t.endswith('-') else ''
        n += 1; fixed += s in key; i += 1
    out.append(line)
print('\n'.join(out)); print(f'{n} letter signs and a closing mark, {fixed} with a value fixed by the Vienna text, {n - fixed} from context')
if '--write' in sys.argv: (H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
