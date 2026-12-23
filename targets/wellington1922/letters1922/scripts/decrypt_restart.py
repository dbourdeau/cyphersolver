"""DCXXI.5.442.1: key 313 applied unit by unit with the cycle restarted at each word start in
division_DCXXI.5.442.1.tsv; nothing edited. Writes decryption_DCXXI.5.442.1.txt (or checks it with --check).
    python targets/wellington1922/letters1922/scripts/decrypt_restart.py [--check]"""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
from f313 import A, KEY, clean, load
div = {}
for l in open(os.path.join(HERE, 'division_DCXXI.5.442.1.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f = l.rstrip('\n').split('\t'); div[f[0]] = [int(x) for x in (f[1] if len(f) > 1 else '').split(',') if x]
def word(u):
    return ''.join('?' if c not in A else A[(A.index(c) - KEY[j % 3]) % 27] for j, c in enumerate(u))
out = ['# Mechanical decryption of transcription_DCXXI.5.442.1.txt with key 313, the cycle restarting at each word start of',
       '# division_DCXXI.5.442.1.tsv (scripts/decrypt_restart.py). Words separated by spaces; nothing edited.',
       '# id\timage\tdecryption']
for r in load(os.path.join(HERE, 'transcription_DCXXI.5.442.1.txt')):
    u = clean(r['run']).replace(' ', ''); c = [0] + div[r['id']] + [len(u)]
    out.append(f"{r['id']}\t{r['image']}\t" + ' '.join(word(u[a:b]) for a, b in zip(c, c[1:])))
text = '\n'.join(out) + '\n'
p = os.path.join(HERE, 'decryption_DCXXI.5.442.1.txt')
if '--check' in sys.argv:
    ok = open(p, encoding='utf-8').read() == text; print('decryption_DCXXI.5.442.1.txt matches:', ok); sys.exit(0 if ok else 1)
open(p, 'w', encoding='utf-8').write(text); print(text, end='')
