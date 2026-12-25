"""Apply key.tsv to transcription.txt. R (capital) is read as r. Usage: python decode.py"""
import pathlib
D = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        n, s = line.split(": ")
        print(n + ":", "".join(KEY.get(x) or KEY.get(x.lower(), "?") for x in s.split()))
