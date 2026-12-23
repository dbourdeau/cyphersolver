"""Build key.tsv (one key for 1862, 1863 and 1870-71) and the four decryption files.
Inputs: verification/fullsize/key-1863-before.tsv (the 1863 key as merged in #3078), verification/fullsize/settled.tsv
(the values of that key settled on the full-size scans) and verification/fullsize/pairs.txt (1862 and 1870-71).
python -B scripts/build_key.py          writes the files;  --check  only compares
"""
import pathlib, sys, unicodedata
R = pathlib.Path(__file__).resolve().parent.parent
F = R / 'verification/fullsize'
rows = {}
def tsv(p):
    L = [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']
    return [dict(zip(L[0], x)) for x in L[1:]]
for r in tsv(F / 'key-1863-before.tsv'):
    rows[r['group']] = dict(vals=[] if r['value'] == '-' else r['value'].split(' / '), n=int(r['attestations']),
                            pos=[r['positions']], grade=r['grade'], note=r['note'], src=['1863'], old=True)
for r in tsv(F / 'settled.tsv'):
    rows[r['group']].update(vals=[r['value']], grade=r['grade'], note=r['note'])
seen = {}
for l in open(F / 'pairs.txt', encoding='utf-8'):
    if l[0] != '[':
        continue
    im, rest = l[1:].split(']')
    for w in rest.split():
        g, v = w.split('=')
        seen.setdefault(g, []).append((im, v.replace('_', ' ')))
for g, L in seen.items():
    q = rows.setdefault(g, dict(vals=[], n=0, pos=[], grade='', note='-', src=[], old=False))
    good = [(i, v) for i, v in L if not v.endswith('?')]
    for i, v in L:
        v = v.rstrip('?')
        if v not in q['vals']:
            q['vals'].append(v)
    q['n'] += len(L)
    c = {}
    for i, _ in L:
        c[i] = c.get(i, 0) + 1
    q['pos'].append(' '.join(i + (f'(x{k})' if k > 1 else '') for i, k in sorted(c.items())))
    for y in sorted({'1862' if i.startswith('348') else '1870-71' for i, _ in L}):
        q['src'].append(y)
    n = len(good) + (q['old'] and q['grade'] != 'doubtful')
    if n >= 2:
        q['grade'] = 'sure'
    elif q['grade'] not in ('sure', 'probable'):
        q['grade'] = 'probable' if good else 'doubtful'
        if not good:
            q['note'] = 'figures or word not certain on the full-size scan'
out = ['group\tvalue\tattestations\tpositions\tgrade\tnote\tsource']
for g in sorted(rows):
    q = rows[g]
    out.append('\t'.join([g, ' / '.join(q['vals']) or '-', str(q['n']), ' '.join(q['pos']), q['grade'], q['note'], '; '.join(sorted(q['src']))]))
key = '\n'.join(out) + '\n'
head = ('# Telegram of 10 July 1871; key.tsv applied group by group, nothing corrected; <nnnn> = no value, ? = doubtful value, / = two forms.\n'
        '# The output of the frozen key of 22 Dec 2026 is kept in verification/telegram1871/decryption-frozen-key.txt.\n')
o = []
for l in open(R / 'transcription/v129-130.txt', encoding='utf-8'):
    if l.strip():
        o.append(' '.join(('/'.join(rows[g]['vals']) + ('?' if rows[g]['grade'] == 'doubtful' else '')) if g in rows and rows[g]['vals'] else f'<{g}>' for g in l.split()))
dec = head + '\n'.join(o) + '\n'
def shown(g):
    q = rows[g]
    return '/'.join(q['vals']) + ('?' if q['grade'] == 'doubtful' else '') if q['vals'] else f'[{g}]'
early = []
for n in ('l070', 'l146', 'l156'):
    first = open(R / f'decryption/{n}.txt', encoding='utf-8').readline()
    body = [' '.join(map(shown, l.split())) for l in open(R / f'transcription/{n}.txt', encoding='utf-8') if l.strip() and l[0] != '#']
    early.append((R / f'decryption/{n}.txt', first + '\n' + '\n'.join(body) + '\n'))
bad = 0
for p, t in (*early, (R / 'key.tsv', key), (R / 'decryption/v129-130.txt', dec)):
    if '--check' in sys.argv:
        ok = p.read_text(encoding='utf-8') == t
        bad |= not ok
        print(p.name, 'same' if ok else 'DIFFERENT')
    else:
        open(p, 'w', encoding='utf-8', newline='\n').write(t)
G = [q['grade'] for q in rows.values()]
T = (R / 'transcription/v129-130.txt').read_text().split()
print(len(rows), 'groups:', {k: G.count(k) for k in ('sure', 'probable', 'doubtful', 'none')})
for s in ('1863', '1862', '1870-71'):
    print(' ', s, sum(s in q['src'] for q in rows.values()), 'groups,', sum(q['src'] == [s] for q in rows.values()), 'only there')
c = [g in rows and bool(rows[g]['vals']) for g in T]
d = [g in rows and rows[g]['grade'] == 'doubtful' for g in T]
print('1871 telegram:', len(T), 'groups,', sum(c) - sum(d), 'with a sure or probable value,', sum(d), 'doubtful')
sys.exit(bad)
