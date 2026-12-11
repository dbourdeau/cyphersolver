"""common.py: shared loaders for the sign recheck (read-only on /home/claude/gsp)."""
import csv, json, os, re, glob
G = "/home/claude/gsp"
SECS = ["D", "E", "F", "G", "H", "I", "J", "M", "N", "P1", "P2", "P3", "P4", "P5"]
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
P1FILE = {"D": "ref/BLIND.tsv", "G": "ref/BLIND.tsv", "H": "ref/BLIND.tsv", "M": "ref/BLIND.tsv", "N": "ref/BLIND.tsv",
          "E": "first_pass/BLIND.tsv", "F": "first_pass/BLIND.tsv", "I": "first_pass/BLIND.tsv", "J": "first_pass/BLIND.tsv"}
for p in ["P1", "P2", "P3", "P4", "P5"]: P1FILE[p] = f"ref/BLIND_{p}_pass1.tsv"

def issep(x): return x in (",", ".", ";", ":", "=", "=?", "#") or x.startswith("{") or x.startswith("[")

def base(t): return t[:-1] if t.endswith("?") else t

def load_tokens(path):
    T = {}
    for i, l in enumerate(open(path, encoding="utf-8")):
        if i == 0 or not l.strip(): continue
        f = l.rstrip("\n").split("\t")
        if len(f) > 2: T[(f[0].strip(), f[1].strip())] = TOK.findall(f[2])
    return T

def pass1(s): return load_tokens(f"{G}/{s}/{P1FILE[s]}")
def pass2(s): return load_tokens(f"{G}/{s}/BLIND_{s}_pass2.tsv")

def tsv(path):
    L = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8") if l.strip()]
    h = L[0]; return [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in L[1:]]

def image_check(s):
    """rows with page, line, idx (pass-1 token index), old, new, cls, note, crop"""
    R = tsv(f"{G}/{s}/IMAGE_CHECK_{s}.tsv"); P1 = pass1(s)
    if s in ("E", "F", "I", "J"):   # idx counts lettered signs only: map to the raw token index
        for r in R:
            t = P1.get((r["page"], r["line"]), []); raw = [k for k, x in enumerate(t) if not issep(x)]
            i = int(r["idx"]) if r["idx"].isdigit() else None
            r["idx"] = raw[i] if i is not None and i < len(raw) else ""
    elif "tok_index" in R[0]:
        for r in R: r["idx"] = r["tok_index"]
    else:
        C = tsv(f"{G}/{s}/CHECK_DRAFT.tsv") if os.path.exists(f"{G}/{s}/CHECK_DRAFT.tsv") else []
        if len(C) == len(R) and all((r["page"], r["line"], r["new"]) == (c["page"], c["line"], c["new"]) for r, c in zip(R, C)):
            for r, c in zip(R, C): r["idx"] = c["tok_index"]
        else:   # occ-th token of the old label in the pass-1 line
            for r in R:
                t = P1.get((r["page"], r["line"]), []); ob = base(r["old"].split()[0]) if r["old"] else ""
                c = [k for k, x in enumerate(t) if base(x) == ob]; o = int(r["occ"]) if r["occ"].isdigit() else 0
                r["idx"] = str(c[o - 1]) if 0 < o <= len(c) else ""
    out = []
    for r in R:
        out.append(dict(sec=s, page=r["page"], line=r["line"], idx=int(r["idx"]) if str(r["idx"]).lstrip("-").isdigit() else None,
                        old=r["old"], new=r["new"], cls=r["class"], note=r["note"], crop=r.get("crop", "")))
    return out

def crops(s):
    """file -> list of (scan, x, y, w, h, content)"""
    L = [l.rstrip("\n").split("\t") for l in open(f"{G}/{s}/CROPS_{s}.tsv", encoding="utf-8") if l.strip()][1:]
    D = {}
    for f in L:
        if len(f) < 5 or f[0].startswith("#"): continue
        fn = os.path.basename(f[0]); scan = f[3]; reg = f[4]
        m = re.match(r"^(\d+),(\d+),(\d+),(\d+)$", reg)
        if not m: continue
        content = f[5] if len(f) > 5 and not f[5].startswith("http") else (f[6] if len(f) > 6 else "")
        D.setdefault(fn, []).append((scan, *map(int, m.groups()), content))
    return D

def pages_scans(s):
    """page -> scan, by pass-2 page order zipped with the scans in FETCH_LOG (checked against crop names)."""
    pages = []
    for l in open(f"{G}/{s}/BLIND_{s}_pass2.tsv", encoding="utf-8").read().split("\n")[1:]:
        f = l.split("\t")
        if len(f) > 1 and f[0].strip() and f[0].strip() not in pages: pages.append(f[0].strip())
    log = open(f"{G}/{s}/FETCH_LOG.txt").read()
    scans = sorted(set(re.findall(r"b19695561_(\d{4})", log)) | set(re.findall(r"full(\d{4})\.jpg", log)) | set(re.findall(r"\b(0\d{3})\b", log)))
    return pages, scans

def geometry(s):
    """(page, line) -> dict(scan, y, xl, xr, src). Line centre y and the text block's x range on the full-size scan."""
    pages, scans = pages_scans(s); out = {}
    CR = crops(s)
    # strips listed in CROPS with 'p.<page> L<nn>' content: y centre = y + h/2, x range = region
    strip = {}
    for fn, regs in CR.items():
        for scan, x, y, w, h, content in regs:
            m = re.match(r"p\.(\S+) (L\d+)", content or "")
            if m and w > 1000: strip[(m.group(1), m.group(2))] = (scan, y + h // 2, x, x + w)
    if os.path.exists(f"{G}/{s}/linemap.json") and s not in ("E", "F", "J"):
        M = json.load(open(f"{G}/{s}/linemap.json"))
        for scan in sorted(M):
            m = M[scan]; pg = m.get("page") or (pages[scans.index(scan)] if len(pages) == len(scans) else pages[sorted(M).index(scan)])
            xl, xr = m.get("frame") or m.get("x")
            for i, y in enumerate(m["centres"]):
                out[(pg, "L%02d" % (i + 1))] = dict(scan=scan, y=int(y), xl=int(xl), xr=int(xr), src="linemap")
    elif s == "I":
        M = json.load(open(f"{G}/I/linemap_I.json"))
        for scan, m in M.items():
            for L, y in m["lines"].items():
                out[(m["page"], L)] = dict(scan=scan, y=int(y), xl=int(m["x0"]), xr=int(m["x1"]), src="linemap_I")
    else:
        for (pg, L), (scan, y, xl, xr) in strip.items():
            out[(pg, L)] = dict(scan=scan, y=y, xl=xl, xr=xr, src="crops_strip")
        for pg, scan in zip(pages, scans):
            f = f"{G}/{s}/tmp/centres_{pg}.json"
            if os.path.exists(f):
                xs = [v for (p2, L), v in strip.items() if p2 == pg]
                if not xs: continue
                xl = min(v[2] for v in xs); xr = max(v[3] for v in xs)
                for L, y in json.load(open(f)).items():
                    if (pg, L) not in out: out[(pg, L)] = dict(scan=scan, y=int(y), xl=xl, xr=xr, src="centres_json")
    return out

KEY = {}
for _l in open(f"{G}/P1/key_v3_1/key_v3.tsv", encoding="utf-8"):
    if _l.startswith("#") or _l.startswith("letter") or not _l.strip(): continue
    _f = _l.rstrip("\n").split("\t"); KEY[_f[1]] = _f[0]

def decode_lines(s):
    """(page, line) -> list of decoded words (pass-2, key_v3.1) and list of per-sign 'label:letter[:rule]'"""
    D = {}
    for r in tsv(f"{G}/{s}/{s}_pass2_v31.tsv"):
        D[(r["page"], r["line"])] = (r["letters"].split(), r["signs"].split())
    return D

def body_lines(s):
    B = {}
    for m in re.finditer(r"^`(\S+)\.(\d+)` (.*?)\s*$", open(f"{G}/{s}/reading_{s}_pass2_body.md", encoding="utf-8").read(), re.M):
        B[(m.group(1), "L" + m.group(2))] = [w for w in m.group(3).split() if not w.startswith("{")]
    return B

def is_hole(w): return w.startswith("<") or w.endswith("?") or w == "[?]"

def word_no(toks, idx):
    """word number of token idx in a token line (words split at , . ; : as decode_v3 does); None if idx is a separator"""
    n, cur = 0, False
    for k, t in enumerate(toks):
        if t in (",", ".", ";", ":"):
            if cur: n += 1
            cur = False; continue
        if k == idx: return n
        if not issep(t): cur = True
    return None
