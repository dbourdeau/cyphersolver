"""Apply key.tsv to transcription_landsberg1677.tsv and write decryption_landsberg1677.txt (unedited key output).

Usage: python scripts/decrypt.py   (from targets/landsberg1677; reads and writes files in that folder)
Runs are paired as a whole (the writer's gaps do not always fall between pairs); a run with an odd number
of figures is left undivided; a pair or code number not in key.tsv is shown as <nn>.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))


alpha, words = {}, {}
for r in rows("key.tsv"):
    if r["section"] == "alphabet":
        alpha[r["code"]] = r["value"]
    elif r["section"] == "word":
        words[r["code"]] = r["value"]

lines, pairs, read = [], 0, 0
for r in rows("transcription_landsberg1677.tsv"):
    d = r["digits"]
    where = f'{r["image"]}{r["side"]}{r["line"]}'
    if r["kind"] == "code":
        lines.append(f'{r["id"]}  {where:9} {d:40} [{words.get(d, "<" + d + ">")}]')
        continue
    s = d.replace("|", "").replace(" ", "")
    if len(s) % 2:
        out = f"<odd: {s}>"
        pairs += (len(s) + 1) // 2
    else:
        ps = [s[i:i + 2] for i in range(0, len(s), 2)]
        pairs += len(ps)
        read += sum(p in alpha for p in ps)
        out = " ".join(f"{p}={alpha.get(p, '?')}" for p in ps) + "  ->  " + "".join(alpha.get(p, f"<{p}>") for p in ps)
    lines.append(f'{r["id"]}  {where:9} {d:40} {out}')

head = ("# Decryption of every cipher item in W 004 (Msc. VI) Nr. 119 with key.tsv, unedited output of scripts/decrypt.py.\n"
        "# id, image+side+line, figures as transcribed, then pairs=letters -> letters (runs) or [word] (code numbers).\n")
foot = f"# letter pairs {pairs}, of which in the alphabet {read}\n"
(HERE / "decryption_landsberg1677.txt").write_bytes((head + "\n".join(lines) + "\n" + foot).encode("utf-8"))
print(foot.strip())
