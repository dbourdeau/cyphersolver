"""Rebuild data/fractions.json from readings/T<cat>_reading.tsv (written by scripts/write_readings2.py).
Counts body groups per layer; code 1735 (K1 grade B, does not fit its contexts) is counted as unread.
Run from this folder: python3 scripts/fractions.py"""
import csv, json
cats = ['7142', '7151', '7146', '7147', '7152']
per = {}; tot = {'body': 0, 'settled': 0, 'K1': 0, 'K3': 0, 'K2': 0, 'suspect_1735': 0}
for c in cats:
    rows = list(csv.DictReader(open(f'readings/T{c}_reading.tsv', encoding='utf8'), delimiter='\t'))
    body = [r for r in rows if r['layer'] != 'address']
    d = {'body': len(body),
         'settled': sum(r['transcription'] in ('agree', 'compatible', 'settled_AC', 'settled_BC') for r in body),
         'K1': sum(r['layer'] == 'K1' and r['group_used'] != '1735' for r in body),
         'K3': sum(r['layer'] == 'K3' for r in body), 'K2': sum(r['layer'] == 'K2' for r in body),
         'suspect_1735': sum(r['group_used'] == '1735' for r in body)}
    for k in tot: tot[k] += d[k]
    n = d['body']
    d.update(K1_share=round(d['K1']/n, 3), K1K3_share=round((d['K1']+d['K3'])/n, 3), all_share=round((d['K1']+d['K3']+d['K2'])/n, 3))
    per[c] = d
out = {'per_telegram': per, 'total': tot}
s = json.dumps(out, ensure_ascii=False, indent=1)
old = open('data/fractions.json', encoding='utf8').read() if __import__('os').path.exists('data/fractions.json') else None
open('data/fractions.json', 'w', encoding='utf8').write(s)
print('data/fractions.json', 'unchanged' if old is not None and old.strip() == s.strip() else 'written')
