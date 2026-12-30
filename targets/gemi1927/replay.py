"""Recounts the figures of NOTES.md that can be recounted from this folder. Exit code 1 if one differs.

    python replay.py
"""
import csv, hashlib, importlib.util, json, random, re, statistics, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PUBLIC = HERE.parent / "sunyatsen"
FROZEN = HERE / "verification" / "frozen"
spec = importlib.util.spec_from_file_location("rule", HERE / "rule.py")
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)
failed = 0


def check(what, got, want):
    global failed
    failed += got != want
    print("ok  " if got == want else "DIFF", what, got if got == want else f"{got}, expected {want}")


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


number, chars = {}, {}            # character -> public number (tw, then cn); number -> its characters in both tables
for name in ("tw.csv", "cn.csv"):
    with open(PUBLIC / name, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            codes = re.findall(r"\d{4}", r["code"])
            number.setdefault(r["character"], codes[0])
            if r["code"].strip().isdigit():
                chars.setdefault(r["code"].strip(), set()).add(r["character"])

check("the rule is one to one from 1 to 8100", len({rule.encode(n) for n in range(1, 8101)}), 8100)
check("decode undoes encode", all(rule.decode(rule.encode(n)) == f"{n:04d}" for n in range(1, 8101)), True)
key = rows(HERE / "key.tsv")
check("key.tsv says what rule.py says", all(
    rule.encode(int(r["public_from"]))[:2] == r["leading_two_digits"] for r in key), True)

# --- the telegram the rule was learned on
P = rows(HERE / "pairs_learning_062.tsv")
prefix = [r for r in P if r["part"] == "address"]
body = [r for r in P if r["part"] != "address"]
known = [r for r in body if r["character"] in number]
hit = lambda r: rule.encode(number[r["character"]]) == r["group"]
low = lambda r: int(number[r["character"]]) <= 900
check("062, address: groups that are the public number", (sum(number.get(r["character"]) == r["group"] for r in prefix), len(prefix)), (9, 13))
check("062, places, rule on its own learning material", (sum(int(r["places"]) for r in known if hit(r)), sum(int(r["places"]) for r in known)), (394, 492))
one = {(r["group"], r["character"]): r for r in known}.values()
check("062, different pairs", (sum(map(hit, one)), len(one)), (212, 309))
check("062, different pairs, p < 9", (sum(hit(r) for r in one if low(r)), sum(map(low, one))), (60, 86))
late = [r for r in known if r["part"] == "pages 5-7"]
high = [r for r in late if not low(r)]
check("missed test: digits 1 and 2, pages 5-7", (sum(rule.encode(number[r["character"]])[:2] == r["group"][:2] for r in high), len(high)), (81, 114))
seen = {("1718", "声"), ("8749", "明"), ("3035", "分")}      # shown beforehand, left out by the criterion
rest = [r for r in late if (r["group"], r["character"]) not in seen]
check("missed test: digits 3 and 4, pages 5-7", (sum(rule.encode(number[r["character"]])[2:] == r["group"][2:] for r in rest), len(rest)), (113, 155))

# --- the brush characters of 061 and 003
forms = {}
for r in rows(FROZEN / "VARIANTES.tsv"):
    a, b = r["forme_a"], r["forme_b"]
    forms.setdefault(a, {a}).add(b)
    forms.setdefault(b, {b}).add(a)
learned = {r["character"] for r in P}
for doc, unseen, low_hits, split in (("061", (39, 46), (14, 17), (2, 10, 2)), ("003", (53, 59), (19, 21), (3, 2, 7))):
    out = json.loads((FROZEN / f"SORTIE-{doc}-filtre.json").read_text(encoding="utf-8").split("\n", 1)[1])["officiel"]
    L = [r for r in rows(HERE / f"pairs_{doc}.tsv") for _ in range(int(r["places"]))]
    read = [forms.get(r["character"], {r["character"]}) for r in L]
    given = [chars.get(rule.decode(r["group"]), set()) for r in L]
    ok = [bool(a & b) for a, b in zip(read, given)]
    check(f"{doc}, brush character = character of the rule", (sum(ok), len(L)), (out["E"], out["n"]))
    check(f"{doc}, without the table of variants", sum(r["character"] in g for r, g in zip(L, given)), out["E_sans_table_de_variantes"])
    x = [o for r, o in zip(L, ok) if r["character"] not in learned]
    check(f"{doc}, characters never met in 062 (counted afterwards)", (sum(x), len(x)), unseen)
    x = [o for r, o in zip(L, ok) if r["group"][1] == "0"]
    check(f"{doc}, groups with second digit 0, p < 9 (counted afterwards)", (sum(x), len(x)), low_hits)
    kinds = [0, 0, 0]
    for r, o in zip(L, ok):
        if not o:
            n = number.get(r["character"])
            own = rule.encode(n) if n else None
            near = own is not None and sum(x != y for x, y in zip(own, r["group"])) == 1
            kinds[0 if n == r["group"] else 1 if near else 2] += 1
    check(f"{doc}, misses: public number, one digit away, other (counted afterwards)", tuple(kinds), split)
    rnd = random.Random(int(hashlib.sha256(f"gemi1927-replay-{doc}".encode()).hexdigest(), 16))
    W = []
    for _ in range(1000):
        s = given[:]
        rnd.shuffle(s)
        W.append(sum(bool(a & b) for a, b in zip(read, s)))
    check(f"{doc}, shuffles that do as well", sum(w >= sum(ok) for w in W), 0)
    print(f"     {doc}, 1000 fresh shuffles: mean {statistics.fmean(W):.3f}, best {max(W)} (frozen run: {out['melanges_moyenne']}, {out['melanges_max']})")

print("replay:", "FAILED" if failed else "all figures found again")
sys.exit(1 if failed else 0)
