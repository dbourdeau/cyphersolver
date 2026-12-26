"""Look every sign of transcription.txt up in key.tsv, one value per sign, nothing adjusted. Run: python decode.py   (writes decryption.txt)"""
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {}
for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    c = l.split("\t")
    KEY[c[0]] = c[1]
out = ["# key output, one value per sign; words written with one sign in [ ]; ? = no value"]
n = bad = 0
for l in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if not l.strip() or l.startswith("#"):
        continue
    lab, signs = l.split(": ", 1)
    vals = []
    for s in signs.split():
        n += 1
        v = KEY.get(s, "?")
        bad += v == "?"
        if v:
            vals.append(v)
    out.append(lab + ": " + " ".join(vals))
(H / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(n, "signs,", bad, "without a value")
