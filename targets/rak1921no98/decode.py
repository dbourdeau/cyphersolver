"""RAK to 6HG, 1921: sliding strip of 29 numbers with ten row markers. Standard library only.
    python decode.py            write decryption.txt (repairs of repairs.tsv used, their letters in [ ])
    python decode.py --raw      print the output without any repair
    python decode.py --check    compare with decryption.txt"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
K = json.loads(rd('key.json')); S, A, M = K['strip'], K['alphabet'], K['markers']
REP = {} if '--raw' in sys.argv else {l.split('\t')[0]: l.split('\t')[1].split() for l in rd('repairs.tsv').splitlines()[1:]}
g = ' '.join(l for l in rd('transcription.txt').splitlines() if not l.startswith('#')).replace('|', ' ').split()
nums = []
for x in g:
    raw = [x[i:i + 2] for i in (0, 2, 4)]
    new = REP.get(x, raw)
    odd = '.' in x                            # figures lost: the numbers that stand on the sheet are not marked
    nums += [(n, n != r and not (odd and n in x)) for n, r in zip(new, raw)]
runs, cur = [], []
for n, fixed in nums:
    if n in M: runs.append((M.index(n), cur)); cur = []
    else: cur.append((n, fixed))
runs.append(((runs[-1][0] + 1) % 10, cur))     # the last run has no marker
out = []
for row, run in runs:
    s = ''
    for n, fixed in run:
        c = A[(S.index(n) + row - 3) % 29] if n in S else '?'
        s += f'[{c}]' if fixed else c
    out.append(s)
text = '# Output of the key, run by run. [ ] = a letter from a repaired number, ? = no value.\n' + '\n'.join(out) + '\n'
if '--raw' in sys.argv: print(text); sys.exit()
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text
    print('same' if ok else 'DIFFERS', len(g), 'groups'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
