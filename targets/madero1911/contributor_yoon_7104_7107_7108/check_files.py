"""Tie reproduce.py (Yoon's script) to the files of this folder, and re-run its assertions without the long searches.

Checks: the key table file equals the script's K (81 pairs); the transcription lines equal the script's strings J, A, B, D,
G; decryption.txt is the key's output on each line; the five differences of 7107 and the o/e counts (47, 58, 64) are as
printed in the issue. Run: python3 check_files.py   (the 2,177,280-order searches are in reproduce.py, about 5 s.)
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "reproduce.py").read_text(encoding="utf-8").split("for s in (J,A,B,D,U,T,*G)")[0]
ns = {}
exec(src, ns)
K, dec = ns["K"], ns["dec"]

key = {r["pair"]: r["plain"] for r in csv.DictReader((HERE / "key_v19_bonilla_gobernadores.tsv").open(encoding="utf-8"), delimiter="\t")}
assert key == K and len(key) == 81

lines = [l.rstrip("\n").split("\t") for l in (HERE / "transcription.txt").open(encoding="utf-8") if l.strip() and not l.startswith("#")]
s = {(d, r): t.replace(" ", "") for d, _, r, t in lines}
assert "".join(s[("7107", f"line {i}")] for i in range(1, 5)) == ns["J"]
assert s[("7104", "run A (first passage)")] == ns["A"]
assert s[("7104", "run B, line 1 (middle passage)")] + s[("7104", "run B, line 2")] == ns["B"]
assert s[("7104", "run D (last passage)")] == ns["D"]
assert [s[("7108", f"run {i}")] for i in (1, 2, 3)] == ns["G"]

out = {(d, r): o for d, r, o in (l.rstrip("\n").split("\t") for l in (HERE / "decryption.txt").open(encoding="utf-8") if l.strip() and not l.startswith("#"))}
assert all(out[k] == dec(v) for k, v in s.items())

P, J = ns["P"], ns["J"]
diff = [(i, x, y) for i, (x, y) in enumerate(zip(dec(J), P), 1) if x != y]
assert diff == [(4, "k", "b"), (6, "j", "a"), (15, "m", "d"), (19, "t", "s"), (50, "i", "d")]
def hit(a, b): return sum(x == y for x, y in zip(a, b))
assert [hit(dec(t), P) for t in (J.replace("o", "e"), J.replace("e", "o"), J)] == [47, 58, 64]
print("7107: 69 letters, 64 literal, 5 differences at pairs 4, 6, 15, 19, 50; o/e counts 47, 58, 64")
for d in ("7104", "7108"):
    t = "".join(v for (dd, _), v in out.items() if dd == d)
    print(f"{d}: {len(t)} symbols, {len(t) - t.count('?')} with a key value")
