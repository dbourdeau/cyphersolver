#!/usr/bin/env python3
# Décodage mécanique (PREREG-BENAKI, étape 4). Règle gelée :
#  - jeton nettoyé de ses « ? » ; valeur = lettre du jeton exact dans CLE-V2.tsv (première lettre grecque de la colonne « lettre ») ;
#  - jeton exact absent : valeur du code de base (avant le point), SAUF pour S02, S04, S08, S11 (la marque change la lettre) → non résolu ;
#  - lettre « — » ou jeton inconnu → non résolu, rendu <Snn…> ; « ?? » → illisible, rendu [?] et exclu du dénominateur.
#  - « | » → espace ; « / » → « · » ; tout ce qui est entre crochets [ ] est du clair ou une description, recopié tel quel et non compté.
import sys, re
cle, trans = sys.argv[1], sys.argv[2]
M = {}
for i, l in enumerate(open(cle, encoding='utf-8')):
    if i == 0: continue
    c = l.rstrip('\n').split('\t')
    g = re.search(r'[Ͱ-Ͽ]', c[1])
    M[c[0]] = g.group(0) if g else None
STRICT = {'S02', 'S04', 'S08', 'S11'}
tot = res = ill = 0
for line in open(trans, encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    lab, _, body = line.rstrip('\n').partition(' ')
    out = []
    for part in re.split(r'(\[[^\]]*\])', body):
        if part.startswith('['): out.append(part); continue
        for t in part.split():
            if t == '|': out.append(' '); continue
            if t == '/': out.append(' · '); continue
            if t.strip('?') == '': ill += 1; out.append('[?]'); continue
            q = t.replace('?', '')
            if not re.match(r'^S\d\d', q): out.append('{' + t + '}'); continue
            tot += 1
            v = M.get(q, 'ABS')
            if v == 'ABS':
                base = q.split('.')[0]
                v = None if base in STRICT else M.get(base)
            if v: res += 1; out.append(v)
            else: out.append('<' + q + '>')
    print(lab, ''.join(out))
print(f'# signes {tot} résolus {res} couverture {res/tot:.4f} illisibles {ill}' if tot else '# vide')
