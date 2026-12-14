"""Compare the two Cale strings and replay the warning on Matignon 151r."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table


def main():
    key = table(ROOT / "key.tsv")
    kv = table(ROOT / "contributor_tydverk/key.tsv")
    for source in ("r_pass1.txt", "r_pass2.txt", "transcription.txt"):
        path = ROOT / "texts" / source
        r = {n: record(path, f"R{n}:") for n in (18, 23, 24)}
        assert r[18][2:6] == r[23][-2:] + r[24][:2] == ["c", "4", "tt", "e"]
        print(source, r[18][:6], r[23][-4:], "/", r[24][:2])
    filed = ROOT / "texts/transcription.txt"
    seq = [(line.split(":")[0], i, t) for line in filed.read_text().splitlines()
           for i, t in enumerate(line.split()[1:], 1)]
    hits = [seq[i][:2] for i in range(len(seq))
            if [t for _, _, t in seq[i:i+4]] == r[18][2:6]]
    assert hits == [("R18", 3), ("R23", 43)]
    assert key["tt"] == "l" and key["Dp"] == "que"
    assert kv["DBL"] == "a" and kv["SLH"] == "n"
    local = {(23, 19): kv["SLH"], (24, 11): "m", (24, 17): "m", (24, 20): kv["DBL"]}
    def span(n, start, stop):
        a = [(i, key[t]) for i, t in enumerate(r[n], 1) if start <= i <= stop]
        out = "".join(local.get((n, i), v) for i, v in a)
        print(n, start, stop, "".join(v for _, v in a), "->", out)
        return out
    assert span(18, 1, 6) == "ducale"
    assert span(23, 17, 44) + span(24, 1, 2) == "ienentreprinceriencontrelecale"
    assert span(24, 3, 29) == "ouaultrementiemataqueroisaluy"
    assert span(24, 30, 41) == "ieluyfeisres"
    assert record(filed, "R25:")[:5] == ["6^", "3h", "n", "c", "e"]
    if len(sys.argv) > 1:
        from PIL import Image
        folder = Path(sys.argv[1])
        out = Image.new("L", (1430, 300), 255)
        with Image.open(folder / "r151.jpg") as a, Image.open(folder / "rlow.jpg") as b:
            out.paste(a.crop((485, 1746, 1915, 1836)))
            out.paste(b.crop((485, 147, 1915, 357)), (0, 90))
        out.save(folder / "cale.png")


if __name__ == "__main__":
    main()
