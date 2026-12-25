"""Apply key.tsv to transcription.txt. Unknown code words stay as [number]. Usage: python decode.py"""
import re, pathlib
D = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        print(re.sub(r"\d\d+(?:\. ?\d\d+)*", lambda m: "".join(KEY.get(x, f"[{x}]") for x in re.findall(r"\d+", m.group())), line))
