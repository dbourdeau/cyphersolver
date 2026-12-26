"""Apply key.tsv to every */transcription.txt. "-" = blank. E followed by a point is the E of the address.
Run: python replay.py [--write]"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["sign"]: r for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}


def line(signs, only_u):
    out = []
    for t in signs.split():
        if t in ("...", "[]"): out.append(" .. "); continue
        if t in (".", ":"):
            if out and out[-1].strip("?[]").isalpha() and (not only_u or out[-1] == "u"): out.append(out[-1])
            continue
        lost, hurt, s = t[0] == "(", t[0] == "<", t.strip("()<>")
        if re.fullmatch(r"[UEL]\.+", s): out.append(s[0]); continue
        s = s.rstrip(".:"); r = KEY[s]
        v = "-" if r["kind"] == "blank" else r["value"]
        out.append(f"[{v}]" if lost else v + "?" if hurt else v)
    return "".join(out)


for p in sorted(H.glob("*/transcription.txt")):
    rows = [l.split(" ", 1) for l in p.read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
    txt = "\n".join(f"{a} {line(b, 'vandenberg' in p.parent.name)}" for a, b in rows)
    if "--write" in sys.argv: (p.parent / "decryption.txt").write_text(txt + "\n", encoding="utf-8")
    else: print(p.parent.name + "\n" + txt + "\n")
