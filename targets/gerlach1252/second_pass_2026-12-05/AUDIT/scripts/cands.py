"""cands.py: read-only. Every read word of each frozen body, with its first-pass token and (for marked words) the first-pass
decoded form, target, auto status and note from the batch's own marked/reconcile/words tsv. -> stdout / cands_all.tsv"""
import re, sys, collections
sys.path.insert(0, '/home/claude/gsp/AUDIT/scripts')
from parse import batch
G = '/home/claude/gsp'
MK = {'D': 'marked_D.tsv', 'E': 'reconcile_E.tsv', 'F': 'reconcile_F.tsv', 'G': 'marked_G.tsv', 'H': 'words_H.tsv', 'J': 'reconcile_J.tsv', 'M': 'words_M.tsv', 'I': 'marked_I.tsv'}
SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹"
def marked(b):
    d = collections.defaultdict(list)
    for l in open(f"{G}/{b}/{MK[b]}", encoding="utf-8").read().split("\n")[1:]:
        f = l.split("\t")
        if len(f) < 6: continue
        w = f[2].replace("⟨zu ", "⟨zu~")
        d[(f[0], int(f[1]), w)].append(f)
        d[(f[0], int(f[1]), w.rstrip(SUP))].append(f)
    return d
out = []
for b in "DEFGHJMI":
    rows, _, _ = batch(b); M = marked(b)
    for r in rows:
        if r['st'] != 'read': continue
        ref = r['ref']; base = ref.rstrip(SUP)
        is_marked = ("⟨" in ref or "[?]" in ref or ref != base)
        f = (M.get((r['page'], r['line'], ref)) or M.get((r['page'], r['line'], base)) or [None])[0]
        kind = f[3] if f else ""
        if kind in ("plain", ""):
            if not is_marked and kind != "plain" and f is None: kind = "plain"
        if f and kind not in ("plain",): is_marked = True
        out.append([b, r['page'], str(r['line']), r['tok'], ref, kind, f[4] if f else "", f[5] if f else "", (f[6] if f else ""), (f[7] if f and len(f) > 7 else ""), (f[8] if f and len(f) > 8 else "")[:200], "M" if is_marked else "P"])
with open(f"{G}/AUDIT/scripts/cands_all.tsv", "w", encoding="utf-8") as fh:
    fh.write("batch\tpage\tline\tread\tref\tkind\tdecoded_p1\ttarget\tauto\tcol8\tcol9\tM/P\n")
    for o in out: fh.write("\t".join(o) + "\n")
c = collections.Counter((o[0], o[11]) for o in out); print(sorted(c.items()))
