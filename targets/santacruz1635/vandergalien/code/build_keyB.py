#!/usr/bin/env python3
"""build_keyB.py VERSION PAIR.align ...  ->  keyB/key_<VERSION>.json, keyB/grid_<VERSION>.json, keyB/KEY_B_<VERSION>.md

key_<V>.json  : values attested in the aligned letters (compile_key.py), each with its witnesses and a grade:
                  C  = from a cipher letter aligned with its decipherment of the time (D.66/67, D.68/69, D.70/71,
                       and the triplicate D.76 of D.68);
                  P  = only from the letter D.73/D.77, which has no decipherment (clear parallel, cipher parallel, sense).
grid_<V>.json : values NOT attested, inferred from the regular syllable table of the cipher (grade I); from v2 only
                rows with at least two attested cells are filled (v1 filled every row). They are kept apart; a word that needs one is counted as read only under the rule stated in PREREG.md.
"""
import sys, json, os, subprocess, collections, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ver = sys.argv[1]
pairs = sys.argv[2:]
tmp = os.path.join(ROOT, 'keyB', f'_compiled_{ver}.json')
subprocess.run([sys.executable, '-I', os.path.join(HERE, 'compile_key.py'), tmp] + pairs, check=True,
               stdout=subprocess.DEVNULL)
comp = json.load(open(tmp, encoding='utf-8'))
os.remove(tmp)
GLOSSED = ('D66', 'D68', 'D70', 'D76', 'D58', 'D42', 'D44', 'D48', 'D51', 'D53')
entries = {}
for tok, e in comp['entries'].items():
    vals = {}
    for v, wits in e['values'].items():
        grade = 'C' if any(w.split(':')[0] in GLOSSED for w in wits) else 'P'
        vals[v] = {'n': len(wits), 'grade': grade, 'witnesses': wits}
    entries[tok] = {'primary': e['primary'], 'values': vals}
# orthographic classes: the cipher does not separate these letters (stated once, not marked in readings)
CLASSES = {'u/v': ['u', 'v'], 'i/y': ['i', 'y'], 'b/v': ['b', 'v'], 'x/j': ['x', 'j'], 'ç/z': ['ç', 'z', 'c']}
key = {'name': f'Key B ({ver}): cipher of Philip IV to the Marquis of Santa Cruz in Flanders, July 1632',
       'sources': comp['sources'], 'anomalies': comp['anomalies'], 'orthographic_classes': CLASSES,
       'entries': entries}
json.dump(key, open(os.path.join(ROOT, 'keyB', f'key_{ver}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- grid: regular syllable series; only fill cells whose token is not attested
V = 'aeiou'
series = [
    # (name, token pattern, value pattern, comment)
    ('b/v+V', 'h{v}', 'b{v}'), ('l+V', '{v}b', 'l{v}'), ('n+V', '{v}m', 'n{v}'), ('s+V', '{v}p', 's{v}'),
    ('t+V', '{v}x', 't{v}'), ('m+V', 's{v}t', 'm{v}'), ('p+V', 'x{v}f', 'p{v}'), ('g+V', 'p{v}x', 'g{v}'),
    ('f+V', '{v}c', 'f{v}'), ('V+s', 'y{v}', '{v}s'), ('V+l', 'f{v}r', '{v}l'), ('V+n', 'x{v}l', '{v}n'),
    ('ch+V', 'p{v}p', 'ch{v}'), ('x/j+V', 'n{v}l', 'x{v}'), ('V+d', 't{v}s', '{v}d'),
]
grid = {}
report = []
for name, tp, vp in series:
    cells = []
    att = 0
    for v in V:
        tok, val = tp.format(v=v), vp.format(v=v)
        if tok in entries:
            got = entries[tok]['primary']
            ok = (got == val) or (name == 'b/v+V' and got in ('b' + v, 'v' + v))
            cells.append(f'{tok}={got}' + ('' if ok else ' (!)'))
            att += 1 if ok else 0
        else:
            cells.append(f'[{tok}={val}]')
    for v in V:
        tok, val = tp.format(v=v), vp.format(v=v)
        if tok not in entries and (att >= 2 or ver == 'v1'):   # from v2: a row needs two attested cells
            grid[tok] = {'value': val, 'grade': 'I', 'series': name, 'attested_in_series': att}
    report.append((name, att, cells))
# number rows
for base, cons in ((27, 'c'), (41, 'd'), (46, 'r')):
    att = 0; cells = []
    for i, v in enumerate(V):
        tok, val = str(base + i), cons + v
        if tok in entries and entries[tok]['primary'] == val:
            att += 1; cells.append(f'{tok}={val}')
        elif tok in entries:
            cells.append(f'{tok}={entries[tok]["primary"]} (!)')
        else:
            cells.append(f'[{tok}={val}]')
    for i, v in enumerate(V):
        tok, val = str(base + i), cons + v
        if tok not in entries:
            grid[tok] = {'value': val, 'grade': 'I', 'series': f'{cons}+V numbers', 'attested_in_series': att}
    report.append((f'{cons}+V numbers', att, cells))
json.dump({'name': f'Key B grid ({ver}): values inferred from the syllable table, not attested', 'entries': grid},
          open(os.path.join(ROOT, 'keyB', f'grid_{ver}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- human-readable table
def sortkey(t):
    return (0, int(t)) if t.isdigit() else (1, t.lower())
L = [f'# Key B, {ver}', '',
     'Cipher of Philip IV\'s letters to the Marquis of Santa Cruz in Flanders, July 1632 (AHNOB SANTA CRUZ C.51).',
     'Built from the aligned letters in `pairs/` by `work/build_keyB.py`. Grades: C = cipher letter aligned with its',
     'decipherment of the time; P = only from D.73/D.77 (no decipherment; clear or cipher parallel, or sense).',
     f'Sources: {", ".join(comp["sources"])}. {len(entries)} signs attested.', '',
     '## Attested values', '', '| sign | value | n | grade | other values (n, grade) |', '|---|---|---:|---|---|']
for tok in sorted(entries, key=sortkey):
    e = entries[tok]; p = e['primary']; pv = e['values'][p]
    others = '; '.join(f'{v} ({d["n"]}, {d["grade"]})' for v, d in e['values'].items() if v != p)
    L.append(f'| `{tok}` | {"null" if p == "~" else p} | {pv["n"]} | {pv["grade"]} | {others} |')
L += ['', '## Syllable series (attested cells plain, inferred cells in brackets)', '',
      '| series | attested | cells |', '|---|---:|---|']
for name, att, cells in report:
    L.append(f'| {name} | {att}/5 | {" · ".join(cells)} |')
L += ['', '## Anomalies in the aligned letters (not entered in the key)', '']
for a in comp['anomalies']:
    L.append(f'- `{a["token"]}` at {a["where"]}: the sense wants "{a["wanted"]}".')
open(os.path.join(ROOT, 'keyB', f'KEY_B_{ver}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f'key_{ver}.json: {len(entries)} signs; grid_{ver}.json: {len(grid)} inferred cells')
for name, att, cells in report:
    print(f'  {name:16s} {att}/5  ' + ' · '.join(cells))
