"""Mesure PREREG aerssen1598 sur la vue 0031 (inv. 2016). Écrit AVANT d'ouvrir la vue.
usage : python3 -I mesure/mesure_0031.py mesure/KEY-aerssen1601-gelee.tsv mesure/HYPOTHESES-H11.tsv mesure/ALIAS-gele.tsv <paires.tsv>
paires.tsv : une ligne par paire « jeton<TAB>glose d'époque » (en-tête commençant par #). Jeton en notation CONVENTIONS (^ + ' _),
suffixe ? toléré (retiré). Paires dont la glose est vide, '-' ou '?' , ou dont le jeton est '??', sont exclues (comptées à part).
Règle : valeurs = clé gelée ∪ hypothèses ; label = alias(jeton) ; si le label avec tic (') est absent, essai sans tic ; si absent avec
« _ », essai avec « ^ » (barre sous/au-dessus : convention 1601). Jeton sans valeur = échec.
Normalisation : minuscules, accents retirés, j→i, v→u, y→i, apostrophes/espaces/ponctuation retirés.
Accord : glose normalisée == une alternative normalisée ; ou, si les deux font ≥ 4 caractères, l'une contient l'autre (noms : « le Roy » / « Roy »).
S = accords / paires retenues. Témoins : 200 permutations des ensembles de valeurs entre labels (clé ∪ hypothèses), graine 1598.
PASS si paires ≥ 60 ET S ≥ 0,85 ET S ≥ max(témoins) + 0,30 ; NON CONCLUANT si paires < 60 ; sinon ÉCHEC.
Sorties secondaires (descriptives, hors critère) : S clé seule (sans hypothèses) ; sort de chaque hypothèse (attestée / contredite / absente)."""
import sys, csv, random, unicodedata, re
kf, hf, af, pf = sys.argv[1:5]
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("j", "i").replace("v", "u").replace("y", "i")
    return re.sub(r"[^a-z]", "", s)
def load(f):
    d = {}
    for r in csv.reader(open(f), delimiter="\t"):
        if not r or r[0].startswith("#"): continue
        d.setdefault(r[0], set()).update(norm(x) for x in r[1].split("/") if norm(x))
    return d
key, hyp = load(kf), load(hf)
alias = {r[0]: r[1] for r in csv.reader(open(af), delimiter="\t") if r and not r[0].startswith("#")}
full = {k: set(v) for k, v in key.items()}
for k, v in hyp.items(): full.setdefault(k, set()).update(v)
pairs, excl = [], 0
for r in csv.reader(open(pf), delimiter="\t"):
    if not r or r[0].startswith("#") or len(r) < 2: continue
    t, g = r[0].strip().rstrip("?"), r[1].strip()
    if t in ("", "??") or g in ("", "-", "?"): excl += 1; continue
    pairs.append((alias.get(t, t), norm(g)))
def lab(t, table):
    for c in (t, t.replace("'", ""), t.replace("_", "^"), t.replace("'", "").replace("_", "^")):
        if c in table: return c
    return None
def ok(t, g, table):
    l = lab(t, table)
    if l is None or not g: return False
    for v in table[l]:
        if v == g or (len(v) >= 4 and len(g) >= 4 and (v in g or g in v)): return True
    return False
def score(table): return sum(ok(t, g, table) for t, g in pairs) / len(pairs) if pairs else 0.0
S = score(full)
rng = random.Random(1598); labels = sorted(full); vals = [full[l] for l in labels]; wit = []
for _ in range(200):
    p = vals[:]; rng.shuffle(p); wit.append(score(dict(zip(labels, p))))
mx = max(wit)
n = len(pairs)
verdict = "NON CONCLUANT" if n < 60 else ("PASS" if S >= 0.85 and S >= mx + 0.30 else "ÉCHEC")
print(f"paires retenues {n} (exclues {excl})")
print(f"S = {S:.3f} ; témoins : max {mx:.3f}, moyenne {sum(wit)/len(wit):.3f} ; seuil max+0,30 = {mx+0.30:.3f}")
print(f"VERDICT : {verdict}")
print(f"[secondaire] S clé seule (sans hypothèses) = {score(key):.3f}")
for h, hv in sorted(hyp.items()):
    occ = [(t, g) for t, g in pairs if lab(t, {h: 1}) == h]
    att = sum(1 for t, g in occ if g in hv); res = "absente" if not occ else f"{att}/{len(occ)} accords"
    print(f"[secondaire] hypothèse {h} = {'/'.join(sorted(hv))} : {res} ; gloses vues : {sorted(set(g for _, g in occ))[:8]}")
