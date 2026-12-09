"""Round 29 (issue #1594): apply Viktor Kvant's Chiffre n:o 1 key of his first deposit (Zenodo 10.5281/zenodo.24869522,
c1_nyckel_full.tsv, 5 Dec 2026; copied in zenodo_24869522/) to this folder's transcription of 90R-93L and compare with key_c02.
Usage: python check_c1_dec5.py [path to c1_nyckel_full.tsv]"""
import csv, json, re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
V = {r["kod"]: r["varde"] for r in csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else HERE / "zenodo_24869522/c1_nyckel_full.tsv", encoding='utf-8'), delimiter='\t')}
K = json.load(open(HERE.parent / 'sysA_1616/keyc02/key_c02.json', encoding='utf-8')); K = K.get('key', K)
toks = []
for line in open(HERE.parent / 'sysA_1616/letter90/c90R-93L_merged.txt', encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    rest = line.split(None, 1)[1] if ' ' in line.strip() else ''
    toks += [t.rstrip('?') for t in re.split(r'[.|\s]+', rest) if t.strip()]
cov = sum(1 for t in toks if V.get(t))
both = ag = 0
for t in toks:
    a = V.get(t); b = [x for x in K.get(t, []) if x]
    if a and b:
        both += 1; ag += a.lower() in [x.lower() for x in b]
print(f'tokens {len(toks)}; with a value in his key {cov} ({cov/len(toks):.3f}); with a value in both {both}, same value {ag} ({ag/both:.3f})')
