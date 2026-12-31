"""Recounts the two rule tests of README.md. Exit code 1 if one differs.

    python replay.py
"""
import csv, importlib.util, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rows(path):
    with open(path, encoding="utf-8") as h:
        return list(csv.DictReader(h, delimiter="\t"))


xin, gemi = load("xin", HERE / "rule_xingemi.py"), load("gemi", HERE.parent / "rule.py")
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


n = rows(HERE / "pairs_xingemi.tsv")
known = {c for r in rows(HERE.parent / "xingemi_007" / "pairs_007.tsv") for c in r["character"]}
new = [r for r in n if r["character"] not in known]
good = lambda f, rs: sum(f(r["public_number"]) == r["group"] for r in rs if r["public_number"] != "-")
check("新革密, pairs with a character not in 0049-007", len(new), 197)
check("新革密, whole groups given by the rule", good(xin.encode, new), 172)
check("新革密, all pairs", (good(xin.encode, n), len(n)), (187, 214))
g = rows(HERE / "pairs_040.tsv")
check("革密 on 0048-040, whole groups given by the rule of #5423", (good(gemi.encode, g), len(g)), (149, 158))
sys.exit(bool(failed))
