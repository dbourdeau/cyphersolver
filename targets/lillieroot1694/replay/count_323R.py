"""Own count (not the contributor's script) of the Swedish dispatch 00323R from his word-by-word reading
(contributor_kvant/v2_2026-12-09/reading_00323R_swedish.tsv, Zenodo 10.5281/zenodo.25002914): checks that the groups of the
reading are exactly the groups of his transcription (contributor_kvant/D/323_R.tsv) in order, and counts words by the read
bar (probable and hole both count as holes). Run from the repository root: python -I targets/lillieroot1694/replay/count_323R.py"""
import csv, collections
H = 'targets/lillieroot1694/contributor_kvant/'
tx = [g for l in list(open(H + 'D/323_R.tsv', encoding='utf-8'))[1:] for g in l.split('\t')[2].split()]
r = list(csv.DictReader(open(H + 'v2_2026-12-09/reading_00323R_swedish.tsv', encoding='utf-8'), delimiter='\t'))
rg = [g for x in r for g in x['groups'].split()]
print('groups in transcription', len(tx), '| in reading', len(rg), '| same sequence', tx == rg)
st = collections.Counter(x['status'] for x in r); src = collections.Counter(x['source'] for x in r)
print('words', len(r), dict(st), 'sources', dict(src))
print('read share (sure only): %d of %d = %.1f%%' % (st['sure'], len(r), 100 * st['sure'] / len(r)))
for x in r:
    if x['status'] != 'sure': print('  ', x['lines'], x['word'], x['groups'], '| gloss:', x['gloss'], '|', x['status'])
