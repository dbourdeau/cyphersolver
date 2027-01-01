"""Replay the single measurement and the comparison with berriozabal1896.

    python control.py

measure.py is the program hashed before the transcription, byte for byte (freeze.hash.txt).
"""
import csv, os, pathlib, sys, tempfile

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import decode, measure

T = H.parents[1]          # targets/berriozabal1896
LEX = H.parents[3] / "lang" / "lexicons" / "es.json.gz"

print("== the measurement, as frozen (22 = n, glosses of 4448 only) ==")
lines = [l for l in (T / "texts" / "2672_transcription.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("# ")]
body = "\n".join(lines).replace("{", "[").replace("}", "]").replace("##", "??") + "\n"
fd, tmp = tempfile.mkstemp(suffix=".txt")
with os.fdopen(fd, "w", encoding="utf-8") as f:
    f.write(body)
measure.main(str(H / "witnesses.tsv"), tmp, str(LEX))
os.unlink(tmp)

print("== the 4448 glosses against targets/berriozabal1896/key.tsv ==")
W, _ = measure.table(str(H / "witnesses.tsv"))
B = {r["number"]: r["value"] for r in csv.DictReader(open(T / "key.tsv", encoding="utf-8"), delimiter="\t")}
com = sorted((n for n in W if n in B), key=int)
print(f"{sum(W[n] == B[n] for n in com)} of {len(com)} numbers in common have the same letter")
