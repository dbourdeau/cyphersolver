"""Contrôle automatique AVENANT-3 (règles 1, 3, 4) et tirage de l'échantillon (règle 5). Gelé avant lecture du lot 2.

    python3 -I lot2/tools/coherence.py lot2/D6      (depuis le dossier de l'audit ; chemins relatifs)

Entrée  : <dossier>/transcription.tsv, colonnes image ligne n forme_vue ligature type valeur statut remarque
          ligature ∈ {—, r, ır, mr} (jambages comptés devant le r, recadrage ×3) ; valeur « NNNN → mot ».
Sorties : <dossier>/transcription-controlee.tsv (statut corrigé, colonne controle ajoutée),
          <dossier>/coherence.log, <dossier>/echantillon-L2.tsv (20 nombres « sûrs » à ligature, graine fixe).
Règles : nombre de C des centaines c = ((valeur % 1000) // 100) % 5 ;
  c ≥ 1 et ligature non notée → probable (règle 1) ; r ⇔ c = 1 ; ır ⇔ c = 2 ; mr ⇔ c ∈ {3, 4} (règle 4) ;
  mr « sûr » → probable sauf si la remarque contient « hors plage » (seul candidat restant, règle 3).
"""
import csv, os, random, re, sys

SEED = 20261129
D = sys.argv[1]
ALLOWED = {'r': {1}, 'ır': {2}, 'mr': {3, 4}}
rows = list(csv.DictReader(open(os.path.join(D, 'transcription.tsv')), delimiter='\t'))
log, sure_lig = [], []
for r in rows:
    r['controle'] = ''
    if r.get('type') != 'num' or r.get('statut') != 'sûr':
        continue
    m = re.match(r'\s*(\d+)', r.get('valeur', ''))
    if not m:
        r['statut'], r['controle'] = 'probable', 'valeur illisible'
        continue
    v = int(m.group(1)); c = ((v % 1000) // 100) % 5
    lig = (r.get('ligature') or '—').strip()
    why = ''
    if c >= 1 and lig not in ALLOWED:
        why = 'jambages non notés (règle 1)'
    elif lig in ALLOWED and c not in ALLOWED[lig]:
        why = 'forme %s incompatible avec %d (règle 4)' % (lig, v)
    elif lig == 'mr' and 'hors plage' not in r.get('remarque', ''):
        why = 'mr tranché sans exclusion hors plage (règle 3)'
    if why:
        r['statut'], r['controle'] = 'probable', why
        log.append('%s l.%s n.%s %s : %s' % (r['image'], r['ligne'], r['n'], v, why))
    elif lig in ALLOWED:
        sure_lig.append(r)
cols = list(rows[0].keys()) if rows else []
with open(os.path.join(D, 'transcription-controlee.tsv'), 'w', newline='') as f:
    w = csv.DictWriter(f, cols, delimiter='\t'); w.writeheader(); w.writerows(rows)
key = lambda r: (r['image'], int(r['ligne']), int(r['n']))
pool = sorted(sure_lig, key=key)
sample = random.Random(SEED).sample(pool, min(20, len(pool)))
with open(os.path.join(D, 'echantillon-L2.tsv'), 'w') as f:
    f.write('image\tligne\tn\n')
    for r in sorted(sample, key=key):
        f.write('%s\t%s\t%s\n' % (r['image'], r['ligne'], r['n']))
with open(os.path.join(D, 'coherence.log'), 'w') as f:
    f.write('graine %d ; nombres sûrs à ligature après contrôle : %d ; échantillon : %d ; rétrogradés : %d\n'
            % (SEED, len(pool), len(sample), len(log)))
    f.write('\n'.join(log) + '\n')
print(open(os.path.join(D, 'coherence.log')).read().splitlines()[0])
