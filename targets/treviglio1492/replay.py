"""Apply key.tsv to transcription.txt. Word signs in < >; a/b = the word decides; nothing for empty signs; [sign] = no value; ? kept where the sign is unsure.
Run: python replay.py [--write]"""
import csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["sign"]: r for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}
out = []
for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or not l.strip(): continue
    no, ref, signs = l.split(" ", 2); s = ""
    for x in signs.split():
        if x == "xx": continue
        if x == '""': s += " .. "; continue
        q = "" if x in KEY or not x.endswith("?") else "?"
        r = KEY.get(x if not q else x[:-1])
        if r is None: s += f"[{x}]"
        elif r["kind"] == "word": s += f"<{r['value'].split(',')[0].split(' (')[0]}>" + q
        else: s += ("(" + r["value"] + ")" if "/" in r["value"] else r["value"]) + q
    out.append(f"{no} {ref} {s.strip()}")
if "--write" in sys.argv: (H / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
else: print("\n".join(out))
