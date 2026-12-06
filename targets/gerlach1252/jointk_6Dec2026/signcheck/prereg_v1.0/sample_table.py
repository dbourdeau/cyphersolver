"""sample_table.py <SELECTION.tsv> <out.md>: the drawn items, per call (disputed then controls), and the per-call/section counts."""
import sys, math, collections
sys.path.insert(0, "/home/claude/signcheck/scripts")
from common import tsv
S = tsv(sys.argv[1]); ORDER = "zyqkxups"; L = []
L.append("## Counts per call and section (disputed drawn / pool; controls drawn)\n")
L.append("| call | section | disputed drawn | controls same letter | controls rival letter |"); L.append("|---|---|---|---|---|")
for c in ORDER:
    by = collections.defaultdict(collections.Counter)
    for r in S:
        if r["call"] == c: by[r["sec"]][r["role"]] += 1
    for s in sorted(by):
        L.append(f"| {c} | {s} | {by[s]['disputed']} | {by[s]['control-same']} | {by[s]['control-rival']} |")
L.append("\n## Items\n")
L.append("| item | call | role | true letter (decode) | section | page.line | token | blind label > second pass | class | word (decode) | word in reading |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|")
for c in ORDER:
    for r in S:
        if r["call"] != c: continue
        L.append(f"| {r['item']} | {c} | {r['role']} | {r['truth']} | {r['sec']} | {r['page']}.{r['line'][1:]} | {r['idx']} | "
                 f"{r['old']} > {r['new']} | {r['cls']} | {r['word']} | {r['read']} |")
open(sys.argv[2], "w").write("\n".join(L) + "\n")
