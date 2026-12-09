"""Mesure unique PREREG-A2-a117. usage: python3 -I mesure_a2.py TABLE CHIFFRE_TSV GLOSE_TSV
Décodage : jeton (normalisé comme tools/rowsload.py pour a117 : '6'->sixloop, [a/b]->a) -> valeur de la table ; séparateurs | , - = ignorés ;
jeton inconnu ou '?' -> rien ; passages «clair» ignorés. Glose : mots de type 'glose' seulement, normalisés (minuscules, sans accents,
lettres a-z seules, j->i, v->u, mots raturés x: et '?' exclus, crochets d'abréviation développés). Les deux textes sont concaténés dans l'ordre
(rangée puis x pour le chiffre ; ligne puis x pour la glose). Score = LCS(caractères décodés, caractères de la glose) / nb de caractères décodés.
Contrôles : 200 permutations des valeurs entre codes de la table, graine 1607. Validé si score >= 0,85 ET score - max(contrôles) >= 0,30
ET >= 300 caractères décodés ; sinon échec (non concluant si < 300 caractères décodés)."""
import sys, csv, re, random, unicodedata
tab = {r['jeton']: r['valeur'] for r in csv.DictReader(open(sys.argv[1]), delimiter='\t')}
SEP = {'|', ',', '-', '=', 'eq'}
def nt(t):
    t = {'6': 'sixloop'}.get(t, t)
    m = re.match(r'^\[([^/\]]+)/', t)
    return m.group(1) if m else t
C = sorted(csv.DictReader(open(sys.argv[2]), delimiter='\t'), key=lambda r: (int(r['rangee']), float(r['x_centre'])))
toks = [nt(r['jeton']) for r in C if not r['jeton'].startswith('«') and r['jeton'] not in SEP and r['jeton'] != '?']
def nw(w):
    if w.startswith('x:') or w == '?': return ''
    w = w.replace('(?)', '').replace('[', '').replace(']', '')
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if c.isalpha() and ord(c) < 128)
    return w.replace('j', 'i').replace('v', 'u')
G = sorted((r for r in csv.DictReader(open(sys.argv[3]), delimiter='\t') if r['type'] == 'glose'), key=lambda r: (int(r['ligne']), float(r['x_debut'])))
gl = ''.join(nw(r['mot']) for r in G)
def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for ca in a:
        cur = [0]
        for j, cb in enumerate(b): cur.append(prev[j] + 1 if ca == cb else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]
def score(t):
    dec = ''.join(t.get(x, '') for x in toks)
    return lcs(dec, gl) / max(len(dec), 1), len(dec), dec
s, n, dec = score(tab)
rnd = random.Random(1607); keys = list(tab); vals = [tab[k] for k in keys]; ctl = []
for i in range(200):
    rnd.shuffle(vals); ctl.append(score(dict(zip(keys, vals)))[0])
m = max(ctl); ok = n >= 300 and s >= 0.85 and s - m >= 0.30
print(f'jetons={len(toks)} caracteres_decodes={n} caracteres_glose={len(gl)}')
print(f'score={s:.4f} max_controles={m:.4f} ecart={s-m:.4f}')
print('VERDICT:', 'NON CONCLUANT' if n < 300 else ('VALIDE' if ok else 'ECHEC'))
print('DECODE:', dec); print('GLOSE :', gl)
