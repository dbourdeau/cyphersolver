"""Compare every y label on Matignon f. 151 and replay the repeated place name."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SITES = {
    "R07.14": (903, 1036), "R09.19": (1061, 1176),
    "R21.5": (665, 60), "R22.13": (821, 130),
    "R25.39": (1757, 324), "R26.34": (1658, 403),
    "R28.18": (1062, 533), "R30.34": (1466, 664),
    "R33.40": (1771, 891), "V01.22": (1514, 679),
    "V03.37": (2009, 840), "V07.21": (1562, 1115),
    "V14.12": (1140, 1576), "V23.5": (923, 2203),
    "V23.27": (1634, 2237), "V30.23": (1580, 2745),
}


def sheet(folder):
    from PIL import Image, ImageDraw
    imgs = [Image.open(folder / name) for name in ("r151.jpg", "rlow.jpg", "v151.jpg")]
    assert [img.size for img in imgs] == [(2412, 2200), (2412, 1400), (2400, 3200)]
    page = Image.new("L", (560, 520), 255)
    pen = ImageDraw.Draw(page)
    for i, (label, (x, y)) in enumerate(SITES.items()):
        idx = 2 if label.startswith("V") else int(label >= "R21")
        u, v = (i % 4)*140, (i // 4)*130
        page.paste(imgs[idx].crop((x-68, y-49, x+68, y+51)), (u, v))
        pen.text((u+32, v+101), label, fill=0)
    page.save(folder / "ys.png")


# Manual calls on the sheet, made with the proposed words already in view.
LOOP = {"R26.34", "R33.40", "V14.12", "V23.27"}
LOCAL_M = {"V23.11", "V23.21"}


def main():
    rows = {line.split(":")[0]: line.split()[1:]
            for line in (ROOT / "texts/transcription.txt").read_text(encoding="utf8").splitlines()
            if line.startswith(("R", "V")) and ":" in line}
    key = {}
    for line in (ROOT / "key.tsv").read_text(encoding="utf8").splitlines():
        if line and not line.startswith("#"):
            k, v, *_ = line.split("\t")
            key[k] = v.lstrip("=").replace("-", "")
    locations = {f"{r}.{i}" for r, row in rows.items() for i, s in enumerate(row, 1) if s == "y"}
    assert locations == set(SITES)
    before_u = set()
    for site in SITES:
        row, pos = site.split(".")
        after = rows[row][int(pos)]
        if key.get(after) == "u":
            before_u.add(site)
        print(site, "loop" if site in LOOP else "short", after, key.get(after))
    print("long before u", len(LOOP & before_u), "short before u", len(before_u - LOOP))
    assert before_u == LOOP
    assert all(rows["V23"][i-1] == "6" for i in (11, 21))

    def emit(r, i, s, trial):
        label = f"{r}.{i}"
        if trial and label in LOOP:
            return "q"
        if trial and label in LOCAL_M:
            return "m"
        return key.get(s, "?")

    def span(r, first, last, trial):
        return "".join(emit(r, i, rows[r][i-1], trial) for i in range(first, last+1))

    for r, first, last in [("R03", 22, 33), ("R26", 34, 38), ("R33", 40, 45),
                           ("V14", 11, 17), ("V23", 11, 16), ("V23", 19, 32),
                           ("R03", 47, 52), ("R04", 1, 6), ("V21", 21, 33),
                           ("V26", 38, 44), ("V27", 1, 5)]:
        print(r, first, last, span(r, first, last, False), span(r, first, last, True))
    assert span("R03", 22, 33, False) == span("V23", 19, 32, True) == "comiacenquercy"
    # Search all labelled R and V lines, treating an unknown value as a barrier.
    for trial in (False, True):
        print("trial" if trial else "filed",
              [r for r, row in rows.items() if "comiacenquercy" in span(r, 1, len(row), trial)])


if __name__ == "__main__":
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
    main()
