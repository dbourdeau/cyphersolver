"""Own replay (not the contributor's script) of Craig Vander Galien's sure-word list for K 259 images 87-89 (issue #1389; word list
filed as cvg_87-89/counts/k259.tsv from his repository at commit b5d5deb, 7 Dec 2026).
1. Tally of the three columns: baseline_class (his first count), class (second pass, the clear's spellings), earlier_spelling_class.
2. Each row's cipher groups compared with the groups of the filed second-pass transcription documents/87-89_v2.txt over the row's
   span (line.slot, slots counted over groups; slashes, '=' and the supralinear insertion not counted as slots).
3. The promotions listed by the kind of basis given.
Run from the repository root: python -I targets/duben1764/cvg_87-89/replay/replay_counts.py"""
import csv, re, collections
R = 'targets/duben1764/cvg_87-89/'
rows = list(csv.DictReader(open(R + 'counts/k259.tsv', encoding='utf-8'), delimiter='\t'))
for col in ('baseline_class', 'class', 'earlier_spelling_class'):
    c = collections.Counter(r[col] for r in rows)
    print('%-22s %d/%d = %.2f%%' % (col, c['sure'], len(rows), 100 * c['sure'] / len(rows)), dict(c))
tx = {}
for l in open(R + 'documents/87-89_v2.txt', encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    name, _, rest = l.rstrip('\n').partition(' ')
    rest = re.sub(r'\{ins:[^}]*\}', '', rest)
    tx[name] = [t for t in rest.split() if t not in ('/', '=') and re.search(r'\d', t)]
order = [(n, i + 1) for n in tx for i in range(len(tx[n]))]
idx = {a: i for i, a in enumerate(order)}
bad, skipped = [], 0
for r in rows:
    m = re.match(r'(\w+)\.(\d+)–(\w+)\.(\d+)$', r['span'])
    if not m:
        skipped += 1
        continue
    a, b = (m.group(1), int(m.group(2))), (m.group(3), int(m.group(4)))
    if a not in idx or b not in idx:
        bad.append((r['id'], r['span'], 'not in transcription'))
        continue
    seg = ' '.join(tx[n][s - 1] for n, s in order[idx[a]:idx[b] + 1])
    if seg.replace('=', '') != r['cipher_groups'].replace('=', ''):
        bad.append((r['id'], r['cipher_groups'], seg))
print('rows checked against the transcription:', len(rows) - skipped, '| spans not parsed (insertions, supplied words):', skipped)
print('rows whose groups differ from the transcription:', len(bad))
for x in bad[:20]:
    print('  ', x)
prom = [r for r in rows if r['baseline_class'] != 'sure' and r['class'] == 'sure']
print('promotions:', len(prom), dict(collections.Counter(r['proposed_basis'] for r in prom)))
print('holes after the second pass:')
for r in rows:
    if r['class'] != 'sure':
        print('  ', r['id'], r['class'], r['span'], r['cipher_groups'], r['reading'])
