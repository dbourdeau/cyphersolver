"""Check malbran1741_alignment.txt against the cipher copy and the clear text; write key.tsv.
Usage: check_malbran.py ALIGNMENT CIPHER_COPY KEY_OUT"""
import sys, difflib
from collections import Counter, defaultdict, OrderedDict
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from align_malbran import letters
al = [p.split("=", 1) for l in open(sys.argv[1], encoding="utf-8") if ":" in l and not l.startswith("#") for p in l.split(":", 1)[1].split()]
seq = [x.rstrip("?") for l in open(sys.argv[2], encoding="utf-8") if l.startswith("C") for x in l.split(":", 1)[1].split()]
print("group order equals the copy:", [g for g, _ in al] == seq, len(al), len(seq))
print([(i, a[0], b) for i, (a, b) in enumerate(zip(al, seq)) if a[0] != b][:5])
fold = lambda s: s.replace("j", "i").replace("v", "u")
got = fold("".join(v.rstrip("~") for _, v in al if v[0] not in "*?"))
want = fold(letters)
print("clear text rebuilt letter for letter (without * and ?):", got == want, len(got), len(want))
if got != want:
    for op in difflib.SequenceMatcher(None, want, got, False).get_opcodes():
        if op[0] != "equal": print(op[0], want[op[1]-6:op[2]+6], "->", got[op[3]-6:op[4]+6])
d = OrderedDict()
for g, v in al: d.setdefault(g, []).append(v)
rep = {g: v for g, v in d.items() if len(v) > 1}
clean = lambda v: v.strip("*~")
bad = {g: v for g, v in rep.items() if len(set(map(clean, v))) > 1}
print("distinct", len(d), "repeated", len(rep), "occurrences", sum(map(len, rep.values())), "inconsistent:", bad)
with open(sys.argv[3], "w", encoding="utf-8") as f:
    f.write("group\tvalue\tuses\tgrade\n")
    for g in sorted(d, key=int):
        v = d[g]; grade = "open" if "?" in v[0] else "confirmed" if len(v) > 1 else "boundary" if v[0].endswith("~") else "single"
        f.write("%s\t%s\t%d\t%s\n" % (g, "" if v[0] == "?" else clean(v[0]), len(v), grade))
    print(Counter("open" if "?" in v[0] else "confirmed" if len(v) > 1 else "boundary" if v[0].endswith("~") else "single" for v in d.values()))
