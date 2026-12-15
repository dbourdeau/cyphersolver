"""Règle 5 d'AVENANT-3 : compare L1 (transcription-controlee) et L2 sur l'échantillon de 20.
    python3 -I tools/echantillon_compare.py D6   (depuis lot2/)
Divergence = valeur différente OU compte de jambages différent. > 2 divergences sur 20 → tous les nombres sûrs à
ligature de la dépêche passent en probable (fichier transcription-mesure.tsv)."""
import csv, re, sys
D = sys.argv[1]
rd = lambda p: list(csv.DictReader(open(p), delimiter='\t'))
l1 = {(r['image'], r['ligne'], r['n']): r for r in rd('%s/transcription-controlee.tsv' % D)}
l2 = rd('L2/%s-L2-echantillon.tsv' % D)
num = lambda s: (re.match(r'\s*(\d+)', s or '') or [None, None])[1]
out, div = [], 0
for r in l2:
    a = l1[(r['image'], r['ligne'], r['n'])]
    v1, v2 = num(a['valeur']), num(r['valeur'])
    g1, g2 = (a['ligature'] or '—').strip(), (r['ligature'] or '—').strip()
    d = v1 != v2 or g1 != g2
    div += d
    out.append('%s l.%s n.%s\tL1 %s %s\tL2 %s %s\t%s\t%s' % (r['image'], r['ligne'], r['n'], v1, g1, v2, g2,
               r.get('localisation', ''), 'DIVERGE' if d else 'accord'))
rule = div > 2
rows = rd('%s/transcription-controlee.tsv' % D)
for x in rows:
    if rule and x['type'] == 'num' and x['statut'] == 'sûr' and (x['ligature'] or '—').strip() in ('r', 'ır', 'mr'):
        x['statut'], x['controle'] = 'probable', 'règle 5 : échantillon %d/20 divergents' % div
with open('%s/transcription-mesure.tsv' % D, 'w', newline='') as f:
    w = csv.DictWriter(f, list(rows[0].keys()), delimiter='\t'); w.writeheader(); w.writerows(rows)
with open('L2/%s-echantillon-comparaison.txt' % D, 'w') as f:
    f.write('\n'.join(out) + '\n%d divergences sur %d ; règle 5 %s\n' % (div, len(l2), 'APPLIQUÉE' if rule else 'non déclenchée'))
print(open('L2/%s-echantillon-comparaison.txt' % D).read())
