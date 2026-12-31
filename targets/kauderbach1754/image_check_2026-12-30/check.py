"""Apply corrections.tsv to cipher/R*.txt, print the key's letters, and count the readings of this folder (strict read bar).
Run from the repository root: python targets/kauderbach1754/image_check_2026-12-30/check.py"""
import csv, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
T = HERE.parent
ROOT = T.parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'docs'), str(ROOT / 'research' / 'reading_audit')]
import v10_relabel as v
K = json.loads((T / 'key.json').read_text(encoding='utf8'))
rows = list(csv.DictReader((HERE / 'corrections.tsv').open(encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE))
for r in ('R1044', 'R1958', 'R2082'):
    c = (T / 'cipher' / f'{r}.txt').read_text(encoding='utf8')
    for x in rows:
        if x['letter'] == r:
            assert c.count(x['old_groups']) == 1, x
            c = c.replace(x['old_groups'], x['new_groups'])
    print(r, ' '.join(''.join(K.get(g, f'<{g}>') for g in l.split()) for l in c.split('\n')))
    for name, f in (('published', T / 'read' / f'{r}_reading.md'), ('image check', HERE / f'{r}_reading.md')):
        t = f.read_text(encoding='utf8')
        m = v.measure_text(t, {'clear_markup': '⟨⟩'} if '⟨' in t else {})
        print(f"  {name}: {m['words']} of {m['words'] + m['holes']} ({m['share']})")
