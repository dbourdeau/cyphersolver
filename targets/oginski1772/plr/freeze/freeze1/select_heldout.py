# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# select_heldout.py v1.0 5Dec2026 (PREREG_H1 s2): the shuffled walk order of scan sides for the held-out draw.
# Run: python -I -B -X utf8 select_heldout.py OUT_TSV
import random, sys
pool = [f"s{n}{side}" for n in list(range(5, 159)) + list(range(285, 295)) if n not in (60, 285) for side in "LR"]
rng = random.Random(20261205); order = pool[:]; rng.shuffle(order)
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    f.write("# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.\n")
    f.write("# PREREG_H1 v1.0 s2: walk order (seed 20261205). Eligibility judged on thumbnails only.\nrank\tside\n")
    for i, s in enumerate(order, 1): f.write(f"{i}\t{s}\n")
print(len(pool), order[:40])
