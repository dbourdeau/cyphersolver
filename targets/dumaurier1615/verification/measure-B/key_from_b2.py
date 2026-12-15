"""Convertit TABLE-B2.tsv (1623, fr. 15954) en clé de mesure, SANS rien modifier ni choisir à la main.
Règle (fixée avant toute transcription de la lettre B du 4/11/1615) :
- on garde les codes dont attest_total >= 2 et dont la valeur n'est ni vide ni ∅ ;
- valeur : contenu entre parenthèses ôté, '?' ôtés, 1re alternative avant '/', puis normalisation de la glose
  (minuscules, sans accents, a-z, j->i, v->u, y->i)."""
import csv, sys, re, unicodedata
def norm(v):
    v = re.sub(r'\([^)]*\)', '', v).replace('?', '')
    v = v.split('/')[0]
    v = unicodedata.normalize('NFD', v.lower()); v = ''.join(c for c in v if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', v).replace('j', 'i').replace('v', 'u').replace('y', 'i')
out = open(sys.argv[2], 'w'); out.write('#label\tvaleur\t(source TABLE-B2.tsv, attest_total >= 2)\n'); n = 0
for r in csv.DictReader(open(sys.argv[1]), delimiter='\t'):
    v = r['valeur'].strip()
    if not v or v == '∅' or int(r['attest_total'] or 0) < 2: continue
    nv = norm(v)
    if not nv: continue
    out.write(f"{r['code']}\t{nv}\n"); n += 1
print(n, 'codes')
