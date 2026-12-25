#!/usr/bin/env python3
"""Decode 00184, 00186 and the postscript 00187L with the frozen key, grade the words, collate, run controls."""
import collections, difflib, pathlib, random, re, sys
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
H = pathlib.Path(__file__).resolve().parent; R = H.parent

def tsv(p, col=1):
    return {l.split("\t")[0]: l.rstrip("\n").split("\t")[col] for l in p.read_text(encoding="utf-8").splitlines()
            if l.strip() and l[0] != "#"}
KEY = tsv(R / "key.tsv"); NEW = tsv(H / "proposed_values.tsv")

def groups(name, page=None):
    out, cur, n = [], None, 0
    for l in (H / name).read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): cur, n = l[1:], 0; continue
        if not l.strip() or l[0] in "#(": continue
        n += 1
        if page in (None, cur):
            out += [(t.strip('"'), f"{cur or '187L'} l{n}") for t in l.split() if t.strip('"').isdigit()]
    return out

def dup(p):
    out, line = [], ""
    for l in (R / "verification" / p).read_text(encoding="utf-8").splitlines():
        m = re.match(r"# (?:\d{5})?([LR]) line (\d+)", l)
        if m: line = f"{m[1]} l{m[2]}"
        if l.startswith("C"): out += [(t, line) for t in l[1:].split()]
    return out

P1 = "blind_transcription.txt"
S = {"184L+184R": groups(P1, "184L") + groups(P1, "184R"), "186L": groups(P1, "186L"),
     "187L": groups("transcription_ps_00187L.txt")}
a = groups(P1, "184L") + groups(P1, "186L"); b = groups("blind_transcription_pass2.txt")
print(f"two passes, 184L and 186L: {sum(x == y for x, y in zip(a, b))}/{len(a)} groups equal ({len(b)} in pass 2)")

print("\n== words =="); cur = None; pos = 0; tot = collections.Counter()
rows = []
for l in (H / "words.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#"): continue
    if l.startswith("@"):
        assert cur is None or pos == len(S[cur]), (cur, pos, len(S[cur]))
        cur, pos = l[1:], 0; continue
    for w in l.split():
        w, n = w.split("="); g = S[cur][pos:pos + int(n)]; assert len(g) == int(n), w; pos += int(n)
        codes = [x[0] for x in g]
        miss = [c for c in codes if c not in KEY]
        grade = "probable" if miss or w.endswith("+") else "sure"
        dec = "-".join(KEY.get(c, f"[{c}]") for c in codes)
        rows.append((cur, g[0][1], " ".join(codes), dec, "-".join(KEY.get(c, NEW.get(c, "?")) for c in codes), w.rstrip("+"), grade))
        tot[cur, grade] += 1
assert pos == len(S[cur])
(H / "words.tsv").write_text("page\tline\tgroups\tfrozen_key\twith_proposed_values\treading\tgrade\n" + "".join("\t".join(r) + "\n" for r in rows), encoding="utf-8", newline="\n")
for p, s in S.items():
    cov = sum(c in KEY for c, _ in s)
    print(f"{p}: {len(s)} groups, {cov} in the frozen key ({cov/len(s):.1%}); words sure {tot[p,'sure']}, probable {tot[p,'probable']}, unread 0")

print("\n== collation with the readers' transcriptions of the duplicate ==")
def coll(x, y):
    A, B = [t for t, _ in x], [t for t, _ in y]; same = 0
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "equal": same += j - i
        else: print(f"  {x[min(i,len(x)-1)][1]}: original {' '.join(A[i:j]) or '-'} | duplicate {' '.join(B[k:l]) or '-'} ({y[min(k,len(y)-1)][1]})")
    print(f"  original {len(A)}, duplicate {len(B)}, identical {same}")
d = dup("gloss_v1/00189.txt") + dup("gloss_v1/00190.txt"); D = [t for t, _ in d]
i = next(i for i in range(len(D)) if D[i:i+4] == ["72", "440", "59", "214"])
j = next(j for j in range(i, len(D)) if D[j:j+4] == ["216", "96", "32", "164"])
print("00184 against 00189-00190:"); coll(S["184L+184R"], d[i:j-2])
for r in "123":
    x = dup(f"gloss_v2/blind_00191/lecteur{r}.txt"); print(f"00186L against 00191, reader {r}:"); coll(S["186L"], x[[t for t, _ in x].index("440"):])

print("\n== control: share of decoded letters covered by lexicon words of 5+ letters, frozen key against 200 shuffled keys ==")
LEX = {w.strip().lower() for w in (R / "verification/lexicon_de_v1.txt").read_text(encoding="utf-8").split() if len(w.strip()) >= 5}
M = max(map(len, LEX))
def score(key):
    c = n = 0
    for s in S.values():
        for part in re.split(r"\?", "".join(key.get(t, "?") for t, _ in s)):
            best = [0] * (len(part) + 1)
            for e in range(1, len(part) + 1):
                best[e] = best[e-1]
                for L in range(5, min(M, e) + 1):
                    if best[e-L] + L > best[e] and part[e-L:e] in LEX: best[e] = best[e-L] + L
            c += best[-1]; n += len(part)
    return c / n
obs = score(KEY); rng = random.Random(20261224); codes = list(KEY); ctl = []
for _ in range(200):
    v = list(KEY.values()); rng.shuffle(v); ctl.append(score(dict(zip(codes, v))))
print(f"frozen key {obs:.4f}; shuffled best {max(ctl):.4f}, mean {sum(ctl)/200:.4f}; {sum(x >= obs for x in ctl)}/200 at or above")
