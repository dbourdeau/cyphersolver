"""doubts_slips_H.py: list every doubt-marked sign of the frozen batch H BLIND.tsv (doubts_H.tsv) and tie every judged slip
to the blind sign(s) it came from (slips_H.tsv). Usage: python3 -I doubts_slips_H.py <H folder>
The H judge.tsv carries per-line S/E/N counts but no per-letter marks; the first-pass reading (ref/reading.md) placed each
slip on a word and named it in a numbered note (115 notes for E 115 + N 5). This script takes each note: the decoded form
(note's 'decoded ...' or '... as decoded'), the corrected form (the ⟨word⟩, or the note's 'sense X' / 'Probable sense: X'),
finds the decoded form in the judge's segmented letters (= v2 decode letters, judge's own assert) at a word start on the
note's line or later, and ties every decoded letter that differs from the corrected form (difflib replace/delete) to its sign.
Where the corrected form only adds a letter (a letter left out), the two signs either side of the gap are tied.
'_' units (unknown sign) tie to the [...] token. A note with no corrected form ([?] judged no sense) ties every sign of the word."""
import sys, re, os, difflib
W = sys.argv[1]
KEY = {}
for l in open(f"{W}/key_v3_1/key_v3.tsv", encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter": KEY[f[1]] = f[0]
rows = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/BLIND.tsv", encoding="utf-8")][1:]
rows = [r + [""] * (5 - len(r)) for r in rows if any(x.strip() for x in r)]
out = []
for r in rows:
    toks = r[2].split(); wi = 1
    for ti, t in enumerate(toks):
        if t == ",": wi += 1; continue
        if re.match(r"^[A-Z0-9=]+\?$", t):
            occ = sum(1 for x in toks[:ti + 1] if x == t)
            out.append([r[0], r[1], t, str(occ), str(ti), f"w{wi}", r[4]])
open(f"{W}/doubts_H.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tword_no\treader_note\n" + "\n".join("\t".join(x) for x in out) + "\n")
print(len(out), "doubt-marked signs")
# unit tokens per line (lettered signs and [...] unknowns)
units = {}
for r in rows:
    toks = r[2].split(); u = []
    for ti, t in enumerate(toks):
        b = t[:-1] if t.endswith("?") else t
        if b in KEY: u.append((ti, KEY[b]))
        elif t.startswith("["): u.append((ti, "_"))
    units[(r[0], r[1])] = u
# judge stream per page
J = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/judge.tsv", encoding="utf-8")][1:]
stream = {}; linestart = {}; bad = []
for j in J:
    p, L, seg = j[0].replace("p.", ""), j[1], j[2]
    s = stream.setdefault(p, []); linestart[(p, int(L[1:]))] = len(s)
    u = units[(p, L)]; k = 0; prev_space = True
    for c in seg:
        if c == " ": prev_space = True; continue
        if c.isalpha() or c == "_":
            if k >= len(u): bad.append((p, L)); break
            ti, let = u[k]
            if let != c and not (let == "_" and c == "_"): bad.append((p, L, c, let))
            s.append(dict(c=c, L=L, ti=ti, start=prev_space or k == 0)); k += 1; prev_space = False
    if k != len(u): bad.append((p, L, "count", k, len(u)))
print("judge/BLIND unit mismatches:", bad[:5], len(bad))
for p, s in stream.items():
    for i, x in enumerate(s):
        nxt = s[i + 1] if i + 1 < len(s) else None
        x["end"] = nxt is None or nxt["start"] and (nxt["L"] != x["L"] or True)
# words: mark word starts only after a space (line starts after a line ending in a space-less fragment are not starts)
txt = open(f"{W}/ref/reading.md", encoding="utf-8").read()
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
sl = []; used = set(); miss = []
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip(); s = stream[page]
    where = {}
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        for w in m.group(3).split():
            for n in re.findall(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", w): where[int(n.translate(SUP))] = (int(m.group(2)), w)
    for m in re.finditer(r"^(\d+)\. (.*)$", sec.split("Notes:", 1)[1] if "Notes:" in sec else "", re.M):
        n, note = int(m.group(1)), m.group(2)
        ln, w = where[n]
        dm = re.search(r"decoded '([^']*)'", note) or re.search(r"^'([^']*)' as decoded", note)
        dec = dm.group(1).replace("=", "")
        sense = re.search(r"sense:? ([a-z]+)", note)
        corr = re.match(r"⟨([^⟩]*)⟩", note)
        if note.startswith("[?]"): target = None
        elif "nothing" in note: target = ""
        elif corr and not (sense and "judge counts a second" in note): target = corr.group(1)
        elif sense: target = sense.group(1)
        elif corr: target = corr.group(1)
        else: target = dec.replace("_", "")
        if "quot" in note and corr and corr.group(1) == "quot": target = "quod"
        st = linestart[(page, ln)]; hit = None
        for i in range(st, len(s) - len(dec) + 1):
            if (page, i) in used: continue
            if "".join(x["c"] for x in s[i:i + len(dec)]) == dec and s[i]["start"] and (i + len(dec) == len(s) or s[i + len(dec)]["start"]):
                hit = i; break
        if hit is None: miss.append((page, ln, n, dec)); continue
        used.add((page, hit)); seq = s[hit:hit + len(dec)]
        if target is None: idx = list(range(len(dec)))
        else:
            idx = []
            for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, dec, target, autojunk=False).get_opcodes():
                if op in ("replace", "delete"): idx += range(a1, a2)
                elif op == "insert": idx += [k for k in (a1 - 1, a1) if 0 <= k < len(dec)]
            if "_" in dec: idx += [k for k, c in enumerate(dec) if c == "_"]
        mark = "N" if target is None or "_" in dec else "E"
        for k in sorted(set(idx)):
            x = seq[k]; toks = [r for r in rows if r[0] == page and r[1] == x["L"]][0][2].split()
            occ = sum(1 for t in toks[:x["ti"] + 1] if t == toks[x["ti"]])
            sl.append([page, x["L"], toks[x["ti"]], str(occ), str(x["ti"]), x["c"], mark, f"note {n}: {w} = decoded {dec} -> {target if target is not None else '(no sense)'}"])
open(f"{W}/slips_H.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tdecoded_letter\tjudge_mark\twhy\n" + "\n".join("\t".join(x) for x in sl) + "\n")
print(len(sl), "slip signs tied;", sum(1 for x in sl if x[6] == "E"), "E,", sum(1 for x in sl if x[6] == "N"), "N; notes not found:", miss)
