# Count of the cipher words in every folder of this code, with ten values that words written above the numbers have settled
# (and 381, open before, now probable). The last three (102, 825, 857) were settled on 29 December 2026 by one person who matched the
# letters above the numbers to samples: moermann1726d/verification/signs-dec29/.
# Usage: python3 -I -B recount.py TARGETS_DIR
# A word is what blanks part inside **...**: {..} probable, [..] supplied, ‹..› open, else sure. Shares are cut, not rounded.
# Two first fragments of moermann1724 (TWICE) are kept in its reading/ but belong to whole drafts that are counted; they are left
# out. Until 28 December 2026 they were counted a second time, which gave 9,067 words in all; the last line shows this.
# The files are only read. "now" is counted in the readings; "published" is worked back from it with places.tsv and must
# give the numbers published before (PUBLISHED). places.tsv names each word that holds one of the values changed in its folder.
import re, sys, os, glob
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
ST = ["sure", "probable", "supplied", "open"]
# number: value, grade now. SETTLED: folders whose key.tsv already had the value in grade A or B (nothing to list there)
VALUES = {"72": ("ss", "A"), "386": ("Buol", "B"), "558": ("frau", "A"), "267": ("at", "B"), "423": ("Churfürst", "B"), "485": ("durchleichtig", "B"), "785": ("ministerium", "B"), "381": ("particulierement", "D"),
          "102": ("z", "B"), "825": ("niemahl", "B"), "857": ("obrist Camerer / grand chambellan", "B")}
SETTLED = {"558": ["moermann1726d"]} | {n: ["moermann1724", "moermann1724_149", "moermann1726b", "moermann1726c", "moermann1726d", "moermann1726e"] for n in ("267", "423", "485", "785")}
PUBLISHED = {"moermann1719": (6, 4), "moermann1720b": (344, 282), "moermann1724": (483, 434), "moermann1724_149": (186, 154), "moermann1725": (452, 372), "moermann1725b": (835, 763),
             "moermann1726": (1221, 1090), "moermann1726b": (645, 568), "moermann1726c": (2414, 2216), "moermann1726d": (1917, 1790), "moermann1726e": (496, 460)}
# moermann1726d: 1,788 until 29 December 2026; 1,790 since two holes closed that hold none of these values (its NOTES.md).
TWICE = ["wien147-image133-june1724", "wien147-image277-1724"]
def state(w): return 3 if "‹" in w else 2 if "[" in w else 1 if "{" in w else 0
def words(f):
    s = open(f, encoding="utf-8").read().split("\n\n", 2)[2]
    return [w for b in re.findall(r"\*\*(.+?)\*\*", s, re.S) for w in b.split() if re.search(r"\w", w)]
def key(t): return {c[0]: (c[1], c[2].split()[-1]) for c in (l.split("\t") for l in open(f"{R}/{t}/key.tsv", encoding="utf-8").read().splitlines()[1:])}
def share(a, n): return f"{int(1000 * a / n) / 1000:.3f}"
P = [l.split("\t") for l in open(f"{HERE}/places.tsv", encoding="utf-8").read().splitlines()[1:]]
# lines of folders that are not in this count (moermann1731): only checked, never counted. "line" is there the label of the
# line and the place of the number in it; "published" is "-" where the folder gave no such word before.
OUT, P = [p for p in P if p[0] not in PUBLISHED], [p for p in P if p[0] in PUBLISHED]
for t, d, line, n, w, x, y in OUT:
    lab, i = line.rsplit(".", 1)
    body = [l.split(":", 1)[1] for l in open(f"{R}/{t}/transcription/{d}.txt", encoding="utf-8") if l.startswith(lab + ":")]
    assert len(body) == 1 and re.sub(r"\[x[^\]]*\]|\{[^}]*\}", " ", body[0]).split()[int(i) - 1] == n, (t, d, line, n)
    assert key(t)[n] == (VALUES[n][0], "sure") and x in ("-", "probable", "sure") and y == "sure", (t, d, line, n)
    assert any(w == v.strip(".,;:") for f in glob.glob(f"{R}/{t}/reading/{d}.md") + glob.glob(f"{R}/{t}/reading/{d.split('-image')[0]}-german.md") for v in words(f)), (t, d, w)
used, tot0, tot1, twice = 0, [0] * 4, [0] * 4, [0] * 4
print("folder / document | words | published: sure probable supplied open share | now: sure probable supplied open share")
for t in PUBLISHED:
    A, B, K = [0] * 4, [0] * 4, key(t)
    todo = [n for n in VALUES if n in K and t not in SETTLED.get(n, [])]
    for n in VALUES:
        if n in K: assert K[n] == VALUES[n], (t, n, K[n])
    for f in sorted(glob.glob(f"{R}/{t}/reading/*.md")):
        d = os.path.basename(f)[:-3]
        if d.endswith("_en") or d == "wien151-sentences": continue
        W = words(f); b = [0] * 4
        for w in W: b[state(w)] += 1
        if d in TWICE:
            assert not any(p[1] == d for p in P); twice = [i + j for i, j in zip(twice, b)]; continue
        a = b[:]
        # every place of a changed value that is not struck out must be listed
        found = []
        for l in open(f"{R}/{t}/transcription/{d}.txt", encoding="utf-8"):
            if l.startswith("#") or ":" not in l: continue
            lab, body = l.split(":", 1)
            if body.lstrip().startswith("(cancelled)"): continue   # passages crossed out as a whole are not in the readings
            body = re.sub(r"\[struck:[^\]]*\]", " ", body)
            for n in todo: found += [(lab.strip(), n)] * len(re.findall(rf"(?<![0-9]){n}(?![0-9])", body)) * (2 if n == "857" else 1)   # 857 is two words
        mine = [p for p in P if p[0] == t and p[1] == d]; used += len(mine)
        assert sorted(found) == sorted((p[2], p[3]) for p in mine), (t, d, found, mine)
        for q in {p[4] for p in mine if p[5] != p[6]}:   # as many such words in the reading as places listed
            assert sum(q.strip(".,;:") == v.strip(".,;:") for v in W) >= sum(p[4] == q for p in mine), (t, d, q)
        for _, _, line, n, w, x, y in mine:
            assert any(w.strip(".,;:") == v.strip(".,;:") for v in W), (t, d, line, w)
            assert ST[state(w)] == y, (line, w, y)
            a[ST.index(y)] -= 1; a[ST.index(x)] += 1
        assert sum(a) == sum(b) and min(a) >= 0
        if a != b: print(f"  {d} | {sum(a)} |", *a, share(a[0], sum(a)), "|", *b, share(b[0], sum(b)))
        A = [i + j for i, j in zip(A, a)]; B = [i + j for i, j in zip(B, b)]
    assert (sum(A), A[0]) == PUBLISHED[t], (t, A)
    print(f"{t} | {sum(A)} |", *A, share(A[0], sum(A)), "|", *B, share(B[0], sum(B)), "" if A != B else "(no change)")
    tot0 = [i + j for i, j in zip(tot0, A)]; tot1 = [i + j for i, j in zip(tot1, B)]
assert used == len(P)
print(f"together | {sum(tot0)} |", *tot0, share(tot0[0], sum(tot0)), "|", *tot1, share(tot1[0], sum(tot1)))
by = {n: sum(1 for p in P if p[3] == n and p[5] != "sure" == p[6]) for n in VALUES if VALUES[n][1] != "D"}
print("words that are now sure, by number:", ", ".join(f"{n} {VALUES[n][0]} {k}" for n, k in by.items()))
print("places of 72 that are sure and were sure before:", sum(1 for p in P if p[3] == "72" and p[5] == p[6] == "sure"))
old, new = ([i + j for i, j in zip(t, twice)] for t in (tot0, tot1))
print(f"with the two fragments counted twice, as before: {sum(old)} words |", *old, "|", *new)
