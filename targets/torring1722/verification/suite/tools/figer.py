# figer.py : texte commun des deux copies. Usage : python3 -I -B outils/figer.py > fige/wien143_suite.txt
# Lignes de la copie a ; nombre suivi de ! = tranche sur l'image par le coordinateur, qui connait la cle (tableau T).
import re, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lire(f):
    d = {}
    for l in open(f, encoding='utf-8'):
        if l[0] != '#' and ':' in l:
            r, t = l.rstrip('\n').split(':', 1); d[r.strip()] = t.strip()
    return d
a, b = lire(H+'/copies/a.txt'), lire(H+'/copies/b.txt')
NUM = r'(?<![\w?])[0-9w_][0-9w_?]*,?(?![\w?])'
T = {  # ligne : (forme de a, forme retenue)
 '248G.1': ('2w', '2__!'), '248G.4': ('3?14', '314!'), '248G.5': ('573?', '573!'), '248D.25': ('8?06', '806!'), '249G.13': ('8?29', '829!'),
 '250D.10': ('723?', '723!'), '252G.10': ('76?2', '7_2!'), '252G.14': ('80?6', '806!'), '252G.19': ('79?5?', '79_!'), '252G.24': ('72?5', '725!'),
 '252D.6': ('715', '715!'), '254C.2': ('71?5', '725!'), '253G.2': ('81?6', '816!'), '253G.8': ('788 788', '788 788!'), '258G.18': ('750', '750!'),
 '260G.11': ('762', '762!'), '262G.5': ('792', '792!'), '319D.3': ('800', '800!'), '319D.13': ('800', '800!'), '319D.17': ('1?58 626 118 400', '158! 626 118 400!'),
 '319D.23': ('400', '400!'), '319G.19': ('7?77 65?6', '777! 6_6!'), '256D.10': ('77?9?_', '779_!'),
}
C = {'043D.13': ("asseurer", "asseurer"), '090D.11': ("l'eu?-", "l'ex-")}
TOUT = {'043G', '043D', '090D', '248G', '248D', '249G', '249D', '250G', '251D', '253D', '254C'}
print('# BayHStA, Gesandtschaft Wien 143: common text of two blind copies, second batch. Lying knot = 8. Lines of copy a; {clear text} was not collated letter by letter.')
print("# n! = settled on the image by the coordinator, who knew the key (copies differed or a copy was unsure). _ = not legible. [struck:...] [added:...]. m = margin, M = text in the middle of the sheet, C = centre.")
print('# Views 250 to 262 (251, 253 right and 254 excepted) and 319: only the lines with a number.')
def nb(t): return [x.replace('w', '8').rstrip(',') for x in re.findall(NUM, re.sub(r'\{[^}]*\}', ' ', t))]
for r, t in a.items():
    p = r.split('.')[0]; num = nb(t)
    if r == '318D.11': continue                    # tache, pas un nombre
    if not num and p not in TOUT: continue
    if r in T:
        x, y = T[r]; assert x in t, r
        t = t.replace(x, y, 1)
    elif num and num != nb(b.get(r, '')): sys.exit(f'desaccord non tranche {r}: {num} / {nb(b.get(r, ""))}')
    if r in C: t = t.replace(*C[r])
    t = re.sub(NUM, lambda m: m.group(0).replace('w', '8').rstrip(','), t) if '{' not in t else ''.join(s if s.startswith('{') else re.sub(r'[0-9w_]+,?', lambda m: m.group(0).replace('w', '8').rstrip(','), s) for s in re.split(r'(\{[^}]*\})', t))
    print(r, t.replace('[barre:', '[struck:').replace('[ajout:', '[added:'))
