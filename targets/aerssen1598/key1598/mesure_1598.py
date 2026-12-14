"""Mesure unique clé 1598. usage : python3 -I mesure_1598.py KEY ALIAS PASSAGES.tsv [PASSAGES2 ...]
Paires = (jeton, morceau d'époque) de la colonne segmentation (6e) ; morceaux '?', '-', vides ou contenant '?' exclus.
Normalisation : minuscules, accents ôtés, ſ→s, j→i, v→u, y→i, non a-z ôtés.
Label : alias(jeton sans '?') ; repli : sans tic ('), puis '_'→'^', puis '^'→'_', puis sans barre. Label absent de la clé = échec.
Accord : morceau égal à la valeur ou à une alternative ; ou inclusion mutuelle si les deux font ≥ 4 caractères ;\n  ou, si les deux font ≥ 6 caractères, sous-chaîne commune ≥ 5 (titres abrégés : Monsr/Mr de Villeroy).
S = accords / paires. Témoins : 200 permutations (graine 1598) des ensembles {valeur+alternatives} entre labels de la clé.
PASS si paires ≥ 60 ET S ≥ 0,85 ET S ≥ max(témoins) + 0,30."""
import sys, csv, re, unicodedata, random
kf, af, files = sys.argv[1], sys.argv[2], sys.argv[3:]
def norm(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ſ", "s"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", s.replace("j", "i").replace("v", "u").replace("y", "i"))
alias = {r[0]: r[1] for r in csv.reader(open(af), delimiter="\t") if r and not r[0].startswith("#")}
key = {}
for r in csv.reader(open(kf), delimiter="\t"):
    if not r or r[0].startswith("#"): continue
    key[r[0]] = [norm(r[1])] + [norm(a) for a in r[2].split("/") if a.strip()]
def lab(t):
    t = t.strip().rstrip("?"); t = alias.get(t, t)
    b = t.replace("'", "")
    for c in (t, b, b.replace("_", "^"), b.replace("^", "_"), b.replace("^", "").replace("_", "")):
        if c in key: return c
    return None
pairs = []
for f in files:
    for r in csv.reader(open(f), delimiter="\t"):
        if not r or r[0].startswith("#") or len(r) < 6: continue
        for seg in r[5].split("|"):
            if "=" not in seg: continue
            t, v = seg.split("=", 1); v = v.strip()
            if v in ("", "?", "-") or "?" in v: continue
            nv = norm(v)
            if nv: pairs.append((lab(t), nv, t.strip()))
def lcs(a, b):
    best = 0
    for i in range(len(a)):
        for j in range(i + best + 1, len(a) + 1):
            if a[i:j] in b: best = j - i
            else: break
    return best
def ok(vals, g):
    for v in vals:
        if not v: continue
        if g == v or (len(g) >= 4 and len(v) >= 4 and (g in v or v in g)): return True
        if len(g) >= 6 and len(v) >= 6 and lcs(g, v) >= 5: return True  # noms/titres abrégés (Monsr, Mr, Mal)
    return False
def score(k):
    return sum(1 for l, g, _ in pairs if l is not None and ok(k[l], g)) / len(pairs)
S = score(key)
labs = sorted(key); sets = [key[l] for l in labs]; rng = random.Random(1598); W = []
for _ in range(200):
    p = sets[:]; rng.shuffle(p); W.append(score(dict(zip(labs, p))))
mx = max(W); n = len(pairs)
print(f"paires={n} S={S:.3f} max_temoins={mx:.3f} moy_temoins={sum(W)/len(W):.3f} sans_label={sum(1 for l,_,_ in pairs if l is None)}")
print("PASS" if n >= 60 and S >= 0.85 and S >= mx + 0.30 else "ECHEC")
if "-v" in __import__("os").environ.get("MESURE_V", ""):
    for l, g, t in pairs:
        if l is None or not ok(key[l], g): print("X", t, l, key.get(l), g)
