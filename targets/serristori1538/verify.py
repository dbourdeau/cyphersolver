"""Replay the Serristori 1538 reading: the October 1537 table, the decryption, the strict and cautious counts, the controls.

    python targets/serristori1538/verify.py
"""
import csv
import itertools
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent


def table(name):
    with (root / name).open(encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


# 1. The October 1537 samples admit one set of single figures and one table.
samples = table('october1537_samples.tsv')
assert len(samples) == 7


def parse(figs, singles):
    out, i = [], 0
    while i < len(figs):
        n = 1 if figs[i] in singles else 2
        out.append(figs[i:i + n])
        i += n
    return out


def fits(rows, singles):
    m = {}
    for r in rows:
        groups, letters = parse(r['figures'], singles), r['plaintext'].replace(' ', '').lower()
        if len(groups) != len(letters) or len(groups[-1]) != (1 if groups[-1] in singles else 2):
            return None
        for g, c in zip(groups, letters):
            if m.setdefault(g, c) != c:
                return None
    return m


sets = [set(s) for n in range(11) for s in itertools.combinations('0123456789', n)]
assert len(sets) == 1024
six = [r for r in samples if r['sample'] != '4']
found = [(s, fits(six, s)) for s in sets]
found = [(s, m) for s, m in found if m]
assert len(found) == 1 and found[0][0] == {'0', '1', '2'}
october = found[0][1]
assert len(october) == 16
assert not any(fits(samples, s) for s in sets)          # sample 4 (et la statua) breaks every set

# 2. key.tsv: grade A equals the October table; the decryption is the key applied to the transcription.
krows = table('key.tsv')
grade = {r['figures']: r['grade'] for r in krows}
key = {r['figures']: r['value'] for r in krows if r['grade'] in ('A', 'B', 'C')}
assert {k: v for k, v in key.items() if grade[k] == 'A'} == october
assert sorted(k for k in key if grade[k] == 'B') == ['37', '38', '56', '58', '75', '95', '97']
assert sorted(k for k in key if grade[k] == 'C') == ['36', '73', '96']

lines = {}
for l in (root / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if re.match(r'[rv]\d\d ', l):
        lines[l[:3]] = re.sub(r'\{[^}]*\}|\s+', '', l[3:])
assert len(lines) == 18

dec = table('decryption.tsv')
assert [r['line'] for r in dec] == list(lines)


def literal(g):
    if g in key: return key[g]
    if g == '|': return '[|]'
    if g == '~49~': return '{49}'
    return '[' + g + ']'


groups = []                      # (line, first figure, last figure, group) in text order
for r in dec:
    gs = r['groups'].split()
    assert ''.join(gs) == lines[r['line']], r['line']
    assert ''.join(literal(g) for g in gs) == r['literal'], r['line']
    pos = 1
    for g in gs:
        n = len(g.strip('~'))
        groups.append((r['line'], pos, pos + n - 1, g))
        pos += n

# 3. Strict words: spelled by grade A and B values at their addresses.
words = table('strict_words.tsv')
at = {(l, a): i for i, (l, a, b, g) in enumerate(groups)}
for w in words:
    (l1, a), (l2, b) = [(x.split(':')[0], int(x.split(':')[1])) for x in (w['start'], w['end'])]
    i, codes = at[(l1, a)], []
    while True:
        l, s, e, g = groups[i]
        codes.append(g)
        if (l, e) == (l2, b): break
        i += 1
    assert codes == w['codes'].split(), w['word']
    assert all(grade.get(c) in ('A', 'B') for c in codes), w['word']
    assert ''.join(key[c] for c in codes) == w['word'].replace("'", ''), w['word']
    assert (w['basis'] == 'outside') == all(grade[c] == 'A' for c in codes), w['word']
split = {s: sum(w['split'] == s for w in words) for s in ('recto', 'cross', 'verso')}
assert len(words) == 76 and split == {'recto': 51, 'cross': 1, 'verso': 24}
outside = [w for w in words if w['basis'] == 'outside']
assert len(outside) == 46 and sum(w['split'] == 'verso' for w in outside) == 14

# Cautious verso counts: words on hard-to-read figures (v03:54, v05:12 and the regrouping it governs, v05:29),
# then also the editorial et (37), then grade A values only on secure figures.
verso = [w for w in words if w['split'] == 'verso']
image = {'v03:53', 'v05:10', 'v05:14', 'v05:29'}
editorial = {'37', '38', '58', '97'}
c1 = [w for w in verso if w['start'] not in image]
c2 = [w for w in c1 if not set(w['codes'].split()) & editorial]
c3 = [w for w in c1 if w['basis'] == 'outside']
assert (len(verso), len(c1), len(c2), len(c3)) == (24, 20, 19, 11)

# 4. Controls.
ctl = json.loads((root / 'control_results.json').read_text(encoding='utf-8'))
for name in ('outside', 'outside_and_recto'):
    f = ctl['fixed'][name]
    assert f['shuffles'] == 999 and f['shuffles_ge'] == 0 and f['logp'] > f['max']
for name, fit in ctl['refits'].items():
    shuf = [v['score'] for k, v in fit.items() if k.startswith('shuf')]
    assert len(shuf) == 19 and fit['real']['score'] > max(shuf), name

# 5. The read share of reading_it.md, by the repository's rule (when run inside the repository).
measured = ''
repo = root.parents[1]
if (repo / 'research' / 'reading_audit' / 'v10_relabel.py').exists():
    sys.path[:0] = [str(repo / 'docs'), str(repo / 'research' / 'reading_audit')]
    import v10_relabel as v10
    text = (root / 'reading_it.md').read_text(encoding='utf-8')
    m = v10.measure_text(text, v10.declaration(text, {'cipher_markup': '**'}))
    assert (m['words'], m['holes']) == (97, 31)
    measured = f" Whole text: 97 of 128 cipher words read (0.758), 31 holes."

print('October samples: one single-figure set {0,1,2}, one 16-letter table; sample 4 fits no set. '
      'Decryption replays from key.tsv. Strict words 76 (recto 51, across 1, verso 24; 46 on the October table alone). '
      'Cautious verso counts 24, 20, 19, 11. Fixed-key shuffles 0/999 for both tables; refits beat 19/19 shuffled refits.'
      + measured)
