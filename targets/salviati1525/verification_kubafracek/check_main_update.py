#!/usr/bin/env python3
"""Check the update of the main files of 2026-12-25. usage (from this folder): python check_main_update.py > check_main_update.txt
1. transcription/f*.txt equals transcription_v2.txt (the 14 corrections and nothing else); lists the lines that changed.
2. decryption.txt, old and new, is what decode.py gives.
3. count.py on the old reading (before_2026-12-25/) and on the new one; words that differ between the two.
4. Signs and labels of the eight pages, old and new."""
import os, re, sys, subprocess, difflib
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H); O = os.path.join(H, 'before_2026-12-25')
sys.path.insert(0, M); from decode import key, dec, items
rd = lambda *p: open(os.path.join(*p), encoding='utf8').read()
P = '54r 54v 55r 55v 56r 56v 57r 57v'.split(); K = key(os.path.join(M, 'key.tsv'))
v2 = dict(re.findall(r'^== (\S+)\n(.*?)(?=^== |\Z)', rd(H, 'transcription_v2.txt'), flags=re.M | re.S))
n = 0
for p in P:
    a, b = (rd(d, 'transcription', f'f{p}.txt').splitlines() for d in (O, M)); assert b == v2[p].splitlines(), p
    for x, y in zip(a, b):
        if x != y:
            n += 1; print(f'f{p}.{x[:2]}  {dec(x[3:], K)}\n    ->  {dec(y[3:], K)}')
    assert len(a) == len(b)
print(n, 'lines changed; transcription/ equals transcription_v2.txt')
for t, d in (('old', O), ('new', M)):
    s = ''.join(f'## f{p}.txt\n' + ''.join(f"{l[:2]} {dec(l[3:], K)}\n" for l in rd(d, 'transcription', f'f{p}.txt').splitlines()) for p in P)
    assert s == rd(d, 'decryption.txt'), t
    k = [i.lstrip('~') for p in P for l in rd(d, 'transcription', f'f{p}.txt').splitlines() for i in items(l[3:]) if i[0] not in '(<']
    r = subprocess.run([sys.executable, 'count.py', os.path.join(d, 'reading_it.md'), 'key.tsv', os.path.join(d, 'transcription')], cwd=M, capture_output=True, encoding='utf8', check=True, env={**os.environ, 'PYTHONUTF8': '1'})
    print(f'\n{t}: decryption.txt = decode.py; {len(k)} signs, {len(set(k))} labels\n' + r.stdout.split('\n\nReading')[0])
a, b = (rd(d, 'reading_it.md').split() for d in (O, M)); print('\nwords changed in reading_it.md:')
for o, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if o != 'equal': print(' ', ' '.join(a[i:j]), '->', ' '.join(b[k:l]))
