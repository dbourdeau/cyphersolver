"""Apply DESIGN.md to the blind readings: one frozen text. No decoding, no judgement here.
Slots are the cut-out IDs (crops/ids.txt). Running-text readers are aligned to the slots by
sequence. Writes transcription.tsv (one sign per row) and transcription.txt (running)."""
import sys, os, json, collections, difflib, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readers
HERE = readers.HERE
RUN = list("ABC")
CUT = list("DE")
R = {r: readers.running(r) for r in RUN}
C = {r: readers.cutouts(r) for r in CUT}
ids = open(os.path.join(HERE, "crops", "ids.txt")).read().split()
rows, report = [], []
for li in range(4):
    lid = [i for i in ids if i.startswith(f"{li+1}.")]
    flat = {r: [(wi, s) for wi, w in enumerate(R[r][li]) for s in w] for r in RUN}
    # a cut-out both cut-out readers call MARK is no sign
    marks = [i for i in lid if CUT and all(C[r].get(i, {}).get("shape", [""])[0] == "MARK" for r in CUT)]
    slots = [i for i in lid if i not in marks]
    # the number of signs: most running readers; cut-outs break a tie (DESIGN)
    counts = collections.Counter(len(f) for f in flat.values())
    n = counts.most_common(1)[0][0]
    if len(slots) != n:
        # a cut-out holding two signs (1.07b) is split in two slots
        extra = n - len(slots)
        assert 0 <= extra <= 2, (li + 1, len(slots), n, counts)
        for _ in range(extra):
            j = next(k for k, i in enumerate(slots) if i.endswith("b"))
            slots[j:j+1] = [slots[j] + "1", slots[j] + "2"]
    ref = next(r for r in RUN if len(flat[r]) == n)
    al = {}
    for r in RUN:
        if len(flat[r]) == n:
            al[r] = list(range(n))
        else:
            a = [s[1][0] for s in flat[ref]]; b = [s[1][0] for s in flat[r]]
            sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
            m = [None] * n
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                    for k in range(i2 - i1): m[i1 + k] = j1 + k
                elif tag == "replace":          # one sign for two, or two for one
                    for k in range(i2 - i1): m[i1 + k] = j1 + min(k, j2 - j1 - 1)
            al[r] = m
            report.append(f"line {li+1}: reader {r} has {len(flat[r])} signs against {n}; aligned by sequence")
    gap_votes = collections.Counter()
    for r in RUN:
        prev = None
        for k in range(n):
            j = al[r][k]
            if j is None: continue
            w = flat[r][j][0]
            if prev is not None and w != prev: gap_votes[k] += 1
            prev = w
    for k, sid in enumerate(slots):
        votes = collections.Counter(); alts = collections.OrderedDict(); who = {}
        for r in RUN:
            j = al[r][k]
            if j is None: who[r] = "-"; continue
            opts = flat[r][j][1]
            who[r] = "|".join(opts); votes[opts[0]] += 1
            for o in opts: alts.setdefault(o, None)
        where = []
        base = sid[:-1] if sid[-1] in "12" and sid[:-1].endswith("b") else sid
        for r in CUT:
            c = C[r].get(base)
            if not c: who[r] = "-"; continue
            toks = list(dict.fromkeys(("X" if s == "X" else f"{s}.{d}") for s in c["shape"] for d in c["dots"])) if c["shape"][0] not in ("MARK",) else ["MARK"]
            who[r] = "|".join(toks)
            if base == sid:                      # a cut-out holding two signs gives no vote
                votes[toks[0]] += 1
                for o in toks: alts.setdefault(o, None)
            if c["where"] and c["where"] != "-": where.append(f"{r}: {c['where']}")
        top = votes.most_common()
        best = [t for t, v in top if v == top[0][1]]
        if len(best) > 1:                        # tie: the running-text readers decide
            rv = collections.Counter(flat[r][al[r][k]][1][0] for r in RUN if al[r][k] is not None)
            best = sorted(best, key=lambda t: -rv[t])
        text = best[0]
        others = [o for o in alts if o != text]
        gap = "/" if gap_votes[k] >= 2 else ("?" if gap_votes[k] == 1 else "")
        rows.append(dict(id=sid, line=li + 1, gap=gap, sign=text, alts=others, votes=dict(votes), who=who, where=where))
out = ["id\tline\tgap_before\tsign\talternatives\tvotes\t" + "\t".join(RUN + CUT) + "\tdot_position"]
for r in rows:
    out.append("\t".join([r["id"], str(r["line"]), r["gap"], r["sign"], " ".join(r["alts"]),
                          " ".join(f"{k}:{v}" for k, v in r["votes"].items())] + [r["who"].get(x, "-") for x in RUN + CUT] + ["; ".join(r["where"])]))
tsv = "\n".join(out) + "\n"
open(os.path.join(HERE, "transcription.tsv"), "w", encoding="utf-8").write(tsv)
txt = []
for li in range(1, 5):
    line = ""
    for r in [x for x in rows if x["line"] == li]:
        tok = r["sign"] if not r["alts"] else "{" + "|".join([r["sign"]] + r["alts"]) + "}"
        line += (" / " if r["gap"] == "/" else (" /? " if r["gap"] == "?" else " ")) + tok
    txt.append(f"R{li}: " + line.strip())
txt = "\n".join(txt) + "\n"
open(os.path.join(HERE, "transcription.txt"), "w", encoding="utf-8").write(txt)
print(txt)
print("readers", RUN, CUT, "| signs", len(rows), "| with alternatives", sum(1 for r in rows if r["alts"]),
      "| unanimous", sum(1 for r in rows if len(r["votes"]) == 1 and not r["alts"]))
print("distinct signs", collections.Counter(r["sign"] for r in rows).most_common())
for x in report: print(x)
print("sha256 tsv", hashlib.sha256(tsv.encode()).hexdigest())
print("sha256 txt", hashlib.sha256(txt.encode()).hexdigest())
