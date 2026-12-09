"""select_signcheck.py v1.0 (5 Dec 2026): draws the items of the blind sign recheck (PREREG_SIGNCHECK v1.0 section 3).
python3 -I select_signcheck.py <out.tsv> [--pools]   Reads /home/claude/gsp/<sec>/ only. Deterministic: seed 20261205."""
import sys, collections, random
sys.path.insert(0, "/home/claude/signcheck/scripts")
from common import *
SEED = 20261205
MAIN = ["D", "E", "F", "H", "M", "N", "P1", "P2", "P3", "P4", "P5"]
# call: (letter, disputed label, sections, same-letter control labels in preference order, [(confused letter, label)])
CALLS = [
    ("z", "ZH", MAIN, ["ZH", "EPS", "ZX"], [("d", "DQ"), ("r", "4R")]),
    ("y", "II", MAIN, ["II", "UPA"], [("m", "STAR"), ("n", "H")]),
    ("q", "QQ", MAIN, ["QQ", "VQ"], [("p", "SEVENX")]),
    ("k", "OAR", MAIN + ["G", "I", "J"], ["OAR", "HRT"], [("g", "ARW"), ("l", "OL")]),
    ("x", "4X", MAIN + ["G", "I", "J"], ["4X", "LX"], [("l", "4L")]),
    ("u", "4U", MAIN, ["4U", "PHI"], [("r", "4R"), ("l", "4L")]),
    ("p", "SEVENX", MAIN, ["SEVENX", "PST"], [("e", "SEVEN")]),
    ("s", "S3", MAIN, ["S3"], [("f", "MM")]),
]
N_DISP, ALL_IF, N_CTRL = 20, 24, 6

def alloc(sizes, n):
    """1 to every non-empty stratum, the rest by largest remainder in proportion to size, capped by size"""
    keys = [k for k in sizes if sizes[k] > 0]
    if len(keys) > n:   # more strata than items: the n largest strata (ties by name), one each
        keys = sorted(keys, key=lambda k: (-sizes[k], k))[:n]; sizes = {k: sizes[k] for k in keys}
    if sum(sizes[k] for k in keys) <= n: return {k: sizes[k] for k in keys}
    a = {k: 1 for k in keys}; left = n - len(keys); tot = sum(sizes[k] for k in keys)
    while left > 0:
        q = {k: sizes[k] * (n - len(keys)) / tot - (a[k] - 1) for k in keys if a[k] < sizes[k]}
        k = max(q, key=lambda k: (q[k], sizes[k], k)); a[k] += 1; left -= 1
    return a

DATA = {}
def sec_data(s):
    if s not in DATA:
        DATA[s] = dict(P1=pass1(s), P2=pass2(s), IC=image_check(s), D=decode_lines(s), B=body_lines(s), GEO=geometry(s))
    return DATA[s]

def sign_letter(d, page, line, idx, toks):
    j = sum(1 for t in toks[:idx] if not issep(t))
    sg = d["D"].get((page, line), ([], []))[1]
    return sg[j] if j < len(sg) else ""

def word_of(d, page, line, idx, toks):
    w = word_no(toks, idx); ws = d["D"].get((page, line), ([], []))[0]
    return ws[w] if w is not None and w < len(ws) else ""

def read_status(d, page, line, word, strict=False):
    """strict (controls): the decoded word stands unmarked in the reading line itself, as one word ('read'), else 'no'.
    lenient (disputed signs): find the decoded word (without '=') as a substring of the reading text of the line and the line
    before it (run-on words and word joins); 'hole' if any reading word it overlaps is marked (<..>, ..?, [?]), else 'read';
    'not found' if it is not there."""
    w0 = word.strip("=")
    cur = d["B"].get((page, line), [])
    if strict:
        return "read" if any(b == w0 for b in cur if not is_hole(b)) or (word.endswith("=") and any(b.startswith(w0) and not is_hole(b) for b in cur[-1:])) else "no"
    L = int(line[1:]); prev = d["B"].get((page, "L%02d" % (L - 1)), [])
    for words in (cur, prev + cur):
        txt, spans = "", []
        for b in words:
            c = re.sub(r"[<>?\[\]]", "", b); spans.append((len(txt), len(txt) + len(c), is_hole(b))); txt += c
        k = txt.find(w0) if w0 else -1
        if k >= 0:
            hit = [h for a, e, h in spans if a < k + len(w0) and e > k]
            return "hole" if any(hit) else "read"
    return "not found"

def disputed_pool(call):
    letter, lab, secs = call[0], call[1], call[2]; out = []
    for s in secs:
        d = sec_data(s)
        for r in d["IC"]:
            if r["new"] == lab and base(r["old"]) != lab and "changed" in r["cls"] and r["idx"] is not None:
                if (r["page"], r["line"]) not in d["GEO"]: continue
                t2 = d["P2"].get((r["page"], r["line"]), []); t1 = d["P1"][(r["page"], r["line"])]
                # pass-2 index of the sign: same index if the line kept its length, else the occurrence of the new label
                i2 = r["idx"] if len(t1) == len(t2) and base(t2[r["idx"]]) == lab else None
                if i2 is None:
                    k1 = sum(1 for t in t1[:r["idx"]] if not issep(t)); cand = [k for k, t in enumerate(t2) if base(t) == lab]
                    i2 = min(cand, key=lambda k: abs(sum(1 for t in t2[:k] if not issep(t)) - k1)) if cand else None
                if i2 is None: continue
                word = word_of(d, r["page"], r["line"], i2, t2)
                out.append(dict(sec=s, page=r["page"], line=r["line"], idx=r["idx"], old=r["old"], new=lab, cls=r["cls"],
                                word=word, read=read_status(d, r["page"], r["line"], word), sign=sign_letter(d, r["page"], r["line"], i2, t2),
                                crop=r["crop"]))
    return sorted(out, key=lambda x: (MAIN.index(x["sec"]) if x["sec"] in MAIN else 99, x["sec"], int(re.sub(r"\D", "", x["page"])), x["page"], x["line"], x["idx"]))

def secure_pool(secs, labels, letter):
    out = []
    for s in secs:
        d = sec_data(s); named = collections.defaultdict(set)
        for r in d["IC"]:
            for t in (r["old"] + " " + r["new"]).split(): named[(r["page"], r["line"])].add(base(t))
        for (page, line), t2 in d["P2"].items():
            t1 = d["P1"].get((page, line))
            if t1 is None or len(t1) != len(t2) or (page, line) not in d["GEO"]: continue
            for i, t in enumerate(t2):
                if t not in labels or t1[i] != t: continue          # same label in both passes, no '?'
                if t in named[(page, line)]: continue                  # no image-check row on the line names the label
                sl = sign_letter(d, page, line, i, t2)
                if sl != f"{t}:{letter}": continue                     # decoded to the letter, no rule
                word = word_of(d, page, line, i, t2)
                if not word or "<" in word or read_status(d, page, line, word, strict=True) != "read": continue
                out.append(dict(sec=s, page=page, line=line, idx=i, old=t, new=t, cls="secure", word=word, read="read", sign=sl, crop=""))
    return sorted(out, key=lambda x: (x["sec"], int(re.sub(r"\D", "", x["page"])), x["page"], x["line"], x["idx"]))

def draw(pool, n, rng, weights=None):
    by = collections.defaultdict(list)
    for x in pool: by[x["sec"]].append(x)
    if weights:   # controls: in proportion to the disputed draw, capped by pool, shortfall from the other sections
        a = alloc({s: weights.get(s, 0) for s in by}, n) if any(weights.get(s, 0) for s in by) else {}
        a = {s: min(v, len(by[s])) for s, v in a.items()}
    else:
        a = alloc({s: len(v) for s, v in by.items()}, n)
    got = []
    for s in sorted(a): got += rng.sample(by[s], a[s])
    short = min(n, len(pool)) - len(got)
    if short > 0:
        rest = [x for x in pool if x not in got]; got += rng.sample(rest, short)
    return got

def main():
    out = sys.argv[1]; pools_only = "--pools" in sys.argv; rows = []
    for ci, call in enumerate(CALLS):
        letter, lab, secs, same, conf = call
        rng = random.Random(SEED * 100 + ci)
        dp = disputed_pool(call)
        dsel = dp if len(dp) <= ALL_IF else draw(dp, N_DISP, rng)
        w = collections.Counter(x["sec"] for x in dsel); dsecs = sorted(w)
        print(f"call {letter} ({lab}): disputed pool {len(dp)} {dict(collections.Counter(x['sec'] for x in dp))}; drawn {len(dsel)} {dict(w)}")
        for x in dsel: x.update(call=letter, role="disputed", truth=letter)
        sel = list(dsel)
        # same-letter controls: the same form first; other forms of the letter only to make up the number
        sp = []
        for L in same:
            p = secure_pool(dsecs, {L}, letter)
            if len(p) < N_CTRL: p = secure_pool(MAIN, {L}, letter)   # fallback: the same form from any main section
            print(f"   same-letter pool {L}: {len(p)} {dict(collections.Counter(x['sec'] for x in p))}")
            sp.append(p)
        got = []
        for p in sp:
            if len(got) >= N_CTRL: break
            got += draw(p, N_CTRL - len(got), rng, w)
        for x in got: x.update(call=letter, role="control-same", truth=letter)
        sel += got
        for cl, L in conf:
            p = secure_pool(dsecs, {L}, cl)
            if len(p) < N_CTRL: p = secure_pool(MAIN, {L}, cl)       # fallback: any main section
            print(f"   confused-letter pool {cl} {L}: {len(p)} {dict(collections.Counter(x['sec'] for x in p))}")
            g = draw(p, N_CTRL, rng, w)
            for x in g: x.update(call=letter, role="control-rival", truth=cl)
            sel += g
        print(f"   selected {len(sel)}: disputed {len(dsel)}, same {len(got)}, rival {len(sel) - len(dsel) - len(got)}")
        rows += sel
    if pools_only: return
    cols = ["call", "role", "truth", "sec", "page", "line", "idx", "old", "new", "cls", "sign", "word", "read", "crop"]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\t".join(["item"] + cols) + "\n")
        for n, x in enumerate(rows, 1): f.write("\t".join([f"S{n:03d}"] + [str(x[c]) for c in cols]) + "\n")
    print("wrote", out, len(rows), "rows")
main()
