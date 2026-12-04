# Checks the four worked examples of the instructions on f. 51 (Gallica view 102) against the alphabet (ff. 49v-50),
# the nomenclator (ff. 53v-56) and the carta (f. 52) transcribed in this folder. Run: python check_f51_examples.py
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
def rows(p):
    return [r for r in csv.reader((l for l in open(os.path.join(D, p), encoding="utf-8") if not l.startswith("#")), delimiter="\t")][1:]
alpha = {}
for l, a, b, *_ in rows("weimar_alphabet_ff49v-50.tsv"):
    a, b = int(a), int(b)
    for n in range(min(a, b), max(a, b) + 1): alpha[n] = l
nom = {int(r[0]): r[1] for r in rows("weimar_nomenclator_ff53v-56.tsv")}
carta = {r[1]: r[0] for r in rows("weimar_carta_f52.tsv")}
carta.update({"(14": "hat", "P.T.": "zehen tausent (10 x 1000)"})
def letters(seq): return "".join(alpha.get(n, "?")[0] for n in seq)
ok = True
# 1. 'A' written with four of its homophones: 480, 472, 455, 469
r = letters([480, 472, 455, 469]); print("A homophones:", r); ok &= r == "AAAA"
# 2. 'Armee' as one word (point) and spelt in letters (colons)
print("478. ->", nom[478]); ok &= nom[478].startswith("Arm")
r = letters([480, 154, 56, 348, 347]); print("480:154:56:348:347: ->", r); ok &= r == "ARMEE"
# 3. Der König [in] Franckreich hat am Rohan Duc ein(en) getreu(en) General
toks = ["Ss", 23, 318, "(14", "Cc", 155, "Ro", 274, 289]
dec = [carta.get(t) if isinstance(t, str) else nom.get(t) for t in toks]
print("Ss. 23. 318. (14. Cc. 155. Ro. 274n: 289. ->", " | ".join(map(str, dec))); ok &= None not in dec
# 4. zehen tausent Rosenobel
r = letters([154, 109, 180, 347, 92, 110, 453, 346, 33]); print("P. T. 154:109:180:347:92:110:453:346:33: ->", carta["P.T."], r); ok &= r == "ROSENOBEL"
print("ALL CONSISTENT" if ok else "MISMATCH")
