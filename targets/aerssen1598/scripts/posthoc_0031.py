"""POST HOC (après la mesure unique, hors critère) : par label, accords/désaccords sur 0031, avec ſ→s et gloses d'un seul mot seulement.
Ne modifie pas le résultat de la mesure. Sert à déclasser (sûr → probable) les valeurs contredites en 1598."""
import csv, re, unicodedata, collections, sys
sys.argv = ['x','mesure/KEY-aerssen1601-gelee.tsv','mesure/HYPOTHESES-H11.tsv','mesure/ALIAS-gele.tsv','mesure/PAIRES-0031.tsv']
exec(open('mesure/mesure_0031.py').read().split('S = score(full)')[0])
st = collections.defaultdict(lambda: [0, 0, []])
for r in csv.reader(open('mesure/PAIRES-0031.tsv'), delimiter='\t'):
    if not r or r[0].startswith('#') or len(r) < 2: continue
    t, g = r[0].strip().rstrip('?'), r[1].strip().replace('ſ', 's').rstrip('?')
    if t in ('', '??') or g in ('', '-') or ' ' in g: continue
    T = alias.get(t, t); G = norm(g); l = lab(T, full) or T
    if ok(T, G, full): st[l][0] += 1
    else: st[l][1] += 1; st[l][2].append(g)
w = open('mesure/POSTHOC-0031-labels.tsv', 'w'); w.write('label\taccords\tdesaccords\tgloses_desaccord\tvaleurs_cle\n')
for l, (a, d, gs) in sorted(st.items(), key=lambda x: -x[1][1]):
    w.write(f"{l}\t{a}\t{d}\t{','.join(gs)}\t{'/'.join(sorted(full.get(l, [])))}\n")
w.close()
tot_a = sum(v[0] for v in st.values()); tot_d = sum(v[1] for v in st.values())
print(f"gloses d'un mot, ſ→s : {tot_a}/{tot_a+tot_d} = {tot_a/(tot_a+tot_d):.3f} (post hoc, indicatif)")
print("labels contredits sans aucun accord :", sorted(l for l, v in st.items() if v[1] and not v[0]))
print("labels mixtes :", sorted((l, v[0], v[1]) for l, v in st.items() if v[1] and v[0]))
