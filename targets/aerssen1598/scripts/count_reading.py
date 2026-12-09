"""Compte les mots des passages chiffrés ⟦…⟧ d'un fichier de lecture : sûr / {probable} / [restitué] / ‹irrésolu›."""
import re, sys
t = open(sys.argv[1]).read().split("## Notes")[0]
spans = re.findall(r"⟦(.*?)⟧", t)
c = {"sur":0,"prob":0,"rest":0,"irr":0}; chars = 0
for s in spans:
    chars += len(re.sub(r"[\s{}\[\]‹›,]", "", s))
    for w in re.findall(r"\{[^}]*\}\S*|\[[^\]]*\]|‹[^›]*›\S*|\S+", s):
        if w.startswith("{"): c["prob"] += 1
        elif w.startswith("["): c["rest"] += 1
        elif w.startswith("‹"): c["irr"] += 1
        else: c["sur"] += 1
n = sum(c.values())
print(sys.argv[1], f"{len(spans)} passages, ~{chars} car., {n} mots : sûrs {c['sur']} ({c['sur']/n:.1%}), probables {c['prob']}, restitués {c['rest']}, irrésolus {c['irr']} ; sûrs+probables {(c['sur']+c['prob'])/n:.1%}")
