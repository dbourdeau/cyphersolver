"""test_v3.py: decode the frozen test pages (and batch L) with key_v2 and key_v3; list every sign whose letter changes
and class it against the first-pass judge's verdict as carried in the batch reading's correction notes.

Usage: python3 -I test_v3.py <pages.tsv: batch<TAB>page ...> <out_prefix>
Classes per changed sign:
  fixed   - the v2 word was a judged slip and the v3 word equals the reading's intended form
  better  - the v2 word was a judged slip; v3 is closer to the intended form (fewer differing letters) but not equal
  broken  - the v2 word was not a judged slip (judged sense), and v3 changes it
  other   - the v2 word was a judged slip and v3 is not closer
"""
import os, re, sys, subprocess, difflib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Paths relative to this folder (changed 4 Dec 2026 from the working machine's /home/claude/gerlach_next and
# /home/claude/fr_gerlach/key_v3; the logic is unchanged). BASE: the first-pass batches; K3: the key_v3 decoder.
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # second_pass_2026-12-04/
BASE = os.path.join(os.path.dirname(SP), "blind", "p20-178")
K3 = os.path.join(SP, "key_v3")
pages_file, pref = sys.argv[1], sys.argv[2]
TMP = os.path.join(os.path.dirname(os.path.abspath(pref)), "t3_work")   # was /tmp/t3
want = collections.defaultdict(set)
for l in open(pages_file):
    f = l.rstrip("\n").split("\t")
    if len(f) >= 2 and f[0] != "batch":
        want[f[0]].add(f[1])

from pairs_only import pairs  # same parser as slips.py


def letters(s):
    return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")  # u/v one letter (period spelling)


def words_of(path, keep):
    """list of (page, line, word) with run-on '=' words joined onto the line where they begin."""
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")][1:]
    out, carry = [], None
    for pg, ln, lets, _ in rows:
        if pg not in keep:
            continue
        ws = lets.split()
        if carry is not None and ws:
            carry[2] += ws.pop(0)
            if carry[2].endswith("="):
                continue
            out.append(tuple(carry)); carry = None
        for i, w in enumerate(ws):
            if w.endswith("=") and i == len(ws) - 1:
                carry = [pg, ln, w]
            else:
                out.append((pg, ln, w))
    if carry:
        out.append(tuple(carry))
    return out


def diffcount(a, b):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal")


report = []
tot = collections.Counter()
perpage = collections.defaultdict(collections.Counter)
for b in sorted(want):
    os.makedirs(TMP, exist_ok=True)
    for mode in ("v2", "v3"):
        dst = os.path.join(TMP, f"{b}_{mode}.tsv")
        if os.path.exists(dst):
            os.remove(dst)
        cmd = [sys.executable, "-I", f"{K3}/decode_v3.py", b, f"{BASE}/{b}/BLIND.tsv", dst] + (["--v2"] if mode == "v2" else [])
        subprocess.run(cmd, check=True, capture_output=True)
    w2 = words_of(os.path.join(TMP, f"{b}_v2.tsv"), want[b])
    w3 = words_of(os.path.join(TMP, f"{b}_v3.tsv"), want[b])
    assert len(w2) == len(w3), (b, len(w2), len(w3))
    pr = collections.defaultdict(list)
    for page, ln, dec, it in pairs(b):
        pr[(page, letters(dec))].append(letters(it))
    for (pg, ln, a), (_, _, c) in zip(w2, w3):
        A, C = letters(a), letters(c)
        if A == C:
            continue
        n = max(1, sum(1 for x, y in zip(a, c) if x != y)) if len(A) == len(C) else diffcount(A, C)
        # changed signs: count positions that differ (R2 counts as 1 sign)
        ch = len([1 for op in difflib.SequenceMatcher(None, A, C, autojunk=False).get_opcodes() if op[0] != "equal"])
        nsign = 0
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, C, autojunk=False).get_opcodes():
            if op == "replace":
                nsign += (i2 - i1) if (i2 - i1) == (j2 - j1) else max(1, i2 - i1)
            elif op == "insert":
                nsign += 0
            elif op == "delete":
                nsign += i2 - i1
        nsign = max(nsign, 1)
        hit = None
        for (p2, d2), its in pr.items():
            if p2 == pg and d2 == A:
                hit = (d2, its[0]); break
        if hit is None:
            cls = "broken"; intended = ""
        else:
            d2, it = hit
            new_full = d2.replace(A, C, 1)
            intended = it
            if new_full == it:
                cls = "fixed"
            elif diffcount(new_full, it) < diffcount(d2, it):
                cls = "better"
            else:
                cls = "other"
        tot[cls] += nsign
        perpage[(b, pg)][cls] += nsign
        report.append((b, pg, ln, a, c, intended, cls, nsign))

with open(pref + "_changes.tsv", "w", encoding="utf-8") as f:
    f.write("batch\tpage\tline\tv2_word\tv3_word\treading_intended\tclass\tsigns\n")
    for r in report:
        f.write("\t".join(map(str, r)) + "\n")
with open(pref + "_summary.txt", "w") as f:
    for k in sorted(perpage):
        c = perpage[k]
        f.write(f"{k[0]} p.{k[1]}: fixed {c['fixed']}, better {c['better']}, other {c['other']}, broken {c['broken']}\n")
    f.write(f"ALL: fixed {tot['fixed']}, better {tot['better']}, other {tot['other']}, broken {tot['broken']}\n")
print(open(pref + "_summary.txt").read())
