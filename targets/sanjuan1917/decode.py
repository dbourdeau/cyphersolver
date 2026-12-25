"""Put the plain words of key.tsv for the code words. [?x] doubtful, [x] no value. Usage: python decode.py"""
import pathlib
D = pathlib.Path(__file__).resolve().parent
KEY = {l.split("\t")[0]: l.split("\t")[1:3] for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l}
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        print(" ".join({"sure": v, "doubtful": f"[?{v}]", "open": f"[{w}]"}[s] for w in line.split() for v, s in [KEY[w]]))
