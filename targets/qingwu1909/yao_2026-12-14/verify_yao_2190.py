"""Checks of the files sent by Jason Yao (issue #2190, 14 Dec 2026) against this folder.

Run from this folder: python -X utf8 verify_yao_2190.py   (standard library only; reads the four TSVs here and ../key.tsv,
../data/settled_<cat>.tsv, ../item10_k4/results/align_7142_item10.tsv; writes conflicts_with_main.tsv).
It reproduces arithmetic and cross-consistency only. It does not look at a scan, and it does not change key.tsv.
"""
import csv, os, collections

H = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(H)


def tsv(path, skip_comments=False):
    with open(path, encoding='utf8', newline='') as f:
        lines = [l for l in f if not (skip_comments and l.startswith('#'))]
    return list(csv.DictReader(lines, delimiter='\t'))


K = {r['code']: r for r in tsv(os.path.join(H, 'wu_2190_key.tsv'))}
main = {r['code']: r for r in tsv(os.path.join(UP, 'key.tsv'), True)}
print('key: %d rows, %d distinct codes, %d distinct characters' % (
    len(K), len(K), len({r['char'] for r in K.values()})), dict(collections.Counter(r['basis'] for r in K.values())))

# conflicts with key.tsv
conf = []
ov = [c for c in K if c in main]
for c in ov:
    if main[c]['character'] != K[c]['char']:
        conf.append((c, main[c]['character'], main[c]['layer'], K[c]['char'], K[c]['basis'], K[c]['evidence']))
print('overlap with key.tsv: %d of %d main codes; %d differ' % (len(ov), len(main), len(conf)))

# the Ministry's own text (item 10) as the repository's collation of 7142 reads it
al = {}
for r in tsv(os.path.join(UP, 'item10_k4', 'results', 'align_7142_item10.tsv')):
    if r['reading']:
        al.setdefault(r['reading'], set()).add(r['char'])
with open(os.path.join(H, 'conflicts_with_main.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['code', 'key.tsv_value', 'key.tsv_layer', 'contributor_value', 'contributor_basis',
                'item10_alignment_in_this_folder', 'contributor_evidence'])
    for c, mv, ml, kv, kb, ev in conf:
        w.writerow([c, mv, ml, kv, kb, '/'.join(sorted(al.get(c, []))) or '-', ev])
for c, mv, ml, kv, kb, ev in conf:
    print('  %s key.tsv %s (%s) | contributor %s (%s) | item 10 alignment here: %s' % (
        c, mv, ml, kv, kb, '/'.join(sorted(al.get(c, []))) or '-'))

# change table, code-order table, gap table: tallies
G = tsv(os.path.join(H, 'wu_2190_group_changes.tsv'))
print('group changes: %d records' % len(G), dict(collections.Counter(g['strict_tally_treatment'] for g in G)))
CO = tsv(os.path.join(H, 'wu_2190_code_order_groups.tsv'))
print('code-order groups:', len(CO), dict(collections.Counter(r['telegram'] for r in CO)))
GP = tsv(os.path.join(H, 'wu_2190_7152_gaps.tsv'))
print('7152 gap list: %d holes' % len(GP), dict(collections.Counter(r['gap_category'] for r in GP)))
print('7152 holes + fixed = 666: stated fixed 289 ->', 666 - len(GP))

# strict tally recomputed from his key + the repository's settled files + his change table
# (the four short telegrams; 7152 has headers on seven forms and is not recomputed here)
N = {'7142': 247, '7151': 103, '7146': 113, '7147': 162}
STATED = {'7142': 232, '7151': 60, '7146': 65, '7147': 99}
for t, n in N.items():
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(UP, 'data', 'settled_%s.tsv' % t), encoding='utf8')][1:]
    body = rows[len(rows) - n:]
    ch = {int(g['pos']): g for g in G if g['telegram'] == t}
    fixed = nokey = 0
    for i, r in enumerate(body, 1):
        code = r[7]
        c = ch.get(i)
        if c and c['strict_tally_treatment'] != 'counted_by_key_basis':
            code = c['new_code']
        if c and c['strict_tally_treatment'] in ('hole_not_on_scan', 'hole_left_open'):
            continue
        k = K.get(code)
        if not k:
            nokey += 1
        elif k['basis'] != 'code_order_and_sense':
            fixed += 1
    print('%s: %d groups; fixed %d (%.2f%%) recomputed; he states %d; groups with no key row %d' % (
        t, n, fixed, 100 * fixed / n, STATED[t], nokey))
