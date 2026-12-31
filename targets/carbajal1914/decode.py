"""Put the plain words of key.tsv for the code words. [?x] doubtful, [x] no value, (02) the marker cerodos. Usage: python decode.py"""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
KEY = {a: (b, s) for a, b, s in (l.split("\t") for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)}
def one(m):
    w = m.group(); b, s = KEY.get(w, (w, "clear"))
    return {"sure": b, "clear": w, "doubtful": f"[?{b}]", "open": f"[{w}]", "marker": "(02)"}[s]
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if not line.startswith("#"):
        print(re.sub(r"\w+", one, line.replace("contenderque", "contender")))
