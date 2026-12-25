"""Apply key.tsv to the two transcriptions. Unknown code words stay as [number]. Usage: python decode.py t1|t2"""
import re, sys, pathlib
D = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
def g(m):
    out = []
    for x in re.findall(r"\d[\d,]*", m.group()):
        x = x.replace(",", "")
        v = KEY.get(x, f"[{x}]")
        out.append(f" {v} " if len(x) > 2 else v)
    return "".join(out)
for line in (D / f"{sys.argv[1]}_transcription.txt").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        print(re.sub(r"  +", " ", re.sub(r"\d[\d,]*(?:[.\-]\d[\d,]*)*", g, line)).strip())
