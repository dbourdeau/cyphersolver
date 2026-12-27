"""Decode the passages of ../transcription.txt with the letter values that have a direct gloss of the time.

    python3 decode_glossed.py      prints each cipher word; '*' marks a word that holds a value ../key.tsv calls
                                   "proposed" or does not have, with the gloss that gives it

The values come from ../supplement_2026-12-25/key_1653_1654.tsv (Craig Vander Galien), tier gloss_direct only.
Word codes are taken from ../key.tsv. Standard library only.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent


def rows(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line.split("\t") for line in lines[1:]]


old = {r[0]: (r[1], r[2]) for r in rows(ROOT / "key.tsv")}
glossed = {r[0]: (r[1], r[3]) for r in rows(ROOT / "supplement_2026-12-25" / "key_1653_1654.tsv") if r[2] == "gloss_direct"}
needed = {}
count = {}
for line in (ROOT / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    name, groups = line.split("\t")
    words = []
    for chunk in groups.replace("...", " : ").split(":"):
        codes = [c for part in chunk.split() if "{" not in part and "}" not in part for c in part.split(",") if c]
        if not codes:
            continue
        out, mark, whole = "", "", True
        for c in codes:
            if int(c) > 66:
                out += old[c][0]
            elif c in glossed:
                out += glossed[c][0]
                if c not in old or old[c][1] == "proposed":
                    mark = "*"
                    needed[c] = glossed[c]
            else:
                out += "?"
                whole = False
        words.append(out + mark)
        read, total = count.get(name.split("-")[0], (0, 0))
        count[name.split("-")[0]] = (read + whole, total + 1)
    print(name, " | ".join(words))
print()
for c in sorted(needed, key=int):
    print(c, "=", needed[c][0], "|", needed[c][1])
print()
main = ["2dec1653", "10may1653", "9jan1654", "16jan1654"]
for n in main:
    print(n, "%d/%d" % count[n])
r, t = (sum(count[n][i] for n in main) for i in (0, 1))
print("four letters: %d/%d; folder: %d + 133 + 249 = %d of %d = %.4f; 95 per cent needs %d"
      % (r, t, r, r + 382, t + 406, (r + 382) / (t + 406), -(-(t + 406) * 95 // 100)))
