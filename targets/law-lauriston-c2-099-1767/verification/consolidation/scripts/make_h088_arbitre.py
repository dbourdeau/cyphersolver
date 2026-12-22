"""Construit inputs/C2099_H088_arbitre.txt (format « glose | codes ») à partir de transcription/H_088.txt (lecteur précédent)
en appliquant l'arbitrage de lecture-fable-088/COMPARAISON-FABLE.md §3-4. Règles (écrites avant calcul) :
 - nombre : lecture « plus probable » nette retenue (R10 : 671 -> 674 selon Fable) ; positions « à arbitrer », « faible » ou indécidables EXCLUES (R08 543, R12 845, R15 644, R19 3?, 261, 581) ;
 - tout nombre portant ? ou lu seulement par un lecteur est exclu ;
 - glose : ligne R03 (désaccord de glose, faible) et R16 (désaccord, deux mots) exclues ; début de R02 (« orable », illisible) coupé ;
 - ligne = rangée de la vue 088 (R01..R19, dans l'ordre de H_088.txt).
usage: python3 -I make_h088_arbitre.py [VERIFICATION_DIR] (reads ../T_088_glossed.txt, which is byte-identical to the frozen H_088.txt)"""
import sys, os, re
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')  # default: the verification folder, relative to this script
lines = [l.rstrip('\n') for l in open(os.path.join(root, '..', 'T_088_glossed.txt'), encoding='utf-8') if not l.startswith('#') and '|' in l]
assert len(lines) == 19
DROP_LINES = {3, 16}
SUBST = {10: {('671', 6): '674'}}          # (code lu, position 0-based) -> valeur arbitrée
EXCL = {8: {7}, 12: {2}, 15: {3}, 19: {5, 6}}  # positions exclues (0-based, dans la liste brute de la rangée)
out = ['# H088 arbitrée (lecteur précédent + arbitrage Fable, COMPARAISON-FABLE.md). 21/12/2026. Vue 088 = GRILLÉE (déjà mesurée) : utilisée ici comme matériel d\'apprentissage, déclaré.', '# v088']
log = []
for i, l in enumerate(lines, 1):
    if i in DROP_LINES: log.append(f'R{i:02d} ligne exclue (gloss contestée)'); continue
    g, c = l.split('|', 1)
    if i == 2: g = re.sub(r'^.*?\{orable\}', '', g)
    toks = c.split()
    keep = []
    for p, t in enumerate(toks):
        if '?' in t: log.append(f'R{i:02d} pos{p} {t} exclu (? ou caché)'); continue
        if i in EXCL and p in EXCL[i]: log.append(f'R{i:02d} pos{p} {t} exclu (arbitrage non tranché)'); continue
        if i in SUBST and (t, p) in SUBST[i]: log.append(f'R{i:02d} pos{p} {t} -> {SUBST[i][(t, p)]} (Fable plus probable)'); t = SUBST[i][(t, p)]
        keep.append(t)
    out.append(g.strip() + ' | ' + ' '.join(keep))
os.makedirs(os.path.join(root, 'consolidation', 'inputs'), exist_ok=True)
open(os.path.join(root, 'consolidation', 'inputs', 'C2099_H088_arbitre.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(log))
