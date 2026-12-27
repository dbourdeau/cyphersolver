# usage : decoder.py cle.tsv texte.txt [ajouts.tsv]   nombre par nombre, rien de corrige ; (B)(C)(N)(D) = grade, A non marque
import sys, re, csv
K = {}
for f in [sys.argv[1]] + sys.argv[3:]:
    for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t'):
        if r and r[0].isdigit(): K[r[0]] = (re.sub(r' ?\(.*', '', r[1]), r[2])
for l in open(sys.argv[2], encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('#') or ':' not in l: print(l); continue
    r, t = l.split(':', 1); o = []
    t = re.sub(r'\[barre:[^\]]*\]', '', t)
    for x in re.findall(r'\{[^}]*\}|[0-9w_?]+', t):
        if x[0] == '{': o.append(x); continue
        q = '?' if '?' in x else ''; n = x.replace('w', '8').replace('?', '')
        v = K.get(n); o.append((v[0] + ('' if v[1] == 'A' else f'({v[1]})') if v else f'[{n}]') + q)
    print(r + ': ' + ' '.join(o))
