"""Six-reader consensus for the Fraser 1765 cipher postscript (round 3, 17 Nov 2026), adapted from consensus_four.py
(copied unchanged from output/fraser1765_final_2026-11-17/scripts/consensus.py).

Reads data/six_readings.txt; writes data/six_units.tsv, data/six_words.tsv and data/six_summary.txt.
Rule (fixed in PLAN.md before the round-3 readers started): a unit is SURE when at least four of the six readers
give the same first choice and at most one of four such readers marks it doubtful (equivalently: at least four give
it and at least three of those give it unmarked); otherwise DOUBTFUL. The key is used only to decode, never to choose a reading.
A word is READ when every unit is sure and the mechanical decode is in its 'accept' field; [sense] when every unit is
sure but the decode differs; {sense} when any unit is doubtful.
Run: python3 -I consensus.py <output folder>
"""
import sys, re, collections, os

OUT = sys.argv[1]
PAIRS = "AQ BW CG DX EV FY HO IN KS LU MT PR".split()
KEY = {}
for p in PAIRS:
    a, b = p.lower(); KEY[a] = b; KEY[b] = a
READERS = ["SA", "SB", "VA", "VB", "E", "F"]


def dec(s):
    return "".join(KEY.get(c, "?") for c in s)


def enc(s):  # plain -> cipher (reciprocal key), used only to describe disagreements after classification
    return "".join(KEY.get(c, "?") for c in s)


def parse_unit(tok):
    tok = tok.lower().replace("j", "i")
    if tok == "-":
        return ("-", False, ["-"])
    if tok.startswith("["):
        alts = tok[1:-1].split("/")
        return (alts[0], True, alts)
    return (tok, False, [tok])


rows = []
for ln in open(os.path.join(OUT, "data/six_readings.txt")):
    if ln.startswith("#") or not ln.strip():
        continue
    f = ln.rstrip("\n").split("|")
    slot, where, readings, sense, accept = int(f[0]), f[1], f[2:8], f[8], f[9]
    units = [[parse_unit(t) for t in r.split()] for r in readings]
    n = len(units[0])
    assert all(len(u) == n for u in units), (slot, [len(u) for u in units])
    rows.append(dict(slot=slot, where=where, units=units, sense=sense, accept=accept.split(",")))

unit_lines = ["slot\twhere\tunit\tSA\tSB\tVA\tVB\tE\tF\tstatus\treading"]
word_lines = ["slot\twhere\tsix readings (SA|SB|VA|VB|E|F)\tconsensus\tmechanical\tclass\tmark\tsure units disagreeing with the sense"]
counts = collections.Counter()
attest = collections.Counter()      # (cipher letter, plain letter) in READ words
attest_all = collections.Counter()  # in all sure units of all words
diplo, mech_line, trans_line, cls_list = [], [], [], []
weak_read = 0
for r in rows:
    n = len(r["units"][0])
    cons, mech, status = [], [], []
    for i in range(n):
        rd = [r["units"][k][i] for k in range(6)]
        firsts = collections.Counter(x[0] for x in rd)
        unmarked = collections.Counter(x[0] for x in rd if not x[1])
        best, cnt = firsts.most_common(1)[0]
        sure = cnt >= 4 and unmarked[best] >= 3 and best != "-"
        if sure:
            cons.append(best); mech.append(dec(best)); status.append("S")
        else:
            order = [a for a, _ in firsts.most_common()]
            alts = []
            for x in rd:
                for a in x[2]:
                    if a not in alts and a != "?":
                        alts.append(a)
            alts = sorted(set(alts), key=lambda a: (-firsts.get(a, 0), alts.index(a)))
            cons.append("[" + "|".join(alts) + "]")
            mech.append("(" + "|".join(dec(a) if a not in ("-", "'") else a for a in alts) + ")")
            status.append("D")
        unit_lines.append("\t".join([str(r["slot"]), r["where"], str(i + 1)] +
                                    [("*" if x[1] else "") + "/".join(x[2]) for x in rd] +
                                    ["SURE" if sure else "DOUBTFUL", cons[-1]]))
    all_sure = all(s == "S" for s in status)
    mech_s = "".join(mech)
    if all_sure:
        plain = mech_s
        if plain in r["accept"]:
            cls, mark = "READ", plain
        else:
            cls, mark = "SURE-NOT-WORD", "[" + r["sense"] + "]"
    else:
        cls, mark = "DOUBTFUL", "{" + r["sense"] + "}"
    # weak count: every unit has >=3 equal first choices (marks ignored) and the decode is accepted
    wf = []
    ok = True
    for i in range(n):
        firsts = collections.Counter(r["units"][k][i][0] for k in range(6))
        b, c = firsts.most_common(1)[0]
        if c < 4 or b == "-":
            ok = False; break
        wf.append(b)
    if ok and dec("".join(wf)) in r["accept"]:
        weak_read += 1
    # sure units that disagree with the cipher the sense would need (description only, after classification)
    want = enc(r["accept"][0]) if r["accept"][0] not in ("i",) else "n"
    flat = []
    for i, s in enumerate(status):
        flat.append((cons[i], s))
    dis = []
    cons_letters = "".join(c if s == "S" else "?" for c, s in flat)
    if len(cons_letters) == len(want):
        for i, (c, s) in enumerate(flat):
            if s == "S" and c != want[i]:
                dis.append(f"unit {i+1}: sure '{c}' (= {dec(c)}), sense needs '{want[i]}' (= {dec(want[i])})")
    elif cls != "READ":
        dis.append(f"length differs from sense ({len(cons_letters)} units, sense needs {len(want)} letters)")
    counts[cls] += 1
    if cls == "READ":
        for c in "".join(cons):
            attest[(c, KEY[c])] += 1
    for (c, s) in flat:
        if s == "S":
            for ch in c:
                attest_all[(ch, KEY.get(ch, "?"))] += 1
    four = " | ".join(" ".join(("*" if x[1] else "") + x[0] for x in r["units"][k]) for k in range(6))
    word_lines.append("\t".join([str(r["slot"]), r["where"], four, "".join(cons), mech_s, cls, mark, "; ".join(dis)]))
    r.update(cls=cls, mark=mark, cons="".join(cons), mech=mech_s)

open(os.path.join(OUT, "data/six_units.tsv"), "w").write("\n".join(unit_lines) + "\n")
open(os.path.join(OUT, "data/six_words.tsv"), "w").write("\n".join(word_lines) + "\n")

# texts by line
def by_line(field):
    out, cur, curl = [], [], None
    for r in rows:
        l = r["where"].split(".")[0]
        if l != curl and cur:
            out.append(f"{curl}: " + " ".join(cur)); cur = []
        curl = l
        cur.append(r[field])
    out.append(f"{curl}: " + " ".join(cur))
    return "\n".join(out)

tot = len(rows)
s = []
s.append(f"cipher word slots: {tot}")
for k in ("READ", "SURE-NOT-WORD", "DOUBTFUL"):
    s.append(f"  {k}: {counts[k]}")
s.append(f"read share (READ / slots): {counts['READ']}/{tot} = {counts['READ']/tot:.3f}")
s.append(f"first-choice count (>=4 of 6 equal first choices per unit, marks ignored, decode accepted): {weak_read}/{tot} = {weak_read/tot:.3f}")
units_total = sum(len(r['units'][0]) for r in rows)
s.append("")
s.append("TRANSCRIPTION (consensus; [a|b] = doubtful unit, most frequent first choice first)")
s.append(by_line("cons"))
s.append("")
s.append("MECHANICAL DECODE with the frozen key ((x|y) = decodes of a doubtful unit's readings)")
s.append(by_line("mech"))
s.append("")
s.append("DIPLOMATIC READING (plain = READ; [w] = all letters sure, decode is not the word; {w} = readers disagree)")
s.append(by_line("mark"))
s.append("")
s.append("KEY ATTESTATIONS in READ words (cipher letter -> plain letter: count)")
for p in PAIRS:
    a, b = p.lower()
    s.append(f"  {p}: cipher {a}->{b} {attest[(a,b)]:3d}   cipher {b}->{a} {attest[(b,a)]:3d}")
s.append("KEY ATTESTATIONS in all sure units of all words (same layout)")
for p in PAIRS:
    a, b = p.lower()
    s.append(f"  {p}: cipher {a}->{b} {attest_all[(a,b)]:3d}   cipher {b}->{a} {attest_all[(b,a)]:3d}")
used = set(c for (c, _), n in attest.items() if n)
s.append("cipher letters never seen in READ words: " + "".join(sorted(set('abcdefghiklmnopqrstuvwxyz') - used)))
plain_used = set(p for (_, p), n in attest.items() if n)
s.append("plain letters never produced in READ words: " + "".join(sorted(set('abcdefghiklmnopqrstuvwxyz') - plain_used)))
open(os.path.join(OUT, "data/six_summary.txt"), "w").write("\n".join(s) + "\n")
print("\n".join(s))
