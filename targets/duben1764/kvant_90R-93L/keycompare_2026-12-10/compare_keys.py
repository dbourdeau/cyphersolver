"""Key-level comparison (10 Dec 2026, issue #1313 follow-up, item N28): Viktor Kvant's 5 Dec 2026 keys of K 259
(Zenodo 10.5281/zenodo.24869522: c1_nyckel_full.tsv for Chiffre n:o 1, c2_nyckel_full.tsv for Chiffre n:o 2; copied in
../zenodo_24869522/) against Brice Dudout's keys in this folder: key_c01 (dudout/system_a/key_c01.json) and key_c02
(sysA_1616/keyc02/key_c02.json) for n:o 1 = system A, key_systemB_c04 (dudout/c04/key_systemB_c04.json) for n:o 2 = system B.
Per code present in both keys: same value (case-insensitive, one of the listed alternatives), null in both, null in one
only, or a different value; a value that contains the other (e.g. 445 mon / n) is counted apart as "nested".
Run from the repository root:  python -I targets/duben1764/kvant_90R-93L/keycompare_2026-12-10/compare_keys.py"""
import csv, json, pathlib
T = pathlib.Path('targets/duben1764')
Z = T / 'kvant_90R-93L/zenodo_24869522'
def kv(p):
    out = {}
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        v = (r.get('varde') or '').strip()
        out[r['kod'].strip()] = '' if v in ('', '<NULL>') else v.lower()
    return out
def dj(p):
    d = json.load(open(p, encoding='utf-8')); d = d.get('key', d)
    return {k: [x.lower() for x in (v if isinstance(v, list) else [v]) if isinstance(x, str)] for k, v in d.items()}
def cmp(name, a, b, out):
    common = sorted(set(a) & set(b), key=lambda x: int(x) if x.isdigit() else 10**9)
    n = {'same': 0, 'null both': 0, 'null in Kvant only': 0, 'null in Dudout only': 0, 'nested': 0, 'different': 0}
    rows = []
    for k in common:
        x = a[k]; ys = [y for y in b[k] if y]
        if not x and not ys: c = 'null both'
        elif not x: c = 'null in Kvant only'
        elif not ys: c = 'null in Dudout only'
        elif x in ys: c = 'same'
        elif any(x in y or y in x for y in ys): c = 'nested'
        else: c = 'different'
        n[c] += 1
        if c not in ('same', 'null both'):
            rows.append((k, x, '/'.join(b[k]), c))
    print('%s: Kvant %d codes, Dudout %d codes, in both %d; only Kvant %d, only Dudout %d' % (name, len(a), len(b), len(common), len(set(a) - set(b)), len(set(b) - set(a))))
    print('   ' + '; '.join('%s %d' % kv_ for kv_ in n.items()))
    for r in rows:
        out.write('%s\t%s\t%s\t%s\t%s\n' % ((name,) + r))
c1, c2 = kv(Z / 'c1_nyckel_full.tsv'), kv(Z / 'c2_nyckel_full.tsv')
with open(T / 'kvant_90R-93L/keycompare_2026-12-10/differences.tsv', 'w', encoding='utf-8') as out:
    out.write('comparison\tcode\tKvant\tDudout\tclass\n')
    cmp('n:o 1 Kvant c1 vs key_c01', c1, dj(T / 'dudout/system_a/key_c01.json'), out)
    cmp('n:o 1 Kvant c1 vs key_c02', c1, dj(T / 'sysA_1616/keyc02/key_c02.json'), out)
    cmp('n:o 2 Kvant c2 vs key_systemB_c04', c2, dj(T / 'dudout/c04/key_systemB_c04.json'), out)
    cmp('cross-check: Kvant c2 vs key_c02 (different systems, expected low)', c2, dj(T / 'sysA_1616/keyc02/key_c02.json'), out)
