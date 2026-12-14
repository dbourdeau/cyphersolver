"""words_on_calls.py <out.tsv>: full enumeration, per call and section, of the changed signs (the disputed pool) and of the distinct
read words carrying at least one of them (decoded word found unmarked in the reading line, select_signcheck.read_status)."""
import sys, collections
sys.argv, out = sys.argv[:1] + ["/dev/null", "--pools"], sys.argv[1]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("/home/claude/signcheck/scripts/select_signcheck.py").read().replace("\nmain()\n", "\n"))
rows = []
for call in CALLS:
    dp = disputed_pool(call); by = collections.defaultdict(list)
    for x in dp: by[x["sec"]].append(x)
    for s in sorted(by, key=lambda s: (s not in MAIN, s)):
        signs = by[s]; read = {(x["page"], x["line"], x["word"]) for x in signs if x["read"] == "read"}
        hole = {(x["page"], x["line"], x["word"]) for x in signs if x["read"] == "hole"}
        nf = {(x["page"], x["line"], x["word"]) for x in signs if x["read"] == "not found"}
        rows.append([call[0], call[1], s, str(len(signs)), str(len(read)), str(len(hole)), str(len(nf))])
open(out, "w").write("call\tlabel\tsection\tchanged_signs\tread_words\thole_words\tword_not_found\n" + "\n".join("\t".join(r) for r in rows) + "\n")
for r in rows: print("\t".join(r))
