"""Replay of the phase 2 measurement: measures M3 (rule) and M4 (table) on the two telegrams held out.

    python measure_phase2.py                    uses ../rule.py
    python measure_phase2.py --rule my_rule.py  uses another program, which must define
                                                encode(n): public number -> four-digit group (string) or None

Inputs: heldout_pairs.tsv, table_nine.tsv and the public code in targets/sunyatsen (tw.csv, cn.csv).
The pairs are sorted by group, not in the order of the telegrams. The counts are those of the frozen run
(frozen/MESURE-PHASE2.txt); the 200 shuffles start from another order, so the controls can differ slightly.
"""
import argparse, collections, csv, importlib.util, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
PUBLIC = HERE.parents[1] / "sunyatsen"
# variants fixed in the criterion before the measurement; the last character stands for the class
CLASSES = ["实実實", "师師", "断斷", "对対對", "関关關", "稟禀", "馮溤", "閆閻", "国國", "会會", "来來", "与與", "将將",
           "応應", "点點", "尽盡", "号號", "当當", "于於", "並并竝", "為爲", "办辦", "台臺", "余餘", "強强", "旧舊", "边邊",
           "数數", "体體", "听聽", "処處处"]
CLASS_OF = {k[-1]: k for k in CLASSES}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def public_numbers():
    numbers = collections.defaultdict(set)
    for name in ("tw.csv", "cn.csv"):
        with open(PUBLIC / name, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                numbers[r["character"]].add(r["code"])
    return numbers


def load_rule(path):
    spec = importlib.util.spec_from_file_location("rule_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.encode


def measure(rule_path=HERE.parent / "rule.py"):
    encode, numbers = load_rule(rule_path), public_numbers()
    codes = lambda c: set().union(*(numbers.get(x, set()) for x in CLASS_OF.get(c, c)))
    groups = lambda c: {encode(n) for n in codes(c)} - {None}
    table = collections.defaultdict(dict)
    for r in rows(HERE / "table_nine.tsv"):
        table[r["group"]][r["character"]] = int(r["occurrences"])
    best = {g: next(iter(v)) for g, v in table.items()}          # majority character first in the file
    seen = {c for v in table.values() for c in v}
    held = [(r["telegram"], r["group"], r["character"]) for r in rows(HERE / "heldout_pairs.tsv")]
    rng, out = random.Random(3012), {}

    def score(pairs, ok):
        hits = sum(ok(g, c) for g, c in pairs)
        controls = []
        for _ in range(200):
            shuffled = [c for _, c in pairs]
            rng.shuffle(shuffled)
            controls.append(sum(ok(g, c) for (g, _), c in zip(pairs, shuffled)) / len(pairs))
        return hits, len(pairs), max(controls)

    by_rule, by_table = lambda g, c: g in groups(c), lambda g, c: best[g] == c
    known = [t for t in held if codes(t[2])]
    out["M3"] = score([t[1:] for t in known], by_rule)
    out["M4"] = score([t[1:] for t in held if t[1] in best], by_table)
    out["per telegram"] = {t: (sum(by_rule(g, c) for u, g, c in known if u == t), sum(u == t for u, _, _ in known))
                           for t in sorted({t[0] for t in known})}
    unseen = [t for t in known if t[2] not in seen]
    out["unseen"] = score([t[1:] for t in unseen], by_rule)      # computed after the measurement, no threshold
    pairs = {t[1:] for t in unseen}
    out["unseen distinct"] = (sum(by_rule(*p) for p in pairs), len(pairs))
    out["misses"] = [(t, c, g, "/".join(sorted(groups(c)))) for t, g, c in known if not by_rule(g, c)]
    out["excluded"] = sorted({c for _, _, c in held if not codes(c)})
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rule", default=HERE.parent / "rule.py")
    r = measure(ap.parse_args().rule)
    for key, what in (("M3", "rule, whole groups"), ("M4", "table of the nine")):
        h, n, w = r[key]
        print(f"{key} {what}: {h}/{n} = {h / n:.3f}; best of 200 shuffles {w:.3f}; "
              f"{'PASS' if h / n >= .85 and h / n >= w + .30 else 'FAIL'} (0.85, and best control + 0.30)")
    for t, (h, n) in r["per telegram"].items():
        print(f"   {t}: {h}/{n}")
    h, n, w = r["unseen"]
    print(f"characters absent from the table of the nine: {h}/{n} = {h / n:.3f}, best of 200 shuffles {w:.3f}; "
          "distinct pairs %d/%d" % r["unseen distinct"])
    for t, c, g, e in r["misses"]:
        print(f"   miss {t} {c}: read {g}, rule {e}")
    print("not in the public tables, excluded:", " ".join(r["excluded"]))
