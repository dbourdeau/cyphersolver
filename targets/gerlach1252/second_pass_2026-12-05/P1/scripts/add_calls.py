"""add_calls.py <P folder> <page> <calls.txt>: append image-check calls of one page to CHECK_DRAFT.tsv (page line tok_index new class note crop).
calls.txt lines: 'L01 12 4U dc note...' ; class codes dc dcm df dfm du (doubt-), sc scm sf sfm su (slip-), uc ucm uf uu (unknown-):
c changed, cm changed (moderate), f confirmed, fm confirmed (moderate), u undecided. new '-' = remove the token; for confirmed/undecided
rows new is the old token without '?' (confirmed) or as it was (undecided). The crop column lists every crop file of that sign.
Refuses a row whose (page, line, tok_index) is not in targets_<P>.tsv unless the note starts with 'EXTRA:' (a sign outside the list)."""
import sys, json, os, glob, re
W, page, fn = sys.argv[1], sys.argv[2], sys.argv[3]; P = json.load(open(f"{W}/config.json"))["P"]
CL = {"dc": "doubt-changed", "dcm": "doubt-changed-moderate", "df": "doubt-confirmed", "dfm": "doubt-confirmed-moderate", "du": "doubt-undecided",
      "sc": "slip-changed", "scm": "slip-changed-moderate", "sf": "slip-confirmed", "sfm": "slip-confirmed-moderate", "su": "slip-undecided",
      "uc": "unknown-changed", "ucm": "unknown-changed-moderate", "uf": "unknown-confirmed", "uu": "unknown-undecided"}
T = {(r[0], r[1], r[2]): r[3] for r in (l.rstrip("\n").split("\t") for l in open(f"{W}/targets_{P}.tsv", encoding="utf-8")) if len(r) > 3}
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
B = {(r[0], r[1]): TOK.findall(r[2]) for r in (l.split("\t") for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8")) if len(r) > 2}
D = f"{W}/CHECK_DRAFT.tsv"
if not os.path.exists(D): open(D, "w").write("page\tline\ttok_index\tnew\tclass\tnote\tcrop\n")
have = {tuple(l.split("\t")[:3]) for l in open(D, encoding="utf-8")}
out = []
for l in open(fn, encoding="utf-8"):
    if not l.strip() or l.startswith("#"): continue
    L, i, new, c, note = l.rstrip("\n").split(" ", 4)
    k = (page, L, i)
    if k not in T and not note.startswith("EXTRA:"): sys.exit(f"not a target: {k}")
    if k in have: sys.exit(f"already in CHECK_DRAFT: {k}")
    old = B[(page, L)][int(i)]
    new = new.replace("+", " ")
    if new == "-": new = ""
    if c.endswith("f") or c.endswith("fm"): assert new == old.rstrip("?"), (k, old, new)
    if c.endswith("u"): new = old
    crops = sorted(os.path.basename(x) for x in glob.glob(f"{W}/crops/crop_p{page}_{L}_t{i}_*.png") + glob.glob(f"{W}/crops/crop_p{page}_{L}_t{i}.png"))
    out.append("\t".join([page, L, i, new, CL[c], note, ";".join(crops)]))
open(D, "a", encoding="utf-8").write("\n".join(out) + "\n")
tp = sum(1 for k in T if k[0] == page); dp = sum(1 for l in open(D, encoding="utf-8") if l.split("\t")[0] == page)
print(len(out), "rows added;", dp, "rows for p." + page, "of", tp, "targets", "(EXTRA rows included)")
