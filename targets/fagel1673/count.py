"""Strict count of cipher words: python3 -I -B count.py. A hole is a slip, a doubtful number, a word code, or a word that needs a letter
value found only after the test (basis "resolution ... after the test" in key.tsv)."""
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(D, 'decryption.tsv'), encoding='utf-8'), delimiter='\t'))
late = {(r['table'], r['number']) for r in csv.DictReader(open(os.path.join(D, 'key.tsv'), encoding='utf-8'), delimiter='\t') if 'after the test' in r['basis']}
SLIP = {('809R.05', 'if'), ('810L.01', 'blyfft'), ('810L.05', 'dte'), ('810R.03', 'sica'), ('813L.04', 'iqny'), ('813L.08', 'maiestaytan')}
DOUBT = {('809R.05', 'groot'), ('810L.27', 'geelogneert'), ('810L.32', 'geabandonneert'), ('810R.21', 'strecken'),
         ('813L.12', 'comen'), ('813L.15', 'des'), ('813R.13', 'consenteren'), ('813R.33', 'hoochstgem')}
EXTRA = {'datmen': 1, 'geduyrendedenseluen': 1, 'n': -1}  # two words run together; "hebbe; n" is one word
seen = set(); res = {}
for part, pages in (('letter', ('809', '810')), ('resolution', ('812', '813', '814'))):
    c = dict(words=0, codes=0, slips=0, doubtful=0, late=0)
    for r in rows:
        if r['place'][:3] not in pages: continue
        k = (r['place'], r['value']); c['words'] += 1 + EXTRA.get(r['value'], 0)
        if r['table'] == 'word': c['codes'] += 1
        elif k in SLIP: c['slips'] += 1; seen.add(k)
        elif k in DOUBT: c['doubtful'] += 1; seen.add(k)
        elif any((r['table'], n) in late for n in r['numbers'].split()): c['late'] += 1
    c['read'] = c['words'] - c['codes'] - c['slips'] - c['doubtful'] - c['late']; res[part] = c
    print(part, c, '%.3f' % (c['read'] / c['words']))
assert seen == SLIP | DOUBT, (SLIP | DOUBT) - seen
t = {k: sum(c[k] for c in res.values()) for k in res['letter']}
print('both', t, '%.3f' % (t['read'] / t['words']))
