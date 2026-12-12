"""Check the royal contexts in Chasteauneuf and a separate Matignon cipher."""
from pathlib import Path
import sys

from compare_block import HERE, SLIP
from compare_line2 import read_rows


def replay(root):
    folder = root / "f24"
    key = {}
    for row in (folder / "test_D/key_D.tsv").read_text(encoding="utf8").splitlines():
        fields = row.split("\t")
        if len(fields) >= 2:
            key[fields[0]] = fields[1].lstrip("=")
    lines = {}
    for row in (folder / "transcription.txt").read_text(encoding="utf8").splitlines():
        if row.startswith("L"):
            label, text = row.split(":", 1)
            lines[label] = text.split()
    locations = [(k, i) for k, row in lines.items() for i, v in enumerate(row, 1) if v == "th"]
    print("th", locations)
    for label, start, end in (("L02", 25, 26), ("L06", 30, 32), ("L10", 16, 22)):
        signs = lines[label][start-1:end]
        print(label, start, end, signs, [key[x] for x in signs])
    foot = read_rows("foot.tsv", "slip")[2][6]
    end = "".join(SLIP.strip().splitlines()[-1].split()[25:27])
    print("Chasteauneuf", foot, end)
    for prefix, suffix in [(end[:i], end[i:]) for i in range(1, len(end))]:
        print(prefix, suffix, "literal", suffix == foot,
              "remove le after du", prefix == "du" and foot == "le" + suffix)


def crops(folder):
    from PIL import Image
    cipher = Image.open(folder / "mat.jpg")
    clear = Image.open(folder / "plain.jpg")
    assert cipher.size == (2100, 1400) and clear.size == (1714, 905)
    sheet = Image.new("L", (440, 3 * 240), 255)
    for i, (x, y, u, v) in enumerate([(975, 450, 460, 120), (1180, 700, 1205, 370),
                                        (825, 967, 1210, 625)]):
        sheet.paste(cipher.crop((x, y, x+440, y+100)), (0, 240*i))
        sheet.paste(clear.crop((u, v, u+440, v+135)), (0, 240*i+100))
    sheet.save(folder / "royal.png")


if __name__ == "__main__":
    replay(HERE.parent / "matignon1584c1")
    if len(sys.argv) == 2:
        crops(Path(sys.argv[1]))
