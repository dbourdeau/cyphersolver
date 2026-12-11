"""slips.py: collect the corrected slips of the batch readings (decoded form -> intended form) and tie each
changed letter to the blind sign label it came from.  Read-only on /home/claude/gerlach_next.

Usage: python3 -I slips.py <out.tsv> [--exclude pages.txt]
  pages.txt: one page label per line (e.g. 110, 100a) to leave out (held-out test pages and batch L).
Output rows: batch page line label decoded_letter intended dec_word int_word
"""
import re, sys, os, difflib, collections

BASE = "/home/claude/gerlach_next"
BATCHES = "DEFGHIJKLMNO"
KEY = {}
for l in open(os.path.join(BASE, "L", "key_frozen.tsv"), encoding="utf-8"):
    if l.startswith("#") or not l.strip():
        continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter":
        KEY[f[1]] = f[0]

out = sys.argv[1]
excl = set()
if "--exclude" in sys.argv:
    excl = {x.strip() for x in open(sys.argv[sys.argv.index("--exclude") + 1]) if x.strip()}


def page_streams(b):
    """page -> list of (letter, line, label) in reading order, letters only."""
    pages = collections.OrderedDict()
    for i, l in enumerate(open(os.path.join(BASE, b, "BLIND.tsv"), encoding="utf-8")):
        if i == 0 or not l.strip():
            continue
        r = l.rstrip("\n").split("\t") + [""] * 5
        page, ln, toks = r[0].strip(), r[1].strip(), r[2]
        st = pages.setdefault(page, [])
        for t in re.findall(r"\{[^}]*\}|\[[^\]]*\]|\S+", toks):
            lab = t[:-1] if t.endswith("?") else t
            if lab in KEY:
                st.append((KEY[lab], ln, t))
    return pages


def pairs(b):
    txt = open(os.path.join(BASE, b, "reading.md"), encoding="utf-8").read()
    res = []
    for sec in re.split(r"^## p\.? ?", txt, flags=re.M)[1:]:
        page = sec.split("\n", 1)[0].strip()
        # text corrections with footnote numbers: ⟨int⟩¹ or ⟨int⟩[1]
        sup = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
        foot = {}
        for m in re.finditer(r"⟨([^⟩]+)⟩(?:\[(\d+)\]|([⁰¹²³⁴⁵⁶⁷⁸⁹]+))", sec):
            n = m.group(2) or m.group(3).translate(sup)
            foot[n] = m.group(1)
        for l in sec.split("\n"):
            l = l.strip()
            m = re.match(r"- (\d+a?)\.(\d+) (\S+) → ⟨([^⟩]+)⟩", l)
            if m:
                res.append((page, "L%02d" % int(m.group(2)), m.group(3), m.group(4))); continue
            m = re.match(r"- (\d+a?)\.(\d+) (\S+): kept as decoded; the judge reads \"([^\"]+)\"", l)
            if m:
                res.append((page, "L%02d" % int(m.group(2)), m.group(3), m.group(4))); continue
            m = re.match(r"(\d+)\. ⟨([^⟩]+)⟩: decoded '([^']+)'", l)
            if m:
                res.append((page, "", m.group(3), m.group(2))); continue
            m = re.match(r"(\d+)\. '([^']+)' as decoded: .*Probable sense: ([^.;]+)", l)
            if m:
                res.append((page, "", m.group(2), m.group(3))); continue
            m = re.match(r"(\d+)\. ⟨([^⟩]+)⟩: decoded \*([^*]+)\*", l)
            if m:
                res.append((page, "", m.group(3), m.group(2))); continue
            m = re.match(r"(\d+)\. (\d+a?)\.(\d+) decoded \*([^*]+)\*\.?$", l)
            if m and m.group(1) in foot:
                res.append((page, "L%02d" % int(m.group(3)), m.group(4), foot[m.group(1)])); continue
            m = re.match(r"(\d+)\. (\d+a?)\.(\d+) \*([^*]+)\*:.*sense probably \*([^*]+)\*", l)
            if m:
                res.append((page, "L%02d" % int(m.group(3)), m.group(4), m.group(5))); continue
    return res


def letters(s):
    return re.sub(r"[^a-z]", "", s.lower())


rows, miss, tot = [], 0, 0
for b in BATCHES:
    st = page_streams(b)
    for page, ln, dec, it in pairs(b):
        if page in excl:
            continue
        tot += 1
        d, w = letters(dec), letters(it)
        s = st.get(page)
        if not s or not d or d == w:
            miss += 1; continue
        seq = "".join(x[0] for x in s)
        # occurrences; prefer one starting on the named line
        occ = [m.start() for m in re.finditer("(?=%s)" % re.escape(d), seq)]
        if not occ:
            miss += 1; continue
        pos = occ[0]
        if ln:
            on = [p for p in occ if s[p][1] == ln]
            if on:
                pos = on[0]
        sm = difflib.SequenceMatcher(None, d, w, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            if op == "replace" and i2 - i1 == j2 - j1:
                for k in range(i2 - i1):
                    lab = s[pos + i1 + k][2]
                    rows.append((b, page, s[pos + i1 + k][1], lab, d[i1 + k], w[j1 + k], d, w))
            elif op in ("replace", "delete"):
                labs = "+".join(s[pos + k][2] for k in range(i1, i2))
                rows.append((b, page, s[pos + i1][1], labs, d[i1:i2], w[j1:j2] or "-", d, w))
            # pure insertions (letter missing in decode) have no sign: skipped
with open(out, "w", encoding="utf-8") as f:
    f.write("batch\tpage\tline\tlabel\tdec\tint\tdec_word\tint_word\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print(f"pairs {tot}, not located {miss}, slip rows {len(rows)} -> {out}")
