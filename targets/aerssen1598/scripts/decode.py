"""Classe chaque jeton de transcription/passages.tsv selon la source de sa valeur.
K = valeur (ou une alternative) de la clé publiée targets/aerssen1601/key.tsv (Feyseel Nur / cyphersolver, gelée, sha256 dans HANDOFF)
S = valeur du feuillet 1598 (inv. 2016 scan 31) relevée dans targets/aerssen1601/CONVENTIONS.md
I = nom propre ou code-mot déduit du contexte (non attesté)
H = valeur nouvelle ou en conflit avec la clé (hypothèse, non validée)
U = irrésolu
usage : python3 -I scripts/decode.py  (depuis le dossier)"""
import csv, collections, os, sys, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def norm(v):
    v = v.lower().replace("j", "i").replace("v", "u").replace("y", "i").replace("'", "").strip()
    return v
key = {}
for r in csv.reader(open(os.path.join(D, "ref/aerssen1601/key.tsv")), delimiter="\t"):
    if not r or r[0].startswith("#"): continue
    key[r[0]] = {norm(x) for x in r[1].split("/")}
SLIP = {"28^":"de","29^":"de","38^":"fo","12":"n","21":"z","3":"a","7":"e","24":"e","inf":"e","38":"te","20":"r","18":"t","p":"ro",
 "17":"u","27":"u","40":"ue/ve","eps^":"quat","c":"re","52":"vi","10^":"g","eta^":"mi","6":"l","19":"s","14":"o","2^":"cu","1^":"pa/ga",
 "m^":"pi","64":"su","94":"lettres","44":"za","f":"me/re","7^":"co","J":"bo","apar":"pa","14^":"ce","eps":"le","109":"Monsieur","26^":"di",
 "26":"i","z":"le","e":"re","5":"i","lam":"mo","9^":"po","10+":"Roy","15":"p","alpha^":"lu","16":"x","36":"se","k":"ri","k^":"pe","h^":"no",
 "8":"la","1":"c","57":"he/che","y^":"me","T^":"ne","h":"qui","4":"b","4^":"bu","32":"va","42":"la Royne d'Angleterre","85":"Breda",
 "95":"ambassadeur","25+":"Mr de Villeroy","50":"ti","51":"ti","30":"fa","28":"sa","9":"em/en","55":"ge","58":"vo","e^":"nu","23":"a","48":"ri","33":"do"}
SLIP = {k: {norm(x) for x in v.split("/")} for k, v in SLIP.items()}
ALIAS = {"dd8":"8","kbar":"k^","lscript":"l","theta^":"9^","d^":"d+","x":"X","K^":"K"}
INFER = {"107'","32+","20^"}
rows = []
for line in open(os.path.join(D, "transcription/passages.tsv")):
    if line.startswith("#") or not line.strip(): continue
    pid, scan, lab, ctx, toks = line.rstrip("\n").split("\t")
    for tok, val in re.findall(r"(\S+?)=(.*?)(?=\s\S+?=|$)", toks):
        k = ALIAS.get(tok, tok)
        nv = norm(val.rstrip("?"))
        if val.startswith("‹"): cat = "U"
        elif tok in INFER: cat = "I"
        elif nv in key.get(k, set()): cat = "K"
        elif nv in SLIP.get(k, set()): cat = "S"
        else: cat = "H"
        rows.append((pid, scan, tok, val, cat))
out = open(os.path.join(D, "transcription/tokens-classes.tsv"), "w")
out.write("passage\tscan\tjeton\tvaleur\tclasse\n")
for r in rows: out.write("\t".join(r) + "\n")
def stats(sel, name):
    c = collections.Counter(r[4] for r in sel); n = len(sel)
    print(f"{name}: {n} jetons | " + " ".join(f"{k} {c[k]} ({c[k]/n:.1%})" for k in "KSIHU"))
stats([r for r in rows if r[0].startswith("S")], "24 sept. 1598 (4557)")
stats([r for r in rows if r[0].startswith("O")], "30 oct. 1598 (4558)")
stats(rows, "ensemble")
print("H :", sorted({(r[2], r[3]) for r in rows if r[4] == "H"}))
print("U :", sorted({(r[2], r[3]) for r in rows if r[4] == "U"}))
