# Applies RULE-670.md to two blind copies. Usage: python3 -I -B compare670.py LIRE159G.py COPY_A COPY_B
import sys, importlib.util
sp = importlib.util.spec_from_file_location("lire159g", sys.argv[1]); L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
F = "ikm smi ihrkm ihrokm irkm irokm ihrkhm ihrokhm irkhm irokhm samaiesteimp samimp".split()
x, y = L.lire(sys.argv[2]), L.lire(sys.argv[3]); yes, no, apart = [], [], []
for p in sorted(set(x) | set(y)):
    for a, b in L.aligner(x.get(p, []), y.get(p, [])):
        if L.commun(a, b) != "670": continue
        g, h = L.norm(a[1]), L.norm(b[1])
        if not g or g != h: apart.append((p, a[1], b[1])); continue
        (yes if any(g.startswith(f) for f in F) else no).append((p, a[1], b[1]))
print("670: agree", len(yes), "contradict", len(no), "not read alike", len(apart))
for n, v in (("agree", yes), ("contradict", no), ("not read alike", apart)):
    for q in v: print(" ", n, *q)

