#!/usr/bin/env python3
# Score PREREG-BENAKI : signes appartenant à des mots LUS / signes décodables (tous les signes transcrits sauf « ?? »).
# Un <S…> compte pour un signe. Contrôle : la concaténation des segments doit redonner la chaîne décodée.
import sys, re
chaine, lecture = sys.argv[1], sys.argv[2]
def signes(s): return len(re.sub(r'<S[^>]*>', '#', s))
ref = {}
for l in open(chaine, encoding='utf-8'):
    lab, _, b = l.rstrip('\n').partition(' ')
    b = re.sub(r'\[[^\]]*\]', '', b).replace('·', '').replace(' ', '')
    ref[lab] = b
tot = sum(signes(v) for v in ref.values())
got = {k: '' for k in ref}; cnt = {'LU': 0, 'DOUTEUX': 0, 'NON LU': 0}; mots = {'LU': 0, 'DOUTEUX': 0, 'NON LU': 0}
ordre = list(ref)
for i, l in enumerate(open(lecture, encoding='utf-8')):
    c = l.rstrip('\n').split('\t')
    if len(c) < 3 or c[0] not in ref: continue
    # le « + » interne à <S…+…> n'est pas une coupure (correction de forme du script, avant toute exécution aboutie)
    parts = re.split(r'\+(?![^<]*>)', c[1].replace(' ', '')); st = c[2].strip().upper()
    if st not in cnt: st = 'NON LU'
    k = ordre.index(c[0])
    for j, p in enumerate(parts): got[ordre[k + j]] += p
    cnt[st] += signes(''.join(parts)); mots[st] += 1
ok = all(got[k] == ref[k] for k in ref)
for k in ref:
    if got[k] != ref[k]: print('ÉCART', k, ref[k], '≠', got[k])
print(f'signes={tot} LU={cnt["LU"]} DOUTEUX={cnt["DOUTEUX"]} NONLU={cnt["NON LU"]} score={cnt["LU"]/tot:.4f} mots={mots} segmentation_conforme={ok}')
