"""Locate two phrases inside the composite gaps in the second f. 24r ledger."""
from pathlib import Path
import sys

from check_roy import HERE, KV, lines, load_key


def scan(rows, key):
    for target in ("enuserez", "enuserec", "prudenceacoustumee", "drudenceacoustumee"):
        hits = []
        for row, signs in rows.items():
            # Each position must emit exactly one letter. Never collapse a gap.
            text = "".join(v if len(v) == 1 else "?" for v in
                           (key.get(s, "?") for s in signs))
            for i in range(len(text) - len(target) + 1):
                if text.startswith(target, i):
                    hits.append((row, i+1))
        print(target, hits)


def main():
    first = lines(HERE / "transcription.txt", "L")
    second = lines(KV / "transcription.txt", "f24_L")
    key = {}
    for row in (HERE / "test_D/key_D.tsv").read_text(encoding="utf8").splitlines():
        if row and not row.startswith("#"):
            sign, value, *_ = row.split("\t")
            key[sign] = value
    later, _ = load_key(KV / "key.tsv")
    for rows, mapping in ((first, key), (second, later)):
        assert len(rows) == 12
        scan(rows, mapping)
        row = rows["L08"]
        d = int(rows is second)
        for start, end in [(1, 4), (5, 12), (13, 15+d), (16+d, 23+d), (24+d, 33+d)]:
            labels = row[start-1:end]
            print(start, end, " ".join(labels), "".join(mapping.get(s, "?") for s in labels))
    # Change only the proposed p, leaving CG and every other label alone.
    assert second["L08"][16] == "SIG6"
    second["L08"][16] = "D6"
    scan(second, later)


def crops(folder):
    from PIL import Image
    cipher = Image.open(folder / "mat.jpg")
    clear = Image.open(folder / "plain.jpg")
    assert cipher.size == (2100, 1400) and clear.size == (1714, 905)
    sheet = Image.new("L", (1510, 488), 255)
    sheet.paste(cipher.crop((350, 782, 1860, 948)), (0, 0))
    sheet.paste(clear.crop((100, 470, 1610, 683)), (0, 172))
    for i, (x, y) in enumerate([(896, 840), (1623, 840), (665, 620)]):
        sheet.paste(cipher.crop((x, y, x+145, y+95)), (160*i, 393))
    sheet.save(folder / "prudence.png")


if __name__ == "__main__":
    main()
    if len(sys.argv) == 2:
        crops(Path(sys.argv[1]))
