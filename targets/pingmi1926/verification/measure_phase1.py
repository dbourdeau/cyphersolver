"""Replay of the failed phase 1 measurement (frozen/CRITERE.md): M1 and M2, one telegram pair (0568-014).

    python measure_phase1.py

M1: phase1_pairs.tsv, levels A and B, whole groups against ../rule.py. Same order as the frozen run, same controls.
M2: share of the complete groups of 0566-005 whose rule character is in phase1_vocabulary.txt (480 characters).
"""
import csv, random
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("measure_phase2", HERE / "measure_phase2.py")
p2 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(p2)
_s = importlib.util.spec_from_file_location("rule", HERE.parent / "rule.py")
rule = importlib.util.module_from_spec(_s)
_s.loader.exec_module(rule)


def measure():
    numbers, char = p2.public_numbers(), {}
    for name in ("tw.csv", "cn.csv"):
        with open(p2.PUBLIC / name, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                char.setdefault(r["code"], r["character"])
    pairs = [(r["group"], r["character"]) for r in p2.rows(HERE / "phase1_pairs.tsv")
             if r["level"] in "AB" and numbers.get(r["character"])]
    rng = random.Random(3012)
    hits = lambda q: sum(any(rule.encode(n) == g for n in numbers[c]) for g, c in q)

    def shuffles():
        for _ in range(200):
            x = [c for _, c in pairs]
            rng.shuffle(x)
            yield [(g, c) for (g, _), c in zip(pairs, x)]

    m1 = hits(pairs), len(pairs), max(hits(q) / len(pairs) for q in shuffles())
    for _ in shuffles():                       # the frozen run drew 200 more shuffles here, for a complement
        pass
    vocabulary = set((HERE / "phase1_vocabulary.txt").read_text(encoding="utf-8").replace("\n", ""))
    groups = [r["group"] for r in p2.rows(HERE.parent / "0566-005_groups.tsv")
              for _ in range(int(r["occurrences"])) if "?" not in r["group"]]
    parts = ("123456789", "123456789", rule.THIRD, rule.FOURTH)

    def share(k):
        n = 0
        for g in groups:
            if g[0] in k[0] and g[1] in k[1]:
                v = (k[0].index(g[0]) * 9 + k[1].index(g[1])) * 100 + k[2].index(g[2]) * 10 + k[3].index(g[3]) + 1
                n += char.get(f"{v:04d}") in vocabulary
        return n

    controls = []
    for _ in range(200):
        k = []
        for s in parts:
            x = list(s)
            rng.shuffle(x)
            k.append("".join(x))
        controls.append(share(k) / len(groups))
    return {"M1": m1, "M2": (share(parts), len(groups), max(controls))}


if __name__ == "__main__":
    for key, (h, n, w) in measure().items():
        bar = .85 if key == "M1" else .50
        print(f"{key}: {h}/{n} = {h / n:.3f}; best control {w:.3f}; "
              f"{'PASS' if h / n >= bar and h / n >= w + .30 else 'FAIL'} ({bar:.2f}, and best control + 0.30)")
