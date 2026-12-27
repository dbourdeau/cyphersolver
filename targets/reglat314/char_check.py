"""Character list on Reg. lat. 314 f. 117r against the 'puer natus' words of the collective lunar in
L. S. Chardonnens, Anglo-Saxon Prognostics (thesis, Leiden 2006), texts 9.1/1 (Cotton Tiberius A.iii) and 9.1/3 (Sloane 475).

LEAF holds the letters exactly as committed in 052063bacf8, before this parallel was known. A moon counts as a hit when
its letters start like a word of that moon in the edition and occur in it in order. The control shuffles the moons.
    python char_check.py
"""
import random

LEAF = {1: "iu", 3: "anmi", 4: "fr", 5: "ifms", 6: "adcs", 7: "prd", 8: "ignt", 10: "ngl", 11: "amb", 12: "bnama",
        13: "ncs", 14: "mrct", 15: "pridi", 16: "spt", 17: "eri", 18: "iuc", 19: "fd", 20: "agrcl", 21: "iuci",
        22: "mnd", 23: "pplr", 24: "pqns", 25: "cptl", 26: "mmnti", 27: "prd", 28: "crdns", 29: "erdt", 30: "flc"}
ED = {1: "inlustris astutus sapiens litteratus", 2: "felix optimus", 3: "animosus cupidus", 4: "laboriosus fornicator",
      5: "moritur infans difficile euadet uix inutilis", 6: "audax magnus astutus fortunatus",
      7: "prudens memoriosus strenuus doctus litteratus uerax amabilis amicabilis", 8: "ignotus strenuus multum",
      9: "gratiosus granosus astutus strenuus serenus", 10: "neglegens laboriosus",
      11: "feruidus amicabilis calidus animosus", 12: "bonus amabilis", 13: "animosus uiciosus audax rapax superbus",
      14: "mercator audax superbus", 15: "periculosus astutus hospitalis benignus", 16: "hospitalis efficax stabilis",
      17: "periculosus amicabilis astutus sapiens litteratus audax uerax", 18: "inuictus inquietus superbus",
      19: "benignus fidelis astutus sapiens", 20: "agricola agricolaris astutus benignus litteratus iudex",
      21: "laboriosus tractator misericors litteratus doctus", 22: "medicus mendicus", 23: "popularis", 24: "pugnans",
      25: "cupidus", 26: "momentosus", 27: "prudens", 28: "laboriosus credulus", 29: "eruditus eminens",
      30: "felicissimus benignus"}


def fits(tok, w):
    if tok[0] != w[0]:
        return False
    it = iter(w)
    return all(c in it for c in tok)


def hits(perm):
    return sum(any(fits(t, w) for w in ED[perm[m]].split()) for m, t in LEAF.items())


same = {m: m for m in ED}
print("strict hits, true order:", hits(same), "of", len(LEAF),
      [m for m, t in LEAF.items() if any(fits(t, w) for w in ED[m].split())])
rng = random.Random(1); T = 100000; best = n = 0; tot = 0
for _ in range(T):
    v = list(ED); rng.shuffle(v); h = hits(dict(zip(ED, v))); best = max(best, h); n += h >= hits(same); tot += h
print(f"shuffled moons: mean {tot/T:.1f}, best {best} in {T:,}; at or above the true order: {n}")
