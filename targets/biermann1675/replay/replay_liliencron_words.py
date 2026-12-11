"""Own replay (not the contributor's script) of the Liliencron v1.1.0 word ledger (issue #1386; liliencron_cvg/counts/word_ledger.tsv
from Craig Vander Galien's repository at commit a375377, 7 Dec 2026). Tallies the final `grade` per dispatch and pooled, compares each
dispatch with documents/coverage.tsv (cipher_words, sure), and checks that every span start and end (side.row.position) exists in
that dispatch's alignment.tsv. It tests the word ledger against the edition's own files, not the witnesses against the images.
Run from the repository root: python -I targets/biermann1675/replay/replay_liliencron_words.py"""
import csv, collections, re
L = 'targets/biermann1675/liliencron_cvg/'
rows = list(csv.DictReader(open(L + 'counts/word_ledger.tsv', encoding='utf-8'), delimiter='\t'))
cov = {r['dispatch']: r for r in csv.DictReader(open(L + 'documents/coverage.tsv', encoding='utf-8'), delimiter='\t')}
by = collections.defaultdict(list)
for r in rows:
    by[r['dispatch']].append(r)
mism, missing = [], 0
for d in sorted(cov):
    w = by.get(d, [])
    s = sum(r['grade'] == 'sure' for r in w)
    ok = len(w) == int(cov[d]['cipher_words']) and s == int(cov[d]['sure'])
    if not ok:
        mism.append(d)
    al = set()
    try:
        for a in csv.DictReader(open(L + 'documents/%s/alignment.tsv' % d, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            al.add('%s.%s.%s' % (a['side'], a['row'], a['position']))
    except FileNotFoundError:
        pass
    for r in w:
        for e in r['span'].split('–'):
            if e not in al:
                missing += 1
    print('%-12s %4d/%-4d %s' % (d, s, len(w), ('%.2f%%' % (100 * s / len(w))) if w else 'all clear'), '' if ok else 'DIFFERS FROM coverage.tsv')
c = collections.Counter(r['grade'] for r in rows)
print('pooled %d/%d = %.2f%%' % (c['sure'], len(rows), 100 * c['sure'] / len(rows)), dict(c))
print('base_grade pooled:', dict(collections.Counter(r['base_grade'] for r in rows)))
print('dispatches differing from coverage.tsv:', mism, '| span ends not found in the alignments:', missing)
