"""REPLAY (packager) of key_post.py, output to replay/. Original docstring: Post hoc, non mesuré : même méthode sur L1-L16 (apres la mesure)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_lib as a
L = a.load_lines(range(1, 17))
sc, sd, m = a.best_fit(L, 0.2, 2.0, range(1, 31), 25)
lex = m.lexicon(1)
os.makedirs(os.path.join(a.ROOT, "replay"), exist_ok=True)
with open(os.path.join(a.ROOT, "replay", "KEY-PARTIELLE.tsv"), "w", encoding="utf-8") as f:   # replay of key_post.py
    f.write("# post hoc, non mesuré : même méthode (alpha 0.2, beta 2, 30 graines, meilleure graine %d) sur L1-L16 ; segments déduits de l'alignement, pas de paires par nombre ; clé partielle, non validée\n" % sd)
    f.write("nombre\tsegment\teffectif_appui\toccurrences\tsecond_segment\tmarque\n")
    for n in sorted(lex):
        s, k, sup, s2 = lex[n]
        marks = []
        if sup == 1: marks.append("fragile(1 occurrence)")
        if s2: marks.append("ambigu(2e segment: %s)" % s2)
        if k < sup and not s2: marks.append("?")
        if not marks: marks.append("stable")
        f.write("%d\t%s\t%d\t%d\t%s\t%s\n" % (n, s, k, sup, s2, ";".join(marks)))
print(len(lex), sum(1 for n in lex if lex[n][2] >= 2), sum(1 for n in lex if lex[n][2] >= 2 and not lex[n][3]))
