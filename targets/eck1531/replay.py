"""Apply key.tsv to every */transcription.txt. Run: python replay.py [--write]"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["sign"]: r["value"] for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}


def line(s):
    o = ""
    for x in re.findall(r"<[^>]*>|\{[^}]*\}|.", s):
        o += "<…>" if x[0] == "<" else x if x[0] == "{" else "" if x == "^" else KEY.get(x, x)
    return o


for p in sorted(H.glob("*/transcription.txt")):
    rows = [l.split(" ", 1) for l in p.read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
    txt = "\n".join(f"{a} {line(b)}" for a, b in rows)
    if "--write" in sys.argv: (p.parent / "decryption.txt").write_text(txt + "\n", encoding="utf-8")
    else: print(p.parent.name + "\n" + txt + "\n")
