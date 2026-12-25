"""Apply key.tsv to every */transcription.txt. Capital = unsure sign; F = the sign for f or h; # ~ [OVAL] [HOOK] = no value.
Run: python replay.py [--write]"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["sign"]: r["value"] for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}


def line(s):
    s = re.sub(r"\((?!\d).*\)$", "", re.sub(r"\s{2,}\(.*\)$", "", s)); s = re.sub(r"\[struck[^\]]*\]", "", s); o = ""
    for x in re.findall(r"\{[^}]*\}|\S+", s):
        if x[0] == "{": o += f" {x} "; continue
        if x in ",.;": o += x + " "; continue
        d = x.endswith("?"); y = x[:-1] if d else x; v = KEY[y]
        if not v: v = y if y in "#~" else f"[{y}]"
        o += v.upper() if d else v
    return " ".join(o.split())


for p in sorted(H.glob("*/transcription.txt")):
    rows = [l.split(" ", 1) for l in p.read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
    txt = "\n".join(f"{a} {line(b)}" for a, b in rows)
    if "--write" in sys.argv: (p.parent / "decryption.txt").write_text(txt + "\n", encoding="utf-8")
    else: print(p.parent.name + "\n" + txt + "\n")
