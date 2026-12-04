"""(apply_D.py with H file names) apply_H.py: CHECK_DRAFT.tsv (page line tok_index new class note crop) -> IMAGE_CHECK_H.tsv (page line old occ new class
note crop, the IMAGE_CHECK_L/O format) and BLIND_H_pass2.tsv = frozen ref/BLIND.tsv with every row applied (batch.py apply logic).
An empty 'new' removes the token. Usage: python3 -I apply_H.py <H folder>"""
import sys, collections
W = sys.argv[1]
rows = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/BLIND.tsv", encoding="utf-8")]
hdr, body = rows[0], [r + [""] * (5 - len(r)) for r in rows[1:] if any(x.strip() for x in r)]
idx = {(r[0], r[1]): i for i, r in enumerate(body)}
D = [l.rstrip("\n").split("\t") for l in open(f"{W}/CHECK_DRAFT.tsv", encoding="utf-8") if l.strip()][1:]
D.sort(key=lambda r: (int(r[0]), r[1], int(r[2])))
out, plan = [], collections.defaultdict(list)
for p, l, ti, new, cls, note, crop in D:
    toks = body[idx[(p, l)]][2].split(); ti = int(ti); old = toks[ti]
    occ = sum(1 for t in toks[:ti + 1] if t == old)
    out.append([p, l, old, str(occ), new, cls, note, crop]); plan[idx[(p, l)]].append((ti, new, old))
with open(f"{W}/IMAGE_CHECK_H.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\told\tocc\tnew\tclass\tnote\tcrop\n" + "\n".join("\t".join(r) for r in out) + "\n")
n = 0
for i, ch in plan.items():
    toks = body[i][2].split()
    for k, new, old in sorted(ch, reverse=True):
        assert toks[k] == old
        if new != old:
            toks[k:k + 1] = new.split(); n += 1
    body[i][2] = " ".join(toks)
open(f"{W}/BLIND_H_pass2.tsv", "w", encoding="utf-8").write("\n".join("\t".join(r[:5]) for r in [hdr] + body) + "\n")
c = collections.Counter(r[5] for r in out)
print("rows", len(out), "token edits", n, dict(sorted(c.items())))
