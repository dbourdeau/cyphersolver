"""Check the repeated R32/V20 group and compare three local pairs of forks."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def gap(im, x, y, height, threshold):
    columns = [i for i in range(x-32, x+32)
               if any(im.getpixel((i, j)) < threshold for j in range(y, y+height))]
    return max(b-a-1 for a, b in zip(columns, columns[1:]))


def measure(folder):
    from PIL import Image
    for file, size, pair in [
        ("garde2", (1100, 400), [("R32.18", 312, 100), ("R33.28", 928, 250)]),
        ("bien", (1150, 220), [("V20.7", 448, 64), ("V20.3", 225, 34)]),
        ("bien2", (1350, 220), [("V02.7", 511, 30), ("V02.15", 950, 30)]),
    ]:
        with Image.open(folder / (file+".jpg")) as image:
            assert image.size == size
            im = image.convert("L")
            for label, x, y in pair:
                for h in (14, 16, 18, 20):
                    print(label, h, [gap(im, x, y, h, t) for t in (145, 160, 175, 190)])


def main():
    t = ROOT / "texts"
    kv = ROOT / "contributor_tydverk"
    key = table(ROOT / "key.tsv")
    alt = table(kv / "key.tsv")
    rows = {r[:-1]: signs for r, *signs in
            (s.split() for s in (t/"transcription.txt").read_text().splitlines())}
    hits = [(r, i+1, signs[i]) for r, signs in rows.items()
            for i in range(len(signs)-3) if signs[i+1:i+4] == ["7", "e", "n"]]
    assert len(hits) == 18
    assert [h for h in hits if h[2] == "Y"] == [("R32", 18, "Y"), ("V20", 7, "Y")]
    assert ("V14", 33, "tri") in hits
    for r, i in [("R33", 28), ("V20", 3), ("V02", 7), ("V02", 15)]:
        assert rows[r][i-1] == "Y"
    for name in ("r_pass1.txt", "r_pass2.txt"):
        assert record(t/name, "R32:")[17:27] == rows["R32"][17:27]
    ledger = (kv/"reading_f151v_words.tsv").read_text()
    for line, sign in [("V20", "D9"), ("V14", "TRI")]:
        group = sign+" D7 EPS DOT3"
        assert f"\t{line}\t{group}\tbien\t" in ledger
        assert "".join(alt[x] for x in group.split()) == "bien"
    span = rows["R32"][17:27]
    values = [key[x] for x in span]
    values[4] = alt["P4"]
    assert "".join(values) == "fienguader"
    values[0] = alt["D9"]
    assert "".join(values) == "bienguader"
    print("R32.18–27 with P4: fien guader. With D9 too: bien guader.")
    if len(sys.argv) > 1:
        measure(Path(sys.argv[1]))


if __name__ == "__main__":
    main()
