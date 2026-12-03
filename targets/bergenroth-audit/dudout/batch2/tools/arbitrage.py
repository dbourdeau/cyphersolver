"""Arbitrage des doutes (AVENANT-2) : accord L1/L2 sur les nombres extraits → retenu (statut inchangé, jamais « sûr ») ;
sinon N. Revue à la main conseillée pour les choix non numériques.   python3 -I tools/arbitrage.py D6   (depuis lot2/)"""
import csv, re, sys
D = sys.argv[1]
rd = lambda p: list(csv.DictReader(open(p), delimiter='\t'))
l1 = {r['id']: r for r in rd('%s/doutes.tsv' % D)}
nums = lambda s: re.findall(r'\d{2,4}', s or '')
with open('L2/%s-arbitrages.tsv' % D, 'w') as f:
    f.write('id\tchoix_L1\tchoix_L2\tissue\n')
    acc = 0
    for r in rd('L2/%s-L2-doutes.tsv' % D):
        a = l1[r['id']]['ton_choix']; b = r['choix_L2']
        norm = lambda t: re.sub(r'[^a-zñç]', '', t.lower().split('(')[0])
        ok = (nums(a) and nums(a) == nums(b)) or (not nums(a) and not nums(b) and norm(a) and norm(a) == norm(b))
        acc += bool(ok)
        f.write('%s\t%s\t%s\t%s\n' % (r['id'], a.replace('\t', ' '), b.replace('\t', ' '), 'retenu' if ok else 'N'))
print(D, acc, 'retenus sur', len(l1))
