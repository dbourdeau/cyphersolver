"""apply_P.py <P folder> (apply_M.py logic): CHECK_DRAFT.tsv (page line tok_index new class note crop) -> IMAGE_CHECK_<P>.tsv
(page line tok_index old occ new class note crop) and BLIND_<P>_pass2.tsv = ref/BLIND_<P>_pass1.tsv (the frozen first-pass rows)
with every row applied. Empty 'new' removes the token; 'A B' replaces one token by two. Tokens are cut as decode_v3.py cuts them."""
import sys, collections, json, re
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
rows = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8")]
hdr, body = rows[0], [r + [""] * (5 - len(r)) for r in rows[1:] if any(x.strip() for x in r)]
idx = {(r[0], r[1]): i for i, r in enumerate(body)}
D = [l.rstrip("\n").split("\t") for l in open(f"{W}/CHECK_DRAFT.tsv", encoding="utf-8") if l.strip()][1:]
D.sort(key=lambda r: (idx[(r[0], r[1])], int(r[2])))
out, plan = [], collections.defaultdict(list)
for p, l, ti, new, cls, note, crop in D:
    toks = TOK.findall(body[idx[(p, l)]][2]); ti = int(ti); old = toks[ti]
    occ = sum(1 for t in toks[:ti + 1] if t == old)
    out.append([p, l, str(ti), old, str(occ), new, cls, note, crop]); plan[idx[(p, l)]].append((ti, new, old))
with open(f"{W}/IMAGE_CHECK_{P}.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\ttok_index\told\tocc\tnew\tclass\tnote\tcrop\n" + "\n".join("\t".join(r) for r in out) + "\n")
n = 0
for i, ch in plan.items():
    toks = TOK.findall(body[i][2])
    for k, new, old in sorted(ch, reverse=True):
        assert toks[k] == old
        if new != old:
            toks[k:k + 1] = new.split(); n += 1
    body[i][2] = " ".join(toks)
open(f"{W}/BLIND_{P}_pass2.tsv", "w", encoding="utf-8").write("\n".join("\t".join(r[:5]) for r in [hdr] + body) + "\n")
c = collections.Counter(r[6] for r in out)
print("rows", len(out), "token edits", n, "lines changed", len(plan), dict(sorted(c.items())))
print("label changes", dict(collections.Counter(f"{r[3].rstrip('?')}>{r[5] or '-'}" for r in out if r[5] != r[3].rstrip('?') and not r[6].endswith('undecided')).most_common()))
