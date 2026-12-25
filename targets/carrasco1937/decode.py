"""Apply key.tsv (code word to plain word) to transcription.txt; accents are ignored. Usage: python decode.py"""
import pathlib, unicodedata
D = pathlib.Path(__file__).resolve().parent
n = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha())
KEY = {n(l.split("\t")[0]): l.split("\t")[3] for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l}
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        print(" ".join(KEY.get(n(w), "[" + w + "]") for w in line.split()))
