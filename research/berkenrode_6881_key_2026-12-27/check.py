"""Run again every count of README.md (standard library only).

    python check.py KEY OCT     KEY = key.tsv, OCT = 1755oct_transcription.txt, both of targets/berkenrode1755 (PR #4457)

Prints the results of rules 1, 2 and 3, the outside check of additions.tsv and the coverage of 19 Oct 1755.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import concordance as c1
import concordance2 as c2

key, octo = sys.argv[1:3]
def pair(l): return str(HERE / 'letters' / f'{l}_cipher.txt'), str(HERE / 'letters' / f'{l}_clear.txt')
def run(k, l): c2.run(k, *pair(l), l)

print('rule 1 (window 25, pass at 0.75)')
for l in ('1755oct02', '1755jul27'):
    sys.argv = ['concordance.py', key, *pair(l), l]
    c1.main()
print('rule 2 (window 25, pass at 0.65)')
run(key, '1755jul24')
import concordance3  # sets the window to 60
print('rule 3 (window 60, pass at 0.65)')
for l in ('1755oct02', '1756nov18', '1756oct17'): run(key, l)
print('outside check: additions.tsv alone on the two July letters (window 60)')
for l in ('1755jul24', '1755jul27'): run(str(HERE / 'additions.tsv'), l)

k, a = c1.load_key(key), c1.load_key(str(HERE / 'additions.tsv'))
g = [x.rstrip('-') for x in c1.load_cipher(octo)]
print(f'19 Oct 1755: {len(g)} groups, {sum(x in k for x in g)} with a value in key.tsv, '
      f'{sum(x in k or x in a for x in g)} with additions.tsv; {len(a)} additions, {len(set(k) & set(a))} already in key.tsv')
