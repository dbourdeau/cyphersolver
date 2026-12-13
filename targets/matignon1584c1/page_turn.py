"""Reconcile the end of Matignon f. 151r and the start of 151v, without editing either key."""
from pathlib import Path
import sys

from comiac import LOOP, ROOT


def table(path):
    return {k: v.lstrip("=").replace("-", "") for line in path.read_text(encoding="utf8").splitlines()
            if line and not line.startswith("#") for k, v, *_ in [line.split("\t")]}


def record(path, label):
    row, = [s for s in path.read_text(encoding="utf8").splitlines() if s.startswith(label)]
    return row.split("#")[0].split()[1:]


def main():
    t = ROOT / "texts"
    kv = ROOT / "contributor_tydverk"
    key = table(ROOT / "key.tsv")
    rows = {r: record(t / "transcription.txt", r + ":") for r in ("R03", "R04", "R33", "V01", "V26", "V27")}
    for source in ("r_pass1.txt", "r_pass2.txt", "transcription.txt"):
        print(source, record(t / source, "R33:")[-18:-12])
    assert record(t / "r_pass2.txt", "R33:")[-15] == "D"
    assert key["D"] == "d" and key["Dp"] == "que"
    second = record(kv / "transcription_f151v.txt", "f151v_V01")
    other = table(kv / "key.tsv")
    assert other["DBL"] == "a" and other["SLH"] == "n"
    def test(r, start, stop):
        src, dst = [], []
        for i in range(start, stop+1):
            token = rows[r][i-1]
            old = key[token]
            new = {"±": other["DBL"], "//": other["SLH"]}.get(token, old)
            if f"{r}.{i}" in LOOP:
                new = "q"
            if (r, i) == ("R33", 31):
                new = key["D"]
            src.append(old)
            dst.append(new)
        print(r, start, stop, "".join(src), "->", "".join(dst))
        return "".join(dst)

    recto = test("R33", 26, 45)
    verso = test("V01", 1, 31)
    assert verso == "".join(other[x] for x in second[:31])
    print("joined", recto, "/", verso)
    print("Kvant V01", " ".join(other[x] for x in second[:31]))
    test("R03", 1, 8)
    name = test("R03", 47, 52) + test("R04", 1, 6)
    later = test("V26", 38, 44) + test("V27", 1, 5)
    print("name", name, later)
    assert name == later == "saintsuplice"


def sheet(folder):
    from PIL import Image
    r, v = [Image.open(folder / s) for s in ("rlow.jpg", "v151.jpg")]
    assert r.size == (2412, 1400) and v.size == (2400, 3200)
    result = Image.new("L", (1120, 350), 255)
    result.paste(r.crop((510, 815, 862, 913)), (0, 0))
    result.paste(r.crop((1170, 815, 1920, 935)), (370, 0))
    result.paste(v.crop((800, 600, 1920, 712)), (0, 134))
    for j, x in enumerate([692, 776, 1496]):
        result.paste(r.crop((x, 830, x+80, 920)), (110*j, 260))
    result.save(folder / "page-turn.png")


if __name__ == "__main__":
    main()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
