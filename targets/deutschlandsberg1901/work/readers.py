"""Parse the blind readers' files in ../readers. Running-text readers: A.txt, B.txt, C.txt.
Cut-out readers: D.tsv, E.tsv."""
import re, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def split_signs(s):
    """Split on spaces that are outside {...} and (...)."""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch in "{(": depth += 1
        if ch in "})": depth -= 1
        if ch == " " and depth == 0:
            if cur: out.append(cur); cur = ""
        else: cur += ch
    if cur: out.append(cur)
    return out

def options(tok):
    """'{a|b}' -> [a, b]; 'a' -> [a]. X(...) descriptions are reduced to 'X'."""
    tok = tok.strip()
    opts = tok[1:-1].split("|") if tok.startswith("{") else [tok]
    return [("X" if o.strip().startswith("X(") else o.strip()) for o in opts]

def running(reader):
    """-> list of 4 lines; a line is a list of words; a word is a list of option-lists."""
    lines = []
    for ln in open(os.path.join(HERE, "readers", reader + ".txt"), encoding="utf-8"):
        m = re.match(r"R([1-4]):\s*(.*)$", ln.strip())
        if m:
            lines.append([[options(t) for t in split_signs(w)] for w in m.group(2).split(" / ")])
    assert len(lines) == 4, (reader, len(lines))
    return lines

def cutouts(reader):
    """-> dict id -> dict(shape=[...], dots=[...], where, note)"""
    out = {}
    for ln in open(os.path.join(HERE, "readers", reader + ".tsv"), encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 3 or not re.match(r"\d\.\d\d", p[0]): continue
        p += [""] * (5 - len(p))
        out[p[0]] = dict(shape=options(p[1]), dots=options(p[2]), where=p[3], note=p[4])
    return out

if __name__ == "__main__":
    import sys
    R = {r: running(r) for r in sys.argv[1:]}
    names = list(R)
    for li in range(4):
        print("line", li + 1, {r: (len(R[r][li]), sum(len(w) for w in R[r][li])) for r in names})
        flat = {r: [s for w in R[r][li] for s in w] for r in names}
        n = min(len(f) for f in flat.values())
        if len({len(f) for f in flat.values()}) > 1: print("   LENGTHS DIFFER", {r: len(flat[r]) for r in names})
        for i in range(n):
            firsts = {r: flat[r][i][0] for r in names}
            if len(set(firsts.values())) > 1 or any(len(flat[r][i]) > 1 for r in names):
                print("  ", i + 1, {r: "|".join(flat[r][i]) for r in names})
        print("   word lengths", {r: [len(w) for w in R[r][li]] for r in names})
