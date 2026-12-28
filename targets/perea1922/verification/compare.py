"""Compare transcription.txt with the second copy (numbers), and the second copy of the pencil gloss with key.tsv.
python3 verification/compare.py"""
import difflib, pathlib, re
V = pathlib.Path(__file__).resolve().parent; T = V.parent
def rows(p): return [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
key = dict(r[:2] for r in rows(T / 'key.tsv'))
ours = {}
for d, r, g, *_ in rows(T / 'transcription.txt'): ours.setdefault(d, []).append((r, g.split('-')))
for d, n in (('DCXXI.4.427.2', '427'), ('DCXXI.5.487.1', '487')):
    a = [(r, x) for r, g in ours[d] for x in g]
    sec = rows(V / 'second_copy' / f'numbers_{n}.txt'); b = [(r[0], x.replace('?', '')) for r in sec for x in r[-1].split('-')]
    m = difflib.SequenceMatcher(None, [x for _, x in a], [x for _, x in b], autojunk=False)
    same = sum(k.size for k in m.get_matching_blocks())
    print(f'{d}: ours {len(ours[d])} runs, {len(a)} numbers; second copy {len(sec)} runs, {len(b)} numbers; the same {same}')
    for o, i, j, x, y in m.get_opcodes():
        if o != 'equal': print('  ', o, a[max(i-1, 0)][0], '-'.join(v for _, v in a[i:j]) or '(none)', '>', b[x][0] if x < len(b) else '', '-'.join(v for _, v in b[x:y]) or '(none)')
    num = {r[0]: r[-1].replace('?', '').split('-') for r in sec}; t = ok = blank = 0
    for r in rows(V / 'second_copy' / f'glosses_{n}.txt'):
        g = r[-1].split('-')
        if len(g) != len(num[r[0]]) or ' ' in r[-1]: continue
        for x, y in zip(num[r[0]], g):
            y = y.replace('?', '').lower()
            if y in ('_', ''): blank += 1; continue
            t += 1; ok += key.get(x) == y
            if key.get(x) != y: print('   gloss', r[0], x, 'key', key.get(x), 'gloss', y)
    print(f'   gloss written letter by letter: {ok} of {t} letters agree with key.tsv; {blank} numbers without a visible letter')
