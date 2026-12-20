"""Reading shares per telegram, by layer (fixed after the independent check of 20 Dec 2026).

Body groups are those of readings/T<cat>_reading.tsv (layer != address). The code of each group is the settled
transcription in data/settled_<cat>.tsv; a group the readers do not agree on (status DIFF) counts as unread unless
settlement/SETTLEMENT_E.tsv settles it. Layers in order: K1 (frozen, A/B, 1735 excluded), K5 (7142 collation, codes
marked provisional excluded), then K3 and K2 (shown for information, not in the share).
7142 is counted from its hand collation (collation_7142/collation_manual_7142.tsv), not by applying the key, so that the
groups where the key value contradicts the period texts stay holes."""
import csv, os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from common import T, BASE, k1_frozen, _rows

K1 = {c for c, (ch, g) in k1_frozen().items() if g in 'AB' and c != '1735'}
K5 = {r['code'] for r in _rows(os.path.join(BASE, 'collation_7142', 'K5_7142_collation.tsv'))}
K3 = {r['code'] for r in _rows(os.path.join(T, 'data', 'K3_wu_key.tsv'))} - {'1001', '1853'}
K2 = {r['code'] for r in _rows(os.path.join(T, 'data', 'K2_wu_key.tsv')) if r['grade'] == 'I'}
SET = {(r['cat'], int(r['row_index'])): r['settled'] for r in _rows(os.path.join(BASE, 'settlement', 'SETTLEMENT_E.tsv'))}

res = {}; tot = {'body': 0, 'K1': 0, 'K5': 0, 'unsettled': 0, 'read': 0}
for cat in ['7142', '7151', '7146', '7147', '7152']:
    R = list(csv.DictReader(open(os.path.join(T, 'readings', f'T{cat}_reading.tsv'), encoding='utf8'), delimiter='\t'))
    S = list(csv.DictReader(open(os.path.join(T, 'data', f'settled_{cat}.tsv'), encoding='utf8'), delimiter='\t'))
    assert len(R) == len(S)
    body = []
    for i, (r, s) in enumerate(zip(R, S)):
        if r['layer'] == 'address': continue
        if s['status'] == 'DIFF':
            g = SET.get((cat, i), 'open'); g = None if g == 'open' else g
        else:
            g = s['settled']
        body.append(g)
    n = len(body)
    d = {'body': n, 'unsettled': sum(g is None for g in body),
         'K1': sum(g in K1 for g in body if g), 'K5': sum(g in K5 and g not in K1 for g in body if g),
         'K3_more': sum(g in K3 and g not in K1 and g not in K5 for g in body if g),
         'K2_more': sum(g in K2 and g not in K1 and g not in K5 and g not in K3 for g in body if g)}
    d['read'] = d['K1'] + d['K5']
    if cat == '7142':
        c = list(csv.DictReader(open(os.path.join(BASE, 'collation_7142', 'collation_manual_7142.tsv'), encoding='utf8'), delimiter='\t'))
        d['key_applied'] = d['read']
        d['read'] = sum(r['class'].startswith('read') for r in c)
    d['K1_share'] = round(d['K1'] / n, 3); d['read_share'] = round(d['read'] / n, 3)
    res[cat] = d
    for k in tot: tot[k] += d[k]
tot['K1_share'] = round(tot['K1'] / tot['body'], 3); tot['read_share'] = round(tot['read'] / tot['body'], 3)
res['total'] = tot
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open(os.path.join(BASE, 'count.json'), 'w'), indent=1)
