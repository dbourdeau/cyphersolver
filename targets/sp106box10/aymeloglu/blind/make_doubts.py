#!/usr/bin/env python3
"""Rebuild ../doubts.tsv from the three blind readings: every place where a reader gave a digit
that ../transcription.txt does not carry. `--check` exits non-zero if doubts.tsv is stale."""
import difflib, re, sys
from pathlib import Path

HERE = Path(__file__).parent
HEAD = ("# Places where a blind reader gave a digit that transcription.txt does not carry: the frozen text kept the majority reading\n"
        "# and dropped the alternative. token = position among the number tokens of the row. A word over one of these counts as probable.\n"
        "# Raised endings are not compared. - means the reader had no group there.\n"
        "letter\tline\ttoken\tfrozen\treader\tread\n")


def load(p):
    d, cur = {}, None
    for l in (HERE / p).read_text().splitlines():
        if l.startswith("## "):
            cur = l[3:].strip()
        elif l.startswith("D:") and cur and cur != "NOTES":
            d[cur] = l[2:].strip()
    return d


def toks(s):
    s = re.sub(r'"[^"]*"', " ", s)
    return [re.sub(r"^\^\^(\S+)$", r"(\1)", t) for t in s.split() if re.search(r"[\d?]", t)]


def alts(t):
    t = t.strip("()~").split("^")[0]
    m = re.fullmatch(r"\{([^}]*)\}", t)
    if m:
        return set(m.group(1).split("/"))
    res = {""}
    for p in re.split(r"(\{[^}]*\})", t):
        res = {a + b for a in res for b in (p[1:-1].split("/") if p.startswith("{") else [p])}
    return res


def prim(t):
    return re.sub(r"\{([^/}]*)[^}]*\}", r"\1", t.strip("()~").split("^")[0])


def key(r):
    letter, line = r[0].split()
    return (letter, letter == "r664" and line[0] != "U", int(line[1:]), r[1])


def main():
    fro = {}
    for l in (HERE.parent / "transcription.txt").read_text().splitlines():
        if not l.startswith("#"):
            k, row = l.split("\t")
            fro[k] = toks(row)
    rows = []
    for name in ("T1", "T2", "T3"):
        R = load(name + ".txt")
        for k, ft in fro.items():
            if k not in R:
                continue
            rt = toks(R[k])
            sm = difflib.SequenceMatcher(None, [prim(x) for x in ft], [prim(x) for x in rt], autojunk=False)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op == "insert":
                    continue
                for n, i in enumerate(range(i1, i2)):
                    if ft[i].startswith("~"):
                        continue
                    if op == "delete" or j1 + n >= j2:
                        rows.append((k, i + 1, ft[i], name, "-"))
                    elif not alts(rt[j1 + n]) <= alts(ft[i]):
                        rows.append((k, i + 1, ft[i], name, rt[j1 + n]))
    rows.sort(key=key)
    text = HEAD + "".join(f"{k.split()[0]}\t{k.split()[1]}\t{i}\t{f}\t{n}\t{r}\n" for k, i, f, n, r in rows)
    out = HERE.parent / "doubts.tsv"
    if "--check" in sys.argv:
        if out.read_text() != text:
            sys.exit("doubts.tsv is stale: run blind/make_doubts.py")
    else:
        out.write_text(text)
    print(len(rows), "doubts")


if __name__ == "__main__":
    main()
