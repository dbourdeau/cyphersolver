"""Decode the Kain 1915 grid cipher. usage: python3 -I decode.py [--write]
Reads transcription.txt and key.tsv (this folder). Steps, as in NOTES.md:
1. 340 typed figures; the first group (16193) is left out as an indicator.
2. One figure is removed at the parity break: figure 50 (1-based, counting from the start of the message), the first of
   the two 1s that end group 10 and begin group 11 (removing figure 51 instead gives the same pairs).
3. The other 334 figures are read in pairs, row figure (1-3) first: 167 cells.
4. Cells -> letters by key.tsv. Prints four versions: frozen solver key / reading key, without / with the two red-ink
   corrections of the page (figure 157: 3 -> 2 in group 32; figure 225: 3 -> 2 in group 45)."""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
lines = [l for l in (here / "transcription.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
digits = "".join("".join(lines).split())
assert len(digits) == 340, len(digits)
key, solver = {}, {}
for l in (here / "key.tsv").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or not l.strip():
        continue
    f = l.split("\t")
    key[f[0]], solver[f[0]] = f[1], f[3]
CORR = {156: "2", 224: "2"}  # 0-based figure positions of the red-ink corrections

def cells(corrected):
    d = list(digits)
    if corrected:
        for i, v in CORR.items():
            d[i] = v
    d = "".join(d)
    s = d[5:49] + d[50:]  # drop indicator group; drop figure index 49 (the 50th figure)
    return [s[i:i + 2] for i in range(0, len(s) - 1, 2)]

out = []
for kname, k in (("frozen solver key", solver), ("reading key", key)):
    for corr in (False, True):
        c = cells(corr)
        text = "".join(k.get(x, "?") for x in c)
        out.append(f"# {kname}, {'with' if corr else 'without'} the red-ink corrections ({len(c)} cells)\n{text}\n")
res = "\n".join(out)
print(res)
if "--write" in sys.argv:
    with open(here / "decryption.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Kain 1915: plaintext letters from decode.py (no word division; see reading.md). Unknown cells as ?.\n" + res)
