"""Compare key.tsv, group by group, with the other letter tables of the UDLAP 1910 telegrams.

    python compare_tables.py                 the tables present in this checkout
    python compare_tables.py --ref=<git ref> also those of a branch, e.g. a fetched pull request #5221

A table that is shifted or reordered would not be noticed: only equal groups with equal letters are counted.
"""
import pathlib, subprocess, sys

H = pathlib.Path(__file__).resolve().parent
OTHERS = ["zuniga1910", "ahumada1910", "aznar1910", "bravo1910", "castello1910", "dehesa1910", "delvalle1910", "luque1910",
          "martinez1910", "mier1910", "pimentel1910", "ruiz1910", "trevino1910"]


def table(t):
    rows = [l.split("\t") for l in t.splitlines() if l.strip() and l[0] != "#"]
    return {r[0]: r[1].lower() for r in rows if len(r) > 1 and len(r[0]) == 2 and r[0].isdigit()}


def load(name, ref):
    p = H.parent / name / "key.tsv"
    if p.exists():
        return p.read_text(encoding="utf-8")
    if ref:
        r = subprocess.run(["git", "-C", str(H), "show", f"{ref}:targets/{name}/key.tsv"], capture_output=True)
        if r.returncode == 0:
            return r.stdout.decode("utf-8")
    return None


ref = next((a[6:] for a in sys.argv[1:] if a.startswith("--ref=")), None)
mine = table((H / "key.tsv").read_text(encoding="utf-8"))
for name in OTHERS:
    t = load(name, ref)
    if t is None:
        print(f"{name}: not in this checkout")
        continue
    d = table(t)
    common = [g for g in mine if g in d]
    print(f"{name}: {sum(mine[g] == d[g] for g in common)} equal of {len(common)} groups in common")
