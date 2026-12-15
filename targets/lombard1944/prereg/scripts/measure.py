# Mesure unique (apres gel, apres le balayage) : choisit le meilleur candidat (accord LCS d'entrainement) parmi
# mesure/grid_*.txt et mesure/a1_albertelli.txt ; s'il atteint 0,85 en entrainement, mesure UNE fois l'accord sur les
# 32 positions tenues a part, contre 200 temoins (cles aleatoires des memes longueurs, meme variante).
# Critere (PREREG) : accord >= 0,85 ET >= meilleur temoin + 0,30. Sinon : pas de validation, la portion reste intacte.
import sys, os, glob, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from runlib import parse
flag = os.path.join(BASE, 'mesure', 'VALIDATION-FAITE')
assert not os.path.exists(flag), 'validation deja faite : une seule mesure'
best = None
for f in glob.glob(os.path.join(BASE, 'mesure', 'grid_*.txt')):
    v = os.path.basename(f)[5:-4]
    for l in open(f):
        if l[0] == '#' or '|' not in l: continue
        r = parse(l); r['v'] = v
        if best is None or r['lcs'] > best['lcs']: best = r
a1 = os.path.join(BASE, 'mesure', 'a1_albertelli.txt')
if os.path.exists(a1):
    for l in open(a1):
        if l[0] == '#': continue
        fname, conv, v, ag = l.split(); ag = float(ag)
        if ag >= 0.85 and (best is None or ag > best['lcs']):
            FORMS = {'thomas29': 'NATURECOULEURSLELECOUCHERTOUT', 'baertl27': 'NATURECOULEURLELECOUCHETOUT'}
            k1s, k2s = (FORMS[fname], FORMS[fname]) if conv.startswith('K1=K2') else conv.split('/')
            best = dict(v=v, k1=len(k1s), k2=len(k2s), lcs=ag, seg=0, beam=0, K1=order(k1s), K2=order(k2s))
out = open(os.path.join(BASE, 'mesure', 'RESULTAT-mesure.txt'), 'w')
out.write('meilleur candidat du balayage : variante %s k1=%d k2=%d lcs_train=%.3f seg=%.3f beam=%d\n' % (best['v'], best['k1'], best['k2'], best['lcs'], best['seg'], best['beam']))
if best['lcs'] < 0.85:
    out.write('-> sous le seuil de candidature 0,85 : AUCUNE validation lancee ; les 32 positions tenues a part restent intactes.\n'); sys.exit(0)
open(flag, 'w').write('1\n')
C = variant(best['v']).replace('?', '.'); d = dec(dec(C, best['K2']), best['K1'])
H = holdout(); val = agree_at(d, H, validation=True)
rnd = random.Random(20261129); tem = []
for _ in range(200):
    a = list(range(best['k1'])); b = list(range(best['k2'])); rnd.shuffle(a); rnd.shuffle(b)
    tem.append(agree_at(dec(dec(C, b), a), H, validation=True))
ok_ = val >= 0.85 and val >= max(tem) + 0.30
out.write('validation (32 positions tenues a part) : %.3f ; temoins : max %.3f moyenne %.3f -> %s\n' % (val, max(tem), sum(tem)/len(tem), 'REUSSITE' if ok_ else 'ECHEC'))
out.write('K2 = %s\nK1 = %s\ndechiffrement = %s\n' % (best['K2'], best['K1'], d))
