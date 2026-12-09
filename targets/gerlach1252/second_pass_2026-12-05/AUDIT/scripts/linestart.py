"""linestart.py: read-only. Every word broken at a line end (pass-1 reading joins it on the line where it starts) whose
continuation line's first-word signs were image-checked in pass 2. For each checked sign: old -> new, class, the note's quoted
word, the judge's line (first-pass judge.tsv), the pass-2 decode of both lines, the joined word as read in the frozen body and
its status. -> linestart_all.tsv"""
import re, sys, collections
sys.path.insert(0, '/home/claude/gsp/AUDIT/scripts')
from parse import batch
G = '/home/claude/gsp'
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
def tsv(p): return [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8") if l.strip()]
REFDIR = {b: (f"{G}/{b}/ref" if b in "DGHM" else f"{G}/{b}/first_pass") for b in "DEFGHJMI"}
JUDGE = {b: (f"{G}/{b}/ref/judge.tsv" if b in "DGHM" else f"{G}/{b}/first_pass/judge/judge.tsv") for b in "DEFGHJMI"}
out = []
for b in "DEFGHJMI":
    rows, body, ref = batch(b)
    st = {(r['page'], r['line'], r['i']): r for r in rows}
    lastread = {}
    for r in rows: lastread[(r['page'], r['line'])] = r
    dec = {(f[0], int(f[1][1:])): f[2] for f in tsv(f"{G}/{b}/{b}_pass2_v31.tsv")[1:] if len(f) >= 3}
    blind = {(f[0], int(f[1][1:])): f[2] for f in tsv(f"{REFDIR[b]}/BLIND.tsv")[1:] if len(f) >= 3}
    judge = {(f[0].replace("p.", ""), int(f[1][1:])): f[2] for f in tsv(JUDGE[b])[1:] if len(f) >= 3}
    ic = tsv(f"{G}/{b}/IMAGE_CHECK_{b}.tsv"); h = ic[0]
    if b in "DGHM":
        cd = tsv(f"{G}/{b}/CHECK_DRAFT.tsv")[1:]
        checks = [(r[0], int(r[1][1:]), int(r[2]), "raw", r[3], r[4], r[5]) for r in cd]
    else:
        checks = [(r[0], int(r[1][1:]), int(r[2]), "lettered", r[4], r[5], r[6]) for r in ic[1:]]
    for (p, ln), txt in body.items():
        d1 = dec.get((p, ln), "").split(); d2 = dec.get((p, ln + 1), "").split()
        if not d1 or not d2: continue
        last = lastread.get((p, ln))
        if not last: continue
        R = norm(last['tok'].strip("<>?!")); a = norm(d1[-1])
        cont = d1[-1].endswith("=") or (len(R) >= len(a) + 2 and R[:2] == a[:2])
        if not cont: continue
        toks = blind.get((p, ln + 1), "").split()
        firstraw = next((i for i, t in enumerate(toks) if t == ","), len(toks))
        nlet = len([t for t in toks[:firstraw] if t not in ("=",)])
        for (cp, cl, ci, mode, new, cls, note) in checks:
            if cp != p or cl != ln + 1: continue
            if (mode == "raw" and ci < firstraw) or (mode == "lettered" and ci < nlet):
                old = toks[ci] if mode == "raw" and ci < len(toks) else (toks[:firstraw][ci] if ci < firstraw else "?")
                q = re.findall(r"'([^']+)'", note)
                out.append([b, p, str(ln), str(ln + 1), str(ci), old, new, cls, q[0] if q else "", note[:160], judge.get((p, ln), "") + " || " + judge.get((p, ln + 1), ""),
                            " ".join(d1) + " || " + " ".join(d2), last['tok'], last['st'], last['ref']])
with open(f"{G}/AUDIT/scripts/linestart_all.tsv", "w", encoding="utf-8") as f:
    f.write("batch\tpage\tline\tcont_line\tidx\told\tnew\tclass\tnote_word\tnote\tjudge_line|next\tdecode_line|next\tjoined_read_form\tstatus\tpass1_form\n")
    for o in out: f.write("\t".join(o) + "\n")
print(collections.Counter(o[0] for o in out))
for o in out: print(o[0], f"{o[1]}.{o[2]}>{o[3]}", f"i{o[4]}", o[5], "->", o[6], o[7], "| q:", o[8], "| J:", o[10][-60:], "| D:", o[11][-50:], "|", o[12], o[13])
