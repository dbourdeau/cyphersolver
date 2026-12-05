"""figures.py: read-only. Batch and page figures from the frozen count files, and the figures that result if the audit's
not-a-word cases (and, separately, the doubtful cases) are made holes. need = ceil(0.95 x words) by integer arithmetic."""
import re, sys
G = '/home/claude/gsp'
cases = [l.rstrip("\n").split("\t") for l in open(f"{G}/AUDIT/AUDIT_PASS2_cases_v1.0_4Dec2026.tsv", encoding="utf-8")][1:]
def need(w): return -(-95 * w // 100)
def pages(b):
    t = open(f"{G}/{b}/count_{b}_pass2.md", encoding="utf-8").read()
    P = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in re.finditer(r"\| p\.(\d+) \| (\d+) \| \d+ \| \d+ - \d+ = (\d+) \|", t)}
    a = re.search(r"\| All \| (\d+) \| \d+ \| \d+ - \d+ = (\d+) \|", t); return P, (int(a.group(1)), int(a.group(2)))
for b in "DEFGHJM":
    P, (w, r) = pages(b); n = need(w)
    nw = [c for c in cases if c[0] == b and c[8] == "not a word"]; db = [c for c in cases if c[0] == b and c[8] == "doubtful"]
    def line(lbl, k):
        rr = r - k
        return f"  {lbl}: read {r} - {k} = {rr} / {w} = {100*rr/w:.2f}%; need ceil(0.95 x {w}) = ceil({95*w/100}) = {n}; {'pass' if rr >= n else 'fail'} ({rr - n:+d})"
    print(f"{b}: frozen read {r} / {w} = {100*r/w:.2f}%; need {n}; {'pass' if r >= n else 'fail'} ({r-n:+d}); pages passing {sum(v[1] >= need(v[0]) for v in P.values())}/{len(P)}")
    print(line("not-a-word cases as holes", len(nw))); print(line("not-a-word + doubtful as holes", len(nw) + len(db)))
    for lbl, sel in (("not-a-word", nw), ("not-a-word + doubtful", nw + db)):
        hit = {}
        for c in sel: pg = c[1].split(".")[0]; hit[pg] = hit.get(pg, 0) + 1
        for pg, k in sorted(hit.items()):
            pw, pr = P[pg]; pn = need(pw)
            print(f"    [{lbl}] p.{pg}: {pr} - {k} = {pr-k} / {pw}; need ceil(0.95 x {pw}) = {pn}; frozen {'pass' if pr >= pn else 'fail'} -> {'pass' if pr-k >= pn else 'fail'} ({pr-k-pn:+d})")
        print(f"    [{lbl}] pages passing: {sum((v[1] - hit.get(p, 0)) >= need(v[0]) for p, v in P.items())}/{len(P)}")
# J catchword alternative: drop 'ge' from the count (not a word of the text) instead of a hole
P, (w, r) = pages("J"); print(f"J alt (93.22 'ge' dropped as not a word): read {r} - 1 = {r-1} / {w} - 1 = {w-1} = {100*(r-1)/(w-1):.2f}%; need ceil(0.95 x {w-1}) = {need(w-1)}; {'pass' if r-1 >= need(w-1) else 'fail'} ({r-1-need(w-1):+d}); p.93: {P['93'][1]-1} / {P['93'][0]-1}, need {need(P['93'][0]-1)}")
