# Recount of the cipher words in every folder of this code, with 72 in grade D and 558 out of it (decided in moermann1726d).
# Usage: python3 -I -B recount.py TARGETS_DIR
# A word is what blanks part inside **...**: {..} probable, [..] supplied, ‹..› open, else sure. Shares are cut, not rounded.
# The readings and key.tsv files are only read. places.tsv names each word that holds 72 or 558 and is checked here.
import re, sys, os, glob
from collections import defaultdict
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
ST = ["sure", "probable", "supplied", "open"]
FOLDERS = ["moermann1719", "moermann1720b", "moermann1724", "moermann1724_149", "moermann1725", "moermann1725b", "moermann1726", "moermann1726b", "moermann1726c", "moermann1726d", "moermann1726e"]
def state(w): return 3 if "‹" in w else 2 if "[" in w else 1 if "{" in w else 0
def words(f):
    s = open(f, encoding="utf-8").read().split("\n\n", 2)[2]
    return [w for b in re.findall(r"\*\*(.+?)\*\*", s, re.S) for w in b.split() if re.search(r"\w", w)]
def grade(t, n):
    for l in open(f"{R}/{t}/key.tsv", encoding="utf-8"):
        c = l.rstrip("\n").split("\t")
        if c[0] == n: return c[2].split()[-1]
def share(a, n): return f"{int(1000 * a / n) / 1000:.3f}"
P = [l.split("\t") for l in open(f"{HERE}/places.tsv", encoding="utf-8").read().splitlines()[1:]]
tot0, tot1 = [0] * 4, [0] * 4
print("folder / document | words | before: sure probable supplied open share | after: sure probable supplied open share")
for t in FOLDERS:
    A, B = [0] * 4, [0] * 4; g72, g558 = grade(t, "72"), grade(t, "558")
    for f in sorted(glob.glob(f"{R}/{t}/reading/*.md")):
        d = os.path.basename(f)[:-3]
        if d.endswith("_en") or d == "wien151-sentences": continue
        W = words(f); a = [0] * 4
        for w in W: a[state(w)] += 1
        b = a[:]
        # every place of 72 (unless already D here) and of 558 (unless already A here) that is not struck out must be listed
        found = []
        for l in open(f"{R}/{t}/transcription/{d}.txt", encoding="utf-8"):
            if l.startswith("#") or ":" not in l: continue
            lab, body = l.split(":", 1); body = re.sub(r"\[struck:[^\]]*\]", " ", body)
            for n, g, done in (("72", g72, "D"), ("558", g558, "A")):
                if g != done: found += [(lab.strip(), n)] * len(re.findall(rf"(?<![0-9]){n}(?![0-9])", body))
        mine = [p for p in P if p[0] == t and p[1] == d]
        assert sorted(found) == sorted((p[2], p[3]) for p in mine), (t, d, found, mine)
        for _, _, line, n, w, x, y in mine:
            assert any(w == v.strip(".,;:") for v in W), (t, d, line, w)
            assert ST[state(w)] == x, (line, w, x)
            b[ST.index(x)] -= 1; b[ST.index(y)] += 1
        assert sum(a) == sum(b) and min(b) >= 0
        if a != b: print(f"  {d} | {sum(a)} |", *a, share(a[0], sum(a)), "|", *b, share(b[0], sum(b)))
        A = [i + j for i, j in zip(A, a)]; B = [i + j for i, j in zip(B, b)]
    print(f"{t} | {sum(A)} |", *A, share(A[0], sum(A)), "|", *B, share(B[0], sum(B)), "" if A != B else "(no change)", f"[72 {g72}, 558 {g558} in key.tsv]")
    tot0 = [i + j for i, j in zip(tot0, A)]; tot1 = [i + j for i, j in zip(tot1, B)]
print(f"together | {sum(tot0)} |", *tot0, share(tot0[0], sum(tot0)), "|", *tot1, share(tot1[0], sum(tot1)))

