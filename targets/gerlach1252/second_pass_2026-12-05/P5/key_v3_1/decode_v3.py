"""decode_v3.py: decode blind label rows with key_v3.1 (key_v2 letter table + rules R1, R3, R4, R5; R2 dropped).

Usage: python3 -I decode_v3.py <BATCH> <BLIND.tsv> <out.tsv> [--v2]
  BATCH: the blind reader's batch letter (D..O); rules R3-R5 apply only to their named batches.
  --v2: no rules (plain key_v2 lookup), for comparison.
Output: page, line, v-letters per word (space separated, '=' kept at a run-on end), and per sign: label, letter, rule.
Checks key_v3.tsv and key_v3_rules.tsv against FREEZE_key_v3.txt (md5) and refuses on mismatch.
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
fz = open(os.path.join(HERE, "FREEZE_key_v3.txt")).read()
for fn in ("key_v3.tsv", "key_v3_rules.tsv", "decode_v3.py"):
    m = re.search(r"^([0-9a-f]{32})\s+%s$" % re.escape(fn), fz, re.M)
    h = hashlib.md5(open(os.path.join(HERE, fn), "rb").read()).hexdigest()
    if not m or m.group(1) != h:
        sys.exit(f"{fn} md5 {h} does not match FREEZE_key_v3.txt: refusing")

KEY = {}
for l in open(os.path.join(HERE, "key_v3.tsv"), encoding="utf-8"):
    if l.startswith("#") or not l.strip():
        continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter":
        KEY[f[1]] = f[0]

batch, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
V2 = "--v2" in sys.argv
U = {"PHI", "4U"}
NM = {"H", "X", "HASH", "STAR"}
HK = {"C", "PLUS", "HRT", "OAR", "ARW"}

rows = []
for i, l in enumerate(open(src, encoding="utf-8")):
    if i == 0 or not l.strip():
        continue
    r = l.rstrip("\n").split("\t") + [""] * 5
    rows.append((r[0].strip(), r[1].strip(), r[2]))

# flat token stream with row index, so 'next sign in the same word' can cross a line-end '='
stream = []
for ri, (pg, ln, toks) in enumerate(rows):
    for t in re.findall(r"\{[^}]*\}|\[[^\]]*\]|\S+", toks):
        stream.append((ri, t))


def base(t):
    return t[:-1] if t.endswith("?") else t


def relabel(lab):
    """batch reader rules that rename a label outright (R3, R4)."""
    if V2:
        return lab, ""
    if batch == "F" and lab == "4R":
        return "4U", "R3"
    if batch in ("F", "H") and lab == "MM":
        return "S3", "R4"
    return lab, ""


def next_sign(k):
    """label of the next lettered sign in the same word, or None."""
    j = k + 1
    while j < len(stream):
        t = stream[j][1]
        if t == ",":
            return None
        if t in ("=", ".", ";", ":") or t.startswith("{") or t.startswith("[") or t == "#":
            if t in (".", ";", ":"):
                return None
            j += 1
            continue
        b = base(t)
        if b in KEY:
            return relabel(b)[0]
        return None
    return None


out = {}
for k, (ri, t) in enumerate(stream):
    b = base(t)
    if b not in KEY:
        out.setdefault(ri, []).append((t, None, ""))
        continue
    lab, rule = relabel(b)
    letter = KEY[lab]
    if not V2:
        nx = next_sign(k)
        if b == "QQ" and (nx is None or nx not in U):
            letter, rule = "w", "R1"
        elif False and b == "ARW" and nx in NM:  # R2 dropped in key_v3.1 (failed the fresh-page test)
            letter, rule = "de", "R2"
        elif batch == "N" and b == "FE" and (nx is None or nx not in HK):
            letter, rule = "r", "R5"
    out.setdefault(ri, []).append((t, letter, rule))

with open(dst, "w", encoding="utf-8") as f:
    f.write("page\tline\tletters\tsigns\n")
    for ri, (pg, ln, toks) in enumerate(rows):
        words, cur, sig = [], "", []
        for t, letter, rule in out.get(ri, []):
            if t == ",":
                words.append(cur); cur = ""
            elif letter is None:
                if t == "=":
                    cur += "="
                elif t == "#":
                    cur += "#"
                elif t.startswith("{") or t.startswith("[") or t in (".", ";", ":"):
                    cur += t if t.startswith("{") or t.startswith("[") else " "
                else:
                    cur += "<%s>" % t
            else:
                cur += letter
                sig.append(f"{t}:{letter}" + (f":{rule}" if rule else ""))
        words.append(cur)
        f.write(f"{pg}\t{ln}\t{' '.join(w for w in words if w)}\t{' '.join(sig)}\n")
print("wrote", dst, "(v2 plain)" if V2 else "(key_v3 rules)")
