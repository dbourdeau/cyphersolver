"""Apply key.tsv to guiche_ct.txt. F c together is ss, otherwise F is q. Struck-out signs in [ ] are left out. Run: python replay.py [--write]"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["sign"]: r["value"] for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")}
rows = []
for line in (H / "guiche_ct.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip() or line.startswith("#"): continue
    label, signs = line.split(" ", 1)
    signs = re.sub(r"\[.*?\]", "", signs).replace("F c", "FC").split()
    rows.append(label + " " + "".join("ss" if s == "FC" else "" if s == "*" else KEY.get(s, "{" + s + "}") for s in signs))
print("\n".join(rows))
if "--write" in sys.argv: (H / "decryption.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")
