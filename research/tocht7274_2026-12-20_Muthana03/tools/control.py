"""Positive control: replay the sibling-only key (scan 0087 gloss only) on scan 0108 and compare letter by letter
with the period gloss of 0108 (word_plan.txt divisions). Usage: python -I tools/control.py <tocht1676/vandergalien dir>"""
import sys, os, json, re
d = sys.argv[1]
k = json.load(open(os.path.join(d, 'comparison', 'sibling-only', 'key.json'), encoding='utf-8'))['key']
def val(g):
    g = g.split('/')[-1].lstrip('?') if g.startswith('?') else g
    e = k.get(g)
    return e['primary'] if e else None
groups = []
for line in open(os.path.join(d, 'transcription.txt'), encoding='utf-8'):
    if line.startswith('#') or '\t' not in line: continue
    body = re.sub(r'CLEAR\{[^}]*\}', '', line.split('\t', 1)[1]).split()
    groups += body
plan = [l.strip().split(':', 1) for l in open(os.path.join(d, 'word_plan.txt'), encoding='utf-8') if l[0].isdigit()]
gloss = {'?duysent': 'duysent'}
i = 0; ok = 0; tot = 0; gok = 0; gtot = 0; gmiss = 0
for n, w in plan:
    n = int(n); gs = groups[i:i + n]; i += n
    word = gloss.get(w, w).replace('_', ' ')
    dec = [val(g) for g in gs]
    s = ''.join(x if x else '?' for x in dec)
    tot += 1
    gtot += n; gmiss += sum(x is None for x in dec)
    match = (None not in dec) and s.replace('ij', 'y').lower() == word.replace('ij', 'y').lower()
    ok += match
    print(f"{word:24s} {' '.join(gs):40s} -> {s:24s} {'OK' if match else ('hole' if None in dec else 'DIFF')}")
print(f'words exactly reproduced {ok}/{tot}; groups with a value {gtot-gmiss}/{gtot}')
