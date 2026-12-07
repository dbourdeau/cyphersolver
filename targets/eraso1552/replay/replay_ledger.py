"""Own replay (not the contributor's script) for Craig Vander Galien's edition of the Eraso memorandum (AGS Estado 1380, ff.
151-154, issue #1386): applies his frozen key (contributor_cvg/key/key_frozen.json, no overlay) to the sign ledger
(contributor_cvg/documents/tokens_consensus.tsv, column `final`) and compares each cipher sign's value with the `plaintext`
column the edition prints; counts the line types, the contested positions and the uncertain signs. This tests that ledger,
key and printed reading agree with one another, not that the ledger agrees with the images (PARES was not reachable).
Run from the repository root: python -I targets/eraso1552/replay/replay_ledger.py"""
import csv, json, collections
C = 'targets/eraso1552/contributor_cvg/'
k = json.load(open(C + 'key/key_frozen.json', encoding='utf-8'))
tab = {}
for sec in ('letters', 'doubles', 'syllables', 'nomenclator'):
    tab.update(k[sec])
rows = list(csv.DictReader(open(C + 'documents/tokens_consensus.tsv', encoding='utf-8'), delimiter='\t'))
print('rows', len(rows), dict(collections.Counter(r['kind'] for r in rows)))
print('pages', sorted(set(int(r['page']) for r in rows)))
c = collections.Counter(); other = collections.Counter()
for r in rows:
    if r['kind'] != 'cipher':
        continue
    v = tab.get(r['final'])
    if v is None:
        c['sign not in the key'] += 1
    elif v == r['plaintext']:
        c['same value as printed'] += 1
    elif r['plaintext'] == '[?%s]' % v:
        c['same value, printed with a doubt mark'] += 1
    else:
        c['different'] += 1; other[(r['final'], v, r['plaintext'])] += 1
print(dict(c)); print('different:', other.most_common(5))
print('uncertain-flagged cipher signs', sum(1 for r in rows if r['kind'] == 'cipher' and r['uncertain'] == '1'))
print('contested positions', sum(1 for r in rows if r['kind'] == 'contested'))
print('distinct signs used', len(set(r['final'] for r in rows if r['kind'] == 'cipher')))
