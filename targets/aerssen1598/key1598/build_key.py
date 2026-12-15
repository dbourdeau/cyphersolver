"""Construit la clé 1598 (gelée ensuite) à partir des paires d'entraînement segmentées.
usage : python3 -I build_key.py ALIAS-1598.tsv ../ref/aerssen1601/key.tsv train/*.tsv > /dev/null ; écrit KEY-1598.tsv
Règles : label = alias(jeton sans '?') ; valeur = morceau normalisé (minuscules, accents ôtés, ſ→s, j→i, v→u, y→i, lettres seules) ;
morceaux '?', '-', vides ignorés ; la valeur retenue = la plus fréquente (égalité : ordre alphabétique) ; alternatives = autres valeurs ≥ 2 attestations.
Labels absents de l'entraînement : repli = première valeur de la clé aerssen1601 publiée (marqués 'repli1601')."""
import sys, csv, re, unicodedata, collections
af, kf, files = sys.argv[1], sys.argv[2], sys.argv[3:]
alias = {r[0]: r[1] for r in csv.reader(open(af), delimiter="\t") if r and not r[0].startswith("#")}
def norm(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ſ", "s"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", s.replace("j", "i").replace("v", "u").replace("y", "i"))
def lab(t): t = t.strip().rstrip("?"); return alias.get(t, t)
cnt = collections.defaultdict(collections.Counter)
for f in files:
    for r in csv.reader(open(f), delimiter="\t"):
        if not r or r[0].startswith("#") or len(r) < 6: continue
        for seg in r[5].split("|"):
            if "=" not in seg: continue
            t, v = seg.split("=", 1)
            v = v.strip()
            if v in ("", "?", "-") or "?" in v: continue
            nv = norm(v)
            if nv: cnt[lab(t)][nv] += 1
out = open("KEY-1598.tsv", "w"); out.write("#label\tvaleur\talternatives(>=2)\tattestations\tsource\n")
for l in sorted(cnt):
    c = cnt[l]; top = sorted(c.items(), key=lambda x: (-x[1], x[0]))
    alts = [v for v, n in top[1:] if n >= 2]
    out.write(f"{l}\t{top[0][0]}\t{'/'.join(alts)}\t{' '.join(f'{v}:{n}' for v, n in top)}\tentrainement1598\n")
seen = set(cnt)
for r in csv.reader(open(kf), delimiter="\t"):
    if not r or r[0].startswith("#") or r[0] in seen: continue
    v = norm(r[1].split("/")[0])
    if v: out.write(f"{r[0]}\t{v}\t\t-\trepli1601\n")
out.close()
print(len(cnt), "labels entraînés ;", sum(sum(c.values()) for c in cnt.values()), "attestations")
