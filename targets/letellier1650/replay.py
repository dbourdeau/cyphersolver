"""Apply key.tsv to transcription.txt. Run: python replay.py [--write]"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["sign"]: r for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}
out = []
for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or not l.strip(): continue
    n, x = l.split(" ", 1); s = ""
    for part in re.findall(r"«[^»]*»|\([^)]*\)|\S+", x):
        if part[0] == "«": s += f" {part} "
        elif part[0] == "(": s += " (·) "
        elif part[0] == "[":
            r = KEY[part[1:-1]]; s += f" [{r['value'] or part[1:-1]}] "
        elif part != "/": s += KEY[part]["value"] if part in KEY and KEY[part]["kind"] == "sign" else f"[?{part}]"
    out.append(f"{n} " + " ".join(s.split()))
if "--write" in sys.argv: (H / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
else: print("\n".join(out))
