"""sens_P.py <P folder>: sensitivity of the frozen count. For each read word of the count (reading body), the image-check rows on the signs
of its span (words_<P>.tsv span via words1_<P>.tsv) are classed by call; a word rests on a call if any row of its span is of that call.
Also an independent recount from the reading body (words = shown items except {..}; holes = <..>, ..?, [?])."""
import sys, json, re, collections
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]
body = open(f"{W}/reading_{P}_pass2_body.md", encoding="utf-8").read()
items = []
for m in re.finditer(r"^`(\S+)\.(\d+)` (.*?)\s*$", body, re.M):
    for w in m.group(3).split():
        if not w.startswith("{"): items.append((m.group(1), w))
holes = [w for p, w in items if w.startswith("<") or w.endswith("?") or w == "[?]"]
nw, nh = len(items), len(holes); need = -(-95 * nw // 100)
print(f"recount from body: words {nw}, holes {nh}, read {nw - nh}, need ceil(0.95 x {nw}) = {need}")
W1 = {l.split("\t")[0]: l.rstrip("\n").split("\t")[6].split() for l in open(f"{W}/words1_{P}.tsv", encoding="utf-8").read().split("\n")[1:] if l.strip()}
R = [l.rstrip("\n").split("\t") for l in open(f"{W}/words_{P}.tsv", encoding="utf-8")][1:]
IC = {(r[0], r[1], r[2]): r for r in (l.rstrip("\n").split("\t") for l in open(f"{W}/IMAGE_CHECK_{P}.tsv", encoding="utf-8").read().split("\n")[1:]) if len(r) > 6}
man = json.load(open(f"{W}/manual_{P}.json", encoding="utf-8"))["decisions"]
def cats(r):
    old, new, cls = r[3].rstrip("?"), r[5], r[6]; c = set()
    if "moderate" in cls: c.add("moderate")
    if new == old or cls.endswith("undecided"): return c
    c.add(f"{old}>{new or '-'}")
    if new == "4U": c.add("u call (4U for 4L/4R)")
    if new in ("OAR",): c.add("k call (OAR)")
    if new == "SIG SEVEN" or (old == "ARW" and new == "SIG"): c.add("de call (SIG SEVEN for ARW)")
    if new == "DOT" and old == "THE": c.add("i call (DOT for THE)")
    if new == "S3": c.add("s call (S3 for MM)")
    if new == "SEVENX" or (old == "SEVENX"): c.add("p call (SEVENX/SEVEN)")
    return c
res = collections.defaultdict(list); nread = 0
for r in R:
    k = f"{r[1]}|{r[2]}|{r[6]}"; st = man.get(k, [r[7]])[0]
    if st not in ("cand", "read"): continue
    nread += 1; cs = set()
    for s in W1[r[0]]:
        p, L, i = s.split(":")
        if (p, L, i) in IC: cs |= cats(IC[(p, L, i)])
    for c in cs: res[c].append(f"{r[1]}.{r[2][1:]} {r[6]}")
print("read words", nread)
for c in sorted(res, key=lambda c: -len(res[c])):
    x = nread - len(res[c]); print(f"{c}: {len(res[c])} words; without them {nread} - {len(res[c])} = {x} / {nw} = {100*x/nw:.2f}% ({'passes' if x >= need else 'fails, ' + str(need - x) + ' short'})")
    if len(res[c]) <= 40: print("   ", "; ".join(res[c]))
