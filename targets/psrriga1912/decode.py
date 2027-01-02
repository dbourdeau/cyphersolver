"""Look up every fraction (line/letter) of transcription.txt in key.tsv. Standard library only.
    python decode.py           write decryption.txt
    python decode.py --check   compare with it; check key.tsv against lines.tsv and period_letters.txt; count words_*.tsv"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
PAGE = {'n14k': '26', 'n6': '15', 'n7': '20'}
def rows(name):
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            yield l.split('\t')
key = {(r[0], r[1] + '/' + r[2]): (r[3], r[4]) for r in rows('key.tsv') if r[0].isdigit()}
out = '# Output of key.tsv on transcription.txt, unedited (decode.py). ? = a fraction with no value. No word division: the sheets have none.\n'
for label, cells in rows('transcription.txt'):
    p = PAGE[label.split()[0]]
    out += label + '\t' + ''.join(key.get((p, c), '?')[0] for c in cells.split()) + '\n'
if '--check' not in sys.argv:
    (H / 'decryption.txt').write_text(out, encoding='utf-8', newline='\n')
    sys.exit()
bad = (H / 'decryption.txt').read_text(encoding='utf-8') != out
print('decryption', 'DIFFERS' if bad else 'the same')
line = {(r[0], r[1]): r[3] for r in rows('lines.tsv')}
start = {(r[0], r[1]): r[2] for r in rows('lines.tsv')}
n = collections.Counter()
for (p, c), (v, src) in key.items():
    a, b = c.split('/')
    t = line.get((p, a), '')
    hit = len(t) >= int(b) and t[int(b) - 1] == v
    if src in 'PM' or p == '26':
        n[p, src, 'in print' if hit else 'NOT IN PRINT'] += 1
        bad |= not hit
for k in sorted(n):
    print('page', *k, n[k])
told = collections.defaultdict(set)
for l in (H / 'period_letters.txt').read_text(encoding='utf-8').splitlines():
    if '|' in l and not l.startswith('#'):
        w, f = l.split('|')
        for v, c in zip(w.strip(), f.split(), strict=True):
            told[c].add(v)
for (p, c), (v, src) in key.items():
    if p == '26' and src in 'GS' and v not in told[c]:
        bad = True
        print('no period letter', c, v)
for d in PAGE:
    w = list(rows(f'words_{d}.tsv'))
    sure = sum(r[5] == 'sure' for r in w)
    holes = sum(int(r[6]) for r in w)
    fixed = sum(r[5] == 'sure' and 'M' not in r[3] for r in w)
    print(d, sure, 'of', sure + holes, 'words read', f'{sure / (sure + holes):.3f};', fixed, 'of them without an M value;',
          sum(r[5] == 'probable' for r in w), 'probable')
sys.exit(bad)
