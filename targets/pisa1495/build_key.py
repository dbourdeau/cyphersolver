"""Build key.tsv (key A: the joined key A2 + B2) and key_B1.tsv from the source tables in keys_source/.
Run: python3 build_key.py   (from this folder or the repository root)

Sources: keys_source/key_A2.tsv (built from the 1495 glosses, frozen 25 Dec 2026 23:27 UTC; see heldout/),
keys_source/key_B2.tsv and key_B1.tsv (built from the glosses of the letter of 1 March 1496).
Sign identities between the A2 and B2 tables (SAME below) were settled on the images on 26 Dec 2026; see NOTES.md.
Rule, the same for every table: a value is used for counting when it is the sign's majority value with at least
2 glossed alignments (pooled over the letters in that key). A value with 1 alignment is listed with '?' (no value).
"""
import csv, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
A2 = os.path.join(HERE, 'keys_source', 'key_A2.tsv')
B2 = os.path.join(HERE, 'keys_source', 'key_B2.tsv')
B1 = os.path.join(HERE, 'keys_source', 'key_B1.tsv')
OUT = HERE

def rows(path):
    for r in csv.reader(open(path, encoding='utf-8'), delimiter='\t'):
        if r and not (r[0].startswith('#') and r[0] != '#') and r[0] != 'sign':
            yield r

# B2 label -> A2 label (same sign; see SIGNS_SETTLE.md). Labels not listed are the same in both tables.
SAME = {'2°': '2o', 'θ': 'o', 'v': '√', 'h': "b'", 'ϕ': 'X-', 'A': 'Ꝃ', 'φ': 'Φ'}
SHAPE = {'2o': '2 with a small raised circle', 'o': 'o with a bar on top (B2 θ: small oval with a crossbar)',
         '√': 'v-shaped, right arm long', "b'": 'tall stem, foot curling right and back (open b / h)',
         'X-': '9-like loop on a straight descender crossed by a bar', 'X': 'the same loop on a straight descender, bar faint or missing',
         'Ꝃ': 'triangle (A-like) with a bar below', 'Φ': 'circle with an upright stroke through it',
         'ʃ': 'tall 3 reaching above the line', '#': 'two uprights crossed by one bar',
         'g': '9-like bowl with a looped tail (no stroke)', 'ǂ': 'long J-like stroke with one crossbar',
         '£': 'long f with a crossbar', 'R': 'R', '⁊': 'Tironian-et shape', 'ƶ': 'Z with a stroke through it'}

pool = {}   # A2 label -> {value: [n1495, n1496]}, plus written labels
labels = {}
for r in rows(A2):
    s, v, n = r[0], r[1], int(r[2])
    pool.setdefault(s, {}).setdefault(v, [0, 0])[0] += n
    for o in (r[3] if len(r) > 3 else '').split(';'):
        m = re.match(r'\s*(\S+)\s+(\d+)', o)
        if m: pool[s].setdefault(m.group(1), [0, 0])[0] += int(m.group(2))
    labels.setdefault(s, {s})
# A2 signs given no value in the A2 table but glossed there once: R (q 1, i 1), Φ (h 1)
pool.setdefault('R', {}).setdefault('q', [0, 0])[0] += 1; pool['R'].setdefault('i', [0, 0])[0] += 1
pool.setdefault('Φ', {}).setdefault('h', [0, 0])[0] += 1
code_b2 = []
for r in rows(B2):
    s, v = r[0], r[1].strip()
    m = re.match(r'\s*(\d+)', r[2] if len(r) > 2 else ''); n = int(m.group(1)) if m else 1
    if s.startswith('@'):
        code_b2.append((s, v, r[2])); continue
    if s in ('⁊', '£'): n = 1    # only one legible gloss over it: allo (⁊), lettera (£); the table's other places are unread glosses
    if s == 'A': v = 'll'     # glossed alle, alla, allo, quelle, sulle: the tables' l was the fold of ll
    t = SAME.get(s, s)
    labels.setdefault(t, {t}).add(s)
    pool.setdefault(t, {}).setdefault(v.rstrip('?'), [0, 0])[1] += n if not v.endswith('?') else 0
    if v.endswith('?'): pool[t].setdefault(v.rstrip('?') + '?', [0, 0])[1] += n
# code words of the 1495 letters, glossed in the period: <Sat> = Vinegia (P3L L09?, L13?, L15, L19, L25)
code_a2 = [('@Sat', 'Vinegia', 3, 'P3L L15, L19, L25 (glossed Vinegi, Vina, Vinegi; L09 and L13 partly read)')]

out = []
for s, vals in pool.items():
    tot = {v: a + b for v, (a, b) in vals.items() if not v.endswith('?')}
    if not tot:
        best, n = '', 0
    else:
        best = max(tot, key=tot.get); n = tot[best]
    a, b = vals.get(best, [0, 0])
    other = '; '.join('%s %d' % (v, t) for v, t in sorted(tot.items(), key=lambda x: -x[1]) if v != best)
    val = best if n >= 2 else (best + '?' if best else '?')
    for lab in sorted(labels.get(s, {s}), key=lambda x: x != s):
        out.append((lab, val, a, b, other, '' if lab == s else 'same sign as ' + s, SHAPE.get(s, '')))
with open(os.path.join(OUT, 'key.tsv'), 'w', encoding='utf-8') as f:
    f.write('# Key A (joined): the letter key of the Pisan envoys in Rome, 1495-96. One key, rebuilt from the recipient clerk\'s glosses:\n')
    f.write('# key A2 (letters of 1495: ff. 81-83 and f. 250; frozen 25 Dec 2026 23:27 UTC before it was applied) joined with key B2\n')
    f.write('# (letter of 1 March 1496 from "per piu cautela //" on f. 231r to the end of f. 231v). The 14 labels the two tables share have\n')
    f.write('# the same value; 7 further signs were written with different labels in the two tables and are the same sign on the images\n')
    f.write('# (column same_as; NOTES.md, section One key). A value is used when it is the majority value with at least 2\n')
    f.write('# glossed alignments, pooled over both letters; a value ending in ? is no value. n_1495 / n_1496 = alignments with the value.\n')
    f.write('# Built by build_key.py. The sign written on f. 80 as ‡ (one upright, two bars) is not the # of 1496 (two uprights, one bar)\n')
    f.write('# and has no value here; nor have x, oo, 9_, 2a, y°, m, z, p- (they never stand under a gloss).\n')
    f.write('sign\tvalue\tn_1495\tn_1496\tother\tsame_as\tshape\n')
    for r in sorted(out, key=lambda r: (-(r[2] + r[3]), r[0])):
        f.write('\t'.join(str(x) for x in r) + '\n')
    for s, v, n, note in code_a2:
        f.write('\t'.join([s, v if n >= 2 else v + '?', str(n), '0', '', '', 'code word in letters: ' + note]) + '\n')
    for s, v, note in code_b2:
        m = re.match(r'\s*(\d+)', note); n = int(m.group(1)) if m else 1
        good = n >= 2 and not v.endswith('?')
        f.write('\t'.join([s, v if good else v.rstrip('?') + '?', '0', str(n), '', '', 'code word: ' + note.split('|', 1)[-1].strip()]) + '\n')
# B1: the same rule
with open(os.path.join(OUT, 'key_B1.tsv'), 'w', encoding='utf-8') as f:
    f.write('# Key B1: letter of the Pisan envoys in Rome, 1 March 1496, ff. 230r-231r down to "per piu cautela //". A second key, not key A:\n')
    f.write('# key B1 reads 7 of 32 fully valued words of the key-A part, and key A 13 of 41 of this part. Built from the recipient clerk\'s glosses (sign aligned with the gloss\n')
    f.write('# letter above it). Rule as in key.tsv: a value with fewer than 2 glossed alignments ends in ? and is no value. Code words are @word.\n')
    f.write('sign\tvalue\tnotes\n')
    for r in rows(B1):
        s, v, note = r[0], r[1].strip(), r[2] if len(r) > 2 else ''
        m = re.match(r'\s*(\d+)', note); n = int(m.group(1)) if m else 0
        if n < 2 and not v.endswith('?'): v = v + '?'
        f.write('\t'.join([s, v, note]) + '\n')
print('key.tsv:', len(out), 'sign rows; key_B1.tsv written')
