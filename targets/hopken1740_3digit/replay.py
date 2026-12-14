"""Replay for hopken1740_3digit (standard library only; run from anywhere: python3 -IB replay.py).

Recomputes from the files in this folder:
  1. the agreement of the two blind readings (transcription_reader1.tsv, transcription_reader2.tsv);
  2. the settled transcription: settlement.tsv applied to reader 2 must give transcription.tsv, and the counts of
     settled groups against reader 1, reader 2 and the bare copy (bare_copy.tsv, images 97-100);
  3. the code list: build_key.py on transcription.tsv with seeds.tsv must give segmentation.tsv, and the counts
     (passage sightings only, seeds not counted) must give key.tsv; the reader-1 and reader-2 builds
     (key_reader1_build.tsv, key_reader2_build.tsv) are rebuilt from the raw readings with seeds_original.tsv;
  4. the bare copy decoded with key.tsv (a second witness of the same text, not a test);
  5. the registered held-out test of 14 Dec 2026 (heldout_2026-12-14/): the frozen file hashes and the result (a miss).
Exit code 1 on any mismatch."""
import csv, difflib, hashlib, re, subprocess, sys, tempfile
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
bad = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        bad.append(what)


def rows(name):
    return list(csv.DictReader(open(D / name, encoding="utf-8"), delimiter="\t"))


def by_side(rs):
    side = defaultdict(list)
    for r in rs:
        side[r["image"].strip()] += r["groups"].split()
    return side


def flat(rs):
    return [g for r in rs for g in r["groups"].split()]


r1, r2, st = rows("transcription_reader1.tsv"), rows("transcription_reader2.tsv"), rows("transcription.tsv")

# 1. reader 1 against reader 2, aligned page side by page side
s1, s2 = by_side(r1), by_side(r2)
tot = agree = diff_rows = 0
for img in sorted(set(s1) | set(s2)):
    sm = difflib.SequenceMatcher(a=s1[img], b=s2[img], autojunk=False)
    agree += sum(b.size for b in sm.get_matching_blocks())
    tot += min(len(s1[img]), len(s2[img]))
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "replace" and i2 - i1 == j2 - j1:
            diff_rows += i2 - i1
print(f"reader 1: {len(flat(r1))} groups; reader 2: {len(flat(r2))} groups")
check((agree, tot, diff_rows) == (621, 683, 62), f"readers agree on {agree} of {tot} aligned groups; {diff_rows} single-group disagreements")

# 2. settlement
g2 = [list(r["groups"].split()) for r in r2]
pos = [(i, j) for i, r in enumerate(g2) for j in range(len(r))]
sett = rows("settlement.tsv")
for s in sett:
    i, j = pos[int(s["k"])]
    assert r2[i]["id"] == s["passage"] and j + 1 == int(s["group_no"]) and g2[i][j] == s["reader2"], s
    g2[i][j] = s["settled"]
check([" ".join(g) for g in g2] == [r["groups"] for r in st], "settlement.tsv applied to reader 2 gives transcription.tsv")
S, R2 = flat(st), flat(r2)
changed = sum(a != b for a, b in zip(S, R2))
m1 = difflib.SequenceMatcher(a=S, b=flat(r1), autojunk=False)
same1 = sum(b.size for b in m1.get_matching_blocks())
bare = []
for r in rows("bare_copy.tsv"):
    bare += [re.sub(r"[^0-9]", "", x) for x in r["groups"].split() if x != "/"]
mb = difflib.SequenceMatcher(a=S, b=bare, autojunk=False)
sameb = sum(b.size for b in mb.get_matching_blocks())
bdiff = [(S[i1], bare[j1]) for op, i1, i2, j1, j2 in mb.get_opcodes() if op != "equal"]
basis = Counter(("reader 2" if s["settled"] == s["reader2"] else "reader 1" if s["settled"] == s["reader1"] else "neither")
                for s in sett if s["reader1"] != s["reader2"])
print(f"settled: {len(S)} groups; changed from reader 2 at {changed}; settled decisions on reader disagreements: {dict(basis)}")
check((len(S), changed, same1) == (717, 4, 624), f"settled = reader 2 at {len(S) - changed} of {len(S)}; = reader 1 at {same1} of {len(flat(r1))}")
check((len(bare), sameb, bdiff) == (717, 715, [("151", "161"), ("512", "612")]),
      f"bare copy {len(bare)} groups, identical to settled at {sameb}; differs at {bdiff}")

# 3. code list
with tempfile.TemporaryDirectory() as t:
    t = Path(t)

    def build(src, seeds, key, seg):
        out = subprocess.run([sys.executable, "-IB", str(D / "build_key.py"), str(D / src), str(t / key), str(t / seg), str(D / seeds)],
                             capture_output=True, text=True, check=True).stdout
        return out.strip()
    print("build (settled):", build("transcription.tsv", "seeds.tsv", "k.tsv", "seg.tsv"))
    check((t / "seg.tsv").read_bytes() == (D / "segmentation.tsv").read_bytes(), "segmentation.tsv rebuilt")
    build("transcription_reader1.tsv", "seeds_original.tsv", "k1.tsv", "s1.tsv")
    build("transcription_reader2.tsv", "seeds_original.tsv", "k2.tsv", "s2.tsv")
    check((t / "k1.tsv").read_bytes() == (D / "key_reader1_build.tsv").read_bytes(), "key_reader1_build.tsv rebuilt")
    check((t / "k2.tsv").read_bytes() == (D / "key_reader2_build.tsv").read_bytes(), "key_reader2_build.tsv rebuilt")
c = defaultdict(Counter)
for r in rows("segmentation.tsv"):
    for gv in r["groups_with_values"].split():
        g, v = gv.split("=", 1)
        c[g][v] += 1
K1 = {r["group"]: r["value"] for r in rows("key_reader1_build.tsv")}
K2 = {r["group"]: r["value"] for r in rows("key_reader2_build.tsv")}
SD = {r["group"]: r["value"] for r in rows("seeds.tsv")}
new = []
for g in sorted(c):
    v, n = c[g].most_common(1)[0]
    seen = sum(c[g].values())
    status = "confirmed" if seen >= 2 and n == seen else ("single" if seen == 1 else "mixed")
    new.append([g, v, str(seen), str(n), status, " ".join(f"{x}:{y}" for x, y in c[g].most_common()[1:]),
                K1.get(g, ""), K2.get(g, ""), "yes" if K1.get(g) == K2.get(g) == v else "no", SD.get(g, "")])
key = rows("key.tsv")
check(new == [list(r.values()) for r in key], "key.tsv recomputed from segmentation.tsv")
st_ = Counter(r["status"] for r in key)
both = sum(r["both_builds_agree"] == "yes" for r in key)
both_conf = sum(r["both_builds_agree"] == "yes" and r["status"] == "confirmed" for r in key)
maj2 = sum(int(r["agree"]) >= 2 for r in key)
r12 = sum(1 for g in K1 if g in K2 and K1[g] == K2[g])
shared = sum(1 for g in K1 if g in K2)
print(f"code list: {len(key)} groups: {st_['confirmed']} confirmed, {st_['mixed']} mixed, {st_['single']} single; "
      f"{maj2} with the same value at least twice; settled value = both reader builds: {both} ({both_conf} of them confirmed); "
      f"reader builds: {shared} shared groups, {r12} with the same value")
check((len(key), st_["confirmed"], st_["mixed"], st_["single"], both, both_conf, shared, r12) == (184, 19, 97, 68, 84, 13, 156, 92),
      "code-list counts as stated in NOTES.md")

# 4. bare copy decoded with key.tsv
val = {r["group"]: (r["value"], r["status"]) for r in key}
has = sum(g in val for g in bare)
conf = sum(g in val and val[g][1] == "confirmed" for g in bare)
print(f"bare copy: {len(bare)} groups, {has} in the code list, {conf} on a confirmed value")
print("  decoded (first 30 groups):", " ".join(val.get(g, ("?",))[0] for g in bare[:30]))
check((has, conf) == (716, 82), "bare-copy coverage as stated (161, the bare reading of settled 151, is not in the list)")

# 5. registered held-out test of 14 Dec 2026
H = D / "heldout_2026-12-14"
for line in open(H / "FREEZE.sha256", encoding="utf-8").read().split("\n") + open(H / "HELDOUT_INPUT.sha256", encoding="utf-8").read().split("\n"):
    p = line.split()
    if len(p) == 2 and (H / p[1]).exists():
        check(hashlib.sha256((H / p[1]).read_bytes()).hexdigest() == p[0], f"held-out file {p[1]} matches its frozen hash")
with tempfile.TemporaryDirectory() as t:
    subprocess.run([sys.executable, "-IB", str(H / "heldout.py"), str(H / "key_frozen.tsv"), str(H / "passages_heldout.tsv"), t],
                   capture_output=True, text=True, check=True)
    got = (Path(t) / "summary.txt").read_text(encoding="utf-8")
check(got == (H / "result_summary.txt").read_text(encoding="utf-8"), "held-out test reproduces: " + got.split("\n")[1].strip() + " -> MISS")
print("FAILED:", bad) if bad else print("all checks passed")
sys.exit(1 if bad else 0)
