"""Test the double strokes and the verb ending before ruyner on R19."""
from pathlib import Path
import csv
import sys

from page_turn import ROOT, record, table


def main():
    t = ROOT / "texts"
    k = table(ROOT / "key.tsv")
    alt = table(ROOT / "contributor_tydverk/key.tsv")
    rows = {r[:-1]: signs for r, *signs in
            (s.split() for s in (t/"transcription.txt").read_text().splitlines())}
    with (t/"working_changes.tsv").open(encoding="utf8") as f:
        trial = {(d["line"], int(d["position"])): d["trial_value"]
                 for d in csv.DictReader(f, delimiter="\t")}
    other = [(r, i) for r, signs in rows.items() for i, sign in enumerate(signs, 1)
             if sign == "//" and (r, i) != ("R19", 20)]
    assert len(other) == 29 and all(trial[site] == alt["SLH"] == "n" for site in other)
    print("Other // followed by e:", [(r,i) for r,i in other if rows[r][i:i+1] == ["e"]])
    endings = []
    for r, signs in rows.items():
        for i in range(len(signs)-3):
            if [k.get(x) for x in signs[i:i+4]] == list("oict"):
                endings.append((r, i+1))
                print(r, i+1, *signs[i-3:i+4])
    assert endings == [("R18",37), ("R19",26), ("R20",19), ("V05",10),
                       ("V06",13), ("V08",9), ("H4",17)]
    for name in ("transcription.txt", "r_pass1.txt", "r_pass2.txt"):
        signs = record(t/name, "R19:")
        i = signs.index("//")
        span = signs[i:i+10]
        print(name, *span)
        assert span[:2] == ["//", "e"] and span[2] in ("sl","/")
        assert span[3:5] == ["6^","3h"] and span[6:] == ["3h","7","c","M"]
        known = [alt["SLH"], k[span[1]]] + [k[x] for x in span[3:]]
        for middle in (known[4], "u", "r"):
            print("".join(known[:4]+[middle]+known[5:]))
    if len(sys.argv) > 1:
        from PIL import Image
        folder = Path(sys.argv[1])
        out = Image.new("L", (1050, 420), 255)
        with Image.open(folder/"pou.jpg") as im:
            out.paste(im, (0,0))
        with Image.open(folder/"v151.jpg") as im:
            out.paste(im.crop((1700,1880,2225,1980)).resize((1050,200)), (0,220))
        out.save(folder/"modal.png")


if __name__ == "__main__":
    main()
