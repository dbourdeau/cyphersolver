#!/usr/bin/env python3
"""Decode transcription.txt with key.tsv and compare with reading_nl.md.
Usage: python3 targets/maastricht1672/decode.py [--check]"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent

def load_key():
    alph, codes = "", {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip(): continue
        sym, kind, val = ln.split("\t")[:3]
        if kind == "alphabet": alph = val
        elif kind == "code": codes[sym] = val
    return alph, codes

def fold(s):
    return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u").replace("j", "i")

def run(check=False):
    alph, codes = load_key()
    rows = []
    cur_set = None
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"): continue
        lid, nset, tok, note = (ln.split("\t") + ["", "", "", ""])[:4]
        if nset: cur_set = nset
        rows.append((lid, nset, cur_set, tok))
    rd = (HERE / "reading_nl.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    rwords = re.findall(r"\*([^*]+)\*", rd)
    assert len(rows) == len(rwords), f"{len(rows)} vs {len(rwords)}"
    out = ["# line\tsetting\ttokens\tdecoded\treading\tstatus"]
    good = 0
    for (lid, nset, aset, tok), rw in zip(rows, rwords):
        if tok.isdigit() and int(tok) >= 100:
            dec = codes[tok]
        else:
            parts = tok.split(",")
            s = alph.index(aset.lower().replace("v", "u").replace("j", "i"))
            ch = []
            for p in parts:
                if p.isalpha():
                    ch.append(p.lower().replace("v", "u").replace("j", "i"))
                else:
                    n = int(p)
                    ch.append(alph[(s + (n - 25)) % 24] if 25 <= n <= 96 else f"[{n}]")
            dec = "".join(ch)
        is_hole = rw.startswith("[") and rw.endswith("]")
        ok = (not is_hole) and (fold(dec) == fold(rw))
        if ok: good += 1
        elif not is_hole:
            raise SystemExit(f"MISMATCH {lid} {tok}: dec={dec!r} read={rw!r}")
        out.append(f"{lid}\t{nset}\t{tok}\t{dec}\t{rw}\t{'read' if ok else 'hole'}")
    if not check:
        with open(HERE / "decryption.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
    print(f"maastricht1672: {good} of {len(rows)} cipher words ({good/len(rows):.4f})")
    if check and (good != 59 or len(rows) != 64):
        sys.exit(1)

if __name__ == "__main__":
    run(check="--check" in sys.argv)
