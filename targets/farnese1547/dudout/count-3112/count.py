"""Recount of c. 76r. Standard library only: python3 -I count.py   (run in any place)
Checks that (1) transcription_76r_marks.txt has the figures of ../../transcription_76r.txt, only the marks differ;
(2) the groups of words.tsv, with the dividers, are the groups of that file in order; (3) every word counted by the key is
spelt by ../../key_mdp384_witness.tsv. Then prints the counts."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
T = H.parents[1]
fails = []


def lines(p):
    for l in p.read_text(encoding='utf-8').splitlines():
        m = re.match(r'(L\d\d) (.*)', l)
        if m:
            yield m[1], m[2]


def digits(s):
    s = re.sub(r'\{(.)/.\}', r'\1', s)
    s = s.replace('{x}', 'x')
    return re.sub(r'[^\dx]', '', s)


key = {}
for l in (T / 'key_mdp384_witness.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or l.startswith('code\t'):
        continue
    c, v = l.split('\t')[:2]
    c = c.replace('\u0304', '=').replace('26', '2^6')
    key[c] = {x.strip().lower() for x in v.split('/') if 'NULL' not in x}
key['7^4'] = {'t'}

old = dict(lines(T / 'transcription_76r.txt'))
new = dict(lines(H / 'transcription_76r_marks.txt'))
for k in old:
    if digits(old[k]) != digits(new[k]):
        fails.append(f'{k}: figures differ')
stream = [g for k in sorted(new) for g in new[k].split()]


def spells(groups, word):
    """Do the groups give exactly this word? u and v, j and i are one letter."""
    fold = lambda s: s.lower().replace('v', 'u').replace('j', 'i')
    ends = {0}
    w = fold(word)
    for g in groups:
        ends = {e + len(fold(v)) for e in ends for v in key.get(g, ()) if w.startswith(fold(v), e)}
    return len(w) in ends


rows = [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
got, n, tot = [], 0, {'key': 0, 'clear': 0, 'hole': 0}
filed = 0
for num, line, groups, word, status, asfiled, note in rows:
    g = groups.split()
    got += g
    if status == 'divider':
        continue
    n += 1
    tot[status] += 1
    filed += asfiled == 'key'
    ok = spells(g, word)
    if ok != (status == 'key'):
        fails.append(f'word {num} {word}: status {status}, but the key {"gives" if ok else "does not give"} it')
if got != stream:
    i = next((i for i, (a, b) in enumerate(zip(got, stream)) if a != b), min(len(got), len(stream)))
    fails.append(f'groups differ at {i}: {got[i-3:i+3]} / {stream[i-3:i+3]}')
bar = -(-95 * n // 100)
pc = lambda x: f'{x} of {n} ({x / n:.1%})'
print('cipher words', n, '; bar', bar)
print('key alone, marks as filed on 9 November:', pc(filed))
print('key alone, marks as on the image:       ', pc(tot['key']))
print('key or clear copy:                      ', pc(tot['key'] + tot['clear']))
print('open:', ', '.join(f'{r[1]} {r[3]}' for r in rows if r[4] == 'hole'))
for f in fails:
    print('FAIL', f)
sys.exit(1 if fails else 0)
